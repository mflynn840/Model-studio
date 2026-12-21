"""Lightning task modules for classification, detection, segmentation, AE, and LM."""

from __future__ import annotations

import lightning.pytorch as pl
import torch
from torch import Tensor, nn
from torch.nn import functional as F

from model_studio.metrics import class_scores, confusion_matrix, detection_metrics
from model_studio.models import freeze_module


class OptimizedModule(pl.LightningModule):
    def __init__(self, learning_rate: float = 1e-3, weight_decay: float = 1e-4):
        super().__init__()
        self.save_hyperparameters({"learning_rate": learning_rate, "weight_decay": weight_decay})
        self._freeze_backbone = False

    def configure_optimizers(self):
        return torch.optim.AdamW(
            self.parameters(), lr=self.hparams.learning_rate, weight_decay=self.hparams.weight_decay
        )

    def set_transfer_trainable(self, freeze_backbone: bool = True, unfreeze_last_n: int = 0):
        self._freeze_backbone = freeze_backbone
        freeze_module(self.model, frozen=freeze_backbone)
        if unfreeze_last_n and freeze_backbone:
            candidates = [
                getattr(self.model, name, None) for name in ("backbone", "encoder", "transformer")
            ]
            stack = next((candidate for candidate in candidates if candidate is not None), None)
            blocks = list(getattr(stack, "layers", [])) or (
                list(stack.children()) if stack is not None else []
            )
            blocks = [block for block in blocks if any(True for _ in block.parameters())]
            for block in blocks[-unfreeze_last_n:]:
                freeze_module(block, frozen=False)
        for name in ("head", "out", "lm_head"):
            head = getattr(self.model, name, None)
            if head is not None:
                freeze_module(head, frozen=False)

    def train(self, mode: bool = True):
        super().train(mode)
        if self._freeze_backbone and hasattr(self, "model"):
            backbone = next(
                (
                    getattr(self.model, name, None)
                    for name in ("backbone", "encoder", "transformer")
                    if getattr(self.model, name, None) is not None
                ),
                None,
            )
            if backbone is not None:
                backbone.eval()
        return self


class ClassificationModule(OptimizedModule):
    def __init__(
        self,
        model: nn.Module,
        num_classes: int,
        learning_rate: float = 1e-3,
        weight_decay: float = 1e-4,
        class_names: list[str] | None = None,
    ):
        super().__init__(learning_rate, weight_decay)
        self.model, self.num_classes = model, num_classes
        self.class_names = class_names or [f"class_{i}" for i in range(num_classes)]
        self._val_preds, self._val_targets = [], []
        self._val_images = None

    def forward(self, x):
        return self.model(x)

    def _step(self, batch, stage):
        x, y = batch
        logits = self(x)
        loss = F.cross_entropy(logits, y)
        pred = logits.argmax(-1)
        self.log(
            f"{stage}/loss",
            loss,
            on_step=stage == "train",
            on_epoch=True,
            prog_bar=True,
            batch_size=len(y),
        )
        self.log(
            f"{stage}/accuracy",
            (pred == y).float().mean(),
            on_step=False,
            on_epoch=True,
            prog_bar=True,
            batch_size=len(y),
        )
        if stage == "val":
            self._val_preds.append(pred.detach().cpu())
            self._val_targets.append(y.detach().cpu())
            if self._val_images is None:
                self._val_images = (
                    x[:6].detach().cpu(),
                    y[:6].detach().cpu(),
                    pred[:6].detach().cpu(),
                )
        return loss

    def training_step(self, batch, batch_idx):
        return self._step(batch, "train")

    def validation_step(self, batch, batch_idx):
        return self._step(batch, "val")

    def on_validation_epoch_end(self):
        if not self._val_targets:
            return
        y, p = torch.cat(self._val_targets), torch.cat(self._val_preds)
        matrix = confusion_matrix(y, p, self.num_classes)
        scores = class_scores(matrix)
        for idx, name in enumerate(self.class_names):
            self.log(f"val/class/{name}/precision", scores["precision"][idx], sync_dist=False)
            self.log(f"val/class/{name}/recall", scores["recall"][idx], sync_dist=False)
            self.log(f"val/class/{name}/f1", scores["f1"][idx], sync_dist=False)
            self.log(f"val/class/{name}/support", scores["support"][idx], sync_dist=False)
        self._diagnostics = {
            "kind": "classification",
            "matrix": matrix.numpy(),
            "class_names": self.class_names,
            "targets": y.numpy(),
            "predictions": p.numpy(),
            "images": self._val_images,
        }
        self._val_preds.clear()
        self._val_targets.clear()
        self._val_images = None

    def diagnostics(self):
        return getattr(self, "_diagnostics", None)


class SegmentationModule(OptimizedModule):
    def __init__(
        self,
        model: nn.Module,
        num_classes: int,
        learning_rate: float = 1e-3,
        weight_decay: float = 1e-4,
        class_names: list[str] | None = None,
    ):
        super().__init__(learning_rate, weight_decay)
        self.model, self.num_classes = model, num_classes
        self.class_names = class_names or [f"class_{i}" for i in range(num_classes)]
        self._val_matrix = torch.zeros(num_classes, num_classes, dtype=torch.long)
        self._val_images = None

    def forward(self, x):
        return self.model(x)

    def _step(self, batch, stage):
        x, y = batch
        logits = self(x)
        loss = F.cross_entropy(logits, y.long())
        pred = logits.argmax(1)
        self.log(
            f"{stage}/loss",
            loss,
            on_step=stage == "train",
            on_epoch=True,
            prog_bar=True,
            batch_size=len(y),
        )
        self.log(
            f"{stage}/pixel_accuracy",
            (pred == y).float().mean(),
            on_step=False,
            on_epoch=True,
            batch_size=len(y),
        )
        if stage == "val":
            self._val_matrix += confusion_matrix(y, pred, self.num_classes)
            if self._val_images is None:
                self._val_images = (
                    x[:3].detach().cpu(),
                    y[:3].detach().cpu(),
                    pred[:3].detach().cpu(),
                )
        return loss

    def training_step(self, batch, batch_idx):
        return self._step(batch, "train")

    def validation_step(self, batch, batch_idx):
        return self._step(batch, "val")

    def on_validation_epoch_end(self):
        if self._val_matrix.sum():
            score = class_scores(self._val_matrix)
            iou = self._val_matrix.diag() / (
                self._val_matrix.sum(0) + self._val_matrix.sum(1) - self._val_matrix.diag()
            ).clamp_min(1)
            self.log("val/mean_iou", iou.mean())
            for i, name in enumerate(self.class_names):
                self.log(f"val/class/{name}/iou", iou[i])
                self.log(f"val/class/{name}/f1", score["f1"][i])
            self._diagnostics = {
                "kind": "segmentation",
                "matrix": self._val_matrix.numpy(),
                "class_names": self.class_names,
                "images": self._val_images,
            }
        self._val_matrix.zero_()
        self._val_images = None

    def diagnostics(self):
        return getattr(self, "_diagnostics", None)


def _encode_yolo_targets(boxes, labels, grid_h: int, grid_w: int, classes: int, device):
    bsz = len(boxes)
    obj = torch.zeros((bsz, grid_h, grid_w), device=device)
    box_target = torch.zeros((bsz, grid_h, grid_w, 4), device=device)
    cls_target = torch.zeros((bsz, grid_h, grid_w), dtype=torch.long, device=device)
    for b, (bboxes, categories) in enumerate(zip(boxes, labels, strict=True)):
        for box, category in zip(bboxes.to(device), categories.to(device), strict=True):
            x0, y0, x1, y1 = box
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            gx, gy = min(int(cx * grid_w), grid_w - 1), min(int(cy * grid_h), grid_h - 1)
            obj[b, gy, gx] = 1
            box_target[b, gy, gx] = torch.stack(
                (cx * grid_w - gx, cy * grid_h - gy, x1 - x0, y1 - y0)
            )
            cls_target[b, gy, gx] = category.clamp(0, classes - 1)
    return obj, box_target, cls_target


def _decode_yolo(output: Tensor, conf_threshold: float = 0.01, top_k: int = 100):
    bsz, gh, gw, _ = output.shape
    result = []
    for b in range(bsz):
        obj = output[b, ..., 4].sigmoid()
        class_prob, labels = output[b, ..., 5:].softmax(-1).max(-1)
        scores = obj * class_prob
        indices = torch.nonzero(scores >= conf_threshold)
        if len(indices):
            vals = scores[indices[:, 0], indices[:, 1]]
            if len(vals) > top_k:
                keep = vals.topk(top_k).indices
                indices, vals = indices[keep], vals[keep]
            gy, gx = indices[:, 0], indices[:, 1]
            xywh = output[b, gy, gx, :4]
            cx = (gx.to(xywh.dtype) + xywh[:, 0]) / gw
            cy = (gy.to(xywh.dtype) + xywh[:, 1]) / gh
            boxes = torch.stack(
                (
                    cx - xywh[:, 2] / 2,
                    cy - xywh[:, 3] / 2,
                    cx + xywh[:, 2] / 2,
                    cy + xywh[:, 3] / 2,
                ),
                -1,
            ).clamp(0, 1)
            result.append((boxes, labels[gy, gx], vals))
        else:
            device = output.device
            result.append(
                (
                    output.new_zeros((0, 4)),
                    torch.zeros(0, device=device, dtype=torch.long),
                    output.new_zeros(0),
                )
            )
    return result


class DetectionModule(OptimizedModule):
    def __init__(
        self,
        model: nn.Module,
        num_classes: int,
        learning_rate: float = 1e-3,
        weight_decay: float = 1e-4,
        class_names: list[str] | None = None,
        objectness_weight: float = 1.0,
        box_weight: float = 5.0,
    ):
        super().__init__(learning_rate, weight_decay)
        self.model, self.num_classes = model, num_classes
        self.class_names = class_names or [f"class_{i}" for i in range(num_classes)]
        self.objectness_weight, self.box_weight = objectness_weight, box_weight
        self._records = []
        self._preview = None

    def forward(self, x):
        return self.model(x)

    def _step(self, batch, stage):
        images, boxes, labels = batch["image"], batch["boxes"], batch["labels"]
        output = self(images)
        gh, gw = output.shape[1:3]
        obj, target_box, target_cls = _encode_yolo_targets(
            boxes, labels, gh, gw, self.num_classes, output.device
        )
        obj_loss = F.binary_cross_entropy_with_logits(output[..., 4], obj)
        positive = obj.bool()
        if positive.any():
            box_loss = F.smooth_l1_loss(output[..., :4][positive], target_box[positive])
            cls_loss = F.cross_entropy(output[..., 5:][positive], target_cls[positive])
        else:
            box_loss, cls_loss = output[..., :4].sum() * 0, output[..., 5:].sum() * 0
        loss = self.objectness_weight * obj_loss + self.box_weight * box_loss + cls_loss
        self.log(
            f"{stage}/loss",
            loss,
            on_step=stage == "train",
            on_epoch=True,
            prog_bar=True,
            batch_size=len(images),
        )
        self.log(
            f"{stage}/objectness_loss",
            obj_loss,
            on_step=False,
            on_epoch=True,
            batch_size=len(images),
        )
        self.log(
            f"{stage}/box_loss", box_loss, on_step=False, on_epoch=True, batch_size=len(images)
        )
        if stage == "val":
            decoded = _decode_yolo(output.detach())
            for i, (pb, plabel, score) in enumerate(decoded):
                self._records.append(
                    {
                        "boxes": boxes[i].detach().cpu(),
                        "labels": labels[i].detach().cpu(),
                        "pred_boxes": pb.cpu(),
                        "pred_labels": plabel.cpu(),
                        "scores": score.cpu(),
                    }
                )
            if self._preview is None:
                self._preview = (images[:2].detach().cpu(), decoded[:2])
        return loss

    def training_step(self, batch, batch_idx):
        return self._step(batch, "train")

    def validation_step(self, batch, batch_idx):
        return self._step(batch, "val")

    def on_validation_epoch_end(self):
        if self._records:
            metrics, matrix = detection_metrics(self._records, self.num_classes)
            self.log("val/map50", metrics["map50"])
            for i, value in enumerate(metrics["map50_per_class"]):
                if value == value:
                    self.log(f"val/class/{self.class_names[i]}/ap50", value)
            self._diagnostics = {
                "kind": "detection",
                "matrix": matrix.numpy(),
                "class_names": [*self.class_names, "background"],
                "map_class_names": self.class_names,
                "images": self._preview,
                "map50_per_class": metrics["map50_per_class"],
            }
        self._records.clear()
        self._preview = None

    def diagnostics(self):
        return getattr(self, "_diagnostics", None)


class ReconstructionModule(OptimizedModule):
    def __init__(self, model: nn.Module, learning_rate: float = 1e-3, weight_decay: float = 1e-4):
        super().__init__(learning_rate, weight_decay)
        self.model = model
        self._preview = None

    def forward(self, x):
        return self.model(x)

    def _step(self, batch, stage):
        noisy, clean = batch
        reconstructed = self(noisy)
        loss = F.mse_loss(reconstructed, clean)
        self.log(
            f"{stage}/loss",
            loss,
            on_step=stage == "train",
            on_epoch=True,
            prog_bar=True,
            batch_size=len(clean),
        )
        self.log(f"{stage}/mae", (reconstructed - clean).abs().mean(), on_step=False, on_epoch=True)
        psnr = -10 * torch.log10(loss.clamp_min(1e-10))
        self.log(f"{stage}/psnr", psnr, on_step=False, on_epoch=True)
        if stage == "val" and self._preview is None:
            self._preview = (
                noisy[:3].detach().cpu(),
                reconstructed[:3].detach().cpu(),
                clean[:3].detach().cpu(),
            )
        return loss

    def training_step(self, batch, batch_idx):
        return self._step(batch, "train")

    def validation_step(self, batch, batch_idx):
        return self._step(batch, "val")

    def on_validation_epoch_end(self):
        if self._preview:
            self._diagnostics = {"kind": "reconstruction", "images": self._preview}
        self._preview = None

    def diagnostics(self):
        return getattr(self, "_diagnostics", None)


class CausalLanguageModelModule(OptimizedModule):
    def __init__(self, model: nn.Module, learning_rate: float = 3e-4, weight_decay: float = 0.01):
        super().__init__(learning_rate, weight_decay)
        self.model = model
        self._text_preview = None

    def forward(self, input_ids):
        return self.model(input_ids)

    def _step(self, batch, stage):
        logits = self(batch["input_ids"])
        labels = batch["labels"]
        loss = F.cross_entropy(
            logits.reshape(-1, logits.shape[-1]), labels.reshape(-1), ignore_index=0
        )
        valid = labels != 0
        accuracy = ((logits.argmax(-1) == labels) & valid).sum() / valid.sum().clamp_min(1)
        self.log(
            f"{stage}/loss",
            loss,
            on_step=stage == "train",
            on_epoch=True,
            prog_bar=True,
            batch_size=len(labels),
        )
        self.log(
            f"{stage}/perplexity", loss.detach().clamp(max=20).exp(), on_step=False, on_epoch=True
        )
        self.log(f"{stage}/token_accuracy", accuracy, on_step=False, on_epoch=True)
        if stage == "val" and self._text_preview is None:
            self._text_preview = (
                batch["input_ids"][0].detach().cpu(),
                labels[0].detach().cpu(),
                logits[0].argmax(-1).detach().cpu(),
            )
        return loss

    def training_step(self, batch, batch_idx):
        return self._step(batch, "train")

    def validation_step(self, batch, batch_idx):
        return self._step(batch, "val")

    def on_validation_epoch_end(self):
        if self._text_preview is None:
            return
        from model_studio.data import ByteTokenizer

        tokenizer = ByteTokenizer()
        inputs, targets, predictions = self._text_preview
        self._diagnostics = {
            "kind": "language_modeling",
            "text_samples": {
                "input": tokenizer.decode(inputs.tolist()),
                "target_next_tokens": tokenizer.decode(targets.tolist()),
                "predicted_next_tokens": tokenizer.decode(predictions.tolist()),
                "input_token_ids": inputs.tolist(),
                "target_token_ids": targets.tolist(),
                "predicted_token_ids": predictions.tolist(),
            },
        }
        self._text_preview = None

    def diagnostics(self):
        return getattr(self, "_diagnostics", None)


class DistillationModule(OptimizedModule):
    """Logit distillation with a frozen teacher; supports classifier student models."""

    def __init__(
        self,
        student: nn.Module,
        teacher: nn.Module,
        learning_rate: float = 1e-3,
        temperature: float = 4.0,
        alpha: float = 0.5,
        weight_decay: float = 1e-4,
    ):
        super().__init__(learning_rate, weight_decay)
        if temperature <= 0 or not 0 <= alpha <= 1:
            raise ValueError("temperature must be positive and alpha must be in [0, 1]")
        self.student, self.teacher = student, teacher
        self.temperature, self.alpha = temperature, alpha
        self.teacher.requires_grad_(False)
        self.teacher.eval()
        head = next(
            (
                getattr(student, name, None)
                for name in ("head", "out", "lm_head")
                if getattr(student, name, None) is not None
            ),
            None,
        )
        self.num_classes = getattr(head, "out_features", None)
        self._val_preds, self._val_targets, self._val_images = [], [], None

    def train(self, mode: bool = True):
        super().train(mode)
        self.teacher.eval()
        return self

    def forward(self, x):
        return self.student(x)

    def _step(self, batch, stage):
        x, y = batch
        student_logits = self.student(x)
        with torch.no_grad():
            teacher_logits = self.teacher(x)
        task_loss = F.cross_entropy(student_logits, y)
        t = self.temperature
        kd_loss = F.kl_div(
            F.log_softmax(student_logits / t, -1),
            F.softmax(teacher_logits / t, -1),
            reduction="batchmean",
        ) * (t * t)
        loss = self.alpha * task_loss + (1 - self.alpha) * kd_loss
        self.log(
            f"{stage}/loss",
            loss,
            on_step=stage == "train",
            on_epoch=True,
            prog_bar=True,
            batch_size=len(y),
        )
        self.log(f"{stage}/task_loss", task_loss, on_step=False, on_epoch=True)
        self.log(f"{stage}/distillation_loss", kd_loss, on_step=False, on_epoch=True)
        self.log(
            f"{stage}/accuracy",
            (student_logits.argmax(-1) == y).float().mean(),
            on_step=False,
            on_epoch=True,
        )
        if stage == "val":
            prediction = student_logits.argmax(-1)
            self._val_preds.append(prediction.detach().cpu())
            self._val_targets.append(y.detach().cpu())
            if self._val_images is None:
                self._val_images = (
                    x[:6].detach().cpu(),
                    y[:6].detach().cpu(),
                    prediction[:6].detach().cpu(),
                )
        return loss

    def training_step(self, batch, batch_idx):
        return self._step(batch, "train")

    def validation_step(self, batch, batch_idx):
        return self._step(batch, "val")

    def on_validation_epoch_end(self):
        if not self._val_targets or self.num_classes is None:
            return
        targets, predictions = torch.cat(self._val_targets), torch.cat(self._val_preds)
        matrix = confusion_matrix(targets, predictions, self.num_classes)
        scores = class_scores(matrix)
        for i in range(self.num_classes):
            self.log(f"val/class/class_{i}/f1", scores["f1"][i])
            self.log(f"val/class/class_{i}/precision", scores["precision"][i])
            self.log(f"val/class/class_{i}/recall", scores["recall"][i])
        self._diagnostics = {
            "kind": "classification",
            "matrix": matrix.numpy(),
            "class_names": [f"class_{i}" for i in range(self.num_classes)],
            "images": self._val_images,
        }
        self._val_preds.clear()
        self._val_targets.clear()
        self._val_images = None

    def diagnostics(self):
        return getattr(self, "_diagnostics", None)
