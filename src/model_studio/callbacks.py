"""MLflow artifact callback for confusion matrices and prediction examples."""

from __future__ import annotations

import json
import tempfile
from pathlib import Path

import lightning.pytorch as pl
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import torch
from lightning.pytorch.callbacks import Callback


def _log_matrix(ax, matrix, names):
    image = ax.imshow(matrix, cmap="Blues")
    ax.set_title("Validation confusion matrix")
    ax.set_xlabel("Predicted")
    ax.set_ylabel("Actual")
    ax.set_xticks(range(len(names)), names, rotation=45, ha="right")
    ax.set_yticks(range(len(names)), names)
    for y in range(matrix.shape[0]):
        for x in range(matrix.shape[1]):
            ax.text(x, y, str(int(matrix[y, x])), ha="center", va="center", fontsize=7)
    return image


def render_diagnostics(payload: dict, output_dir: Path, epoch: int) -> list[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    if payload["kind"] == "language_modeling":
        path = output_dir / f"language-predictions-epoch-{epoch:04d}.txt"
        path.write_text(json.dumps(payload["text_samples"], ensure_ascii=False, indent=2))
        return [path]
    if "matrix" in payload:
        matrix = np.asarray(payload["matrix"])
        names = payload.get("class_names", [str(i) for i in range(matrix.shape[0])])
        fig, ax = plt.subplots(figsize=(max(5, len(names) * 0.7), max(4, len(names) * 0.6)))
        _log_matrix(ax, matrix, names)
        fig.tight_layout()
        path = output_dir / f"confusion-matrix-epoch-{epoch:04d}.png"
        fig.savefig(path, dpi=130)
        plt.close(fig)
        paths.append(path)
        scores = payload.get("map50_per_class")
        if scores is not None:
            score_path = output_dir / f"per-class-metrics-epoch-{epoch:04d}.json"
            score_names = payload.get("map_class_names", names)
            per_class = {
                name: (None if value != value else value)
                for name, value in zip(score_names, scores, strict=True)
            }
            score_path.write_text(json.dumps(per_class, indent=2, allow_nan=False))
            paths.append(score_path)
    images = payload.get("images")
    if payload["kind"] == "classification" and "images" in payload:
        images = payload["images"]
    if images:
        fig, axes = plt.subplots(
            3, max(1, len(images[0])), figsize=(3 * max(1, len(images[0])), 8), squeeze=False
        )
        if payload["kind"] == "reconstruction":
            rows = images
            titles = ["Noisy input", "Reconstruction", "Reference"]
            for row_idx, (row, title) in enumerate(zip(rows, titles, strict=True)):
                for col_idx, image in enumerate(row):
                    axes[row_idx, col_idx].imshow(_as_image(image))
                    axes[row_idx, col_idx].axis("off")
                axes[row_idx, 0].set_title(title)
        elif payload["kind"] == "segmentation":
            x, y, pred = images
            for i in range(min(x.shape[0], axes.shape[1])):
                axes[0, i].imshow(_as_image(x[i]))
                axes[0, i].set_title("Input")
                axes[1, i].imshow(y[i], vmin=0, vmax=len(payload.get("class_names", [])) - 1)
                axes[1, i].set_title("Target mask")
                axes[2, i].imshow(pred[i], vmin=0, vmax=len(payload.get("class_names", [])) - 1)
                axes[2, i].set_title("Predicted mask")
                for row in range(3):
                    axes[row, i].axis("off")
        elif payload["kind"] == "detection":
            x, decoded = images
            for i in range(min(x.shape[0], axes.shape[1])):
                axes[0, i].imshow(_as_image(x[i]))
                axes[0, i].set_title("Prediction")
                axes[0, i].axis("off")
                # The callback preview overlays model outputs; ground truth remains in the matrix.
                h, w = x[i].shape[-2:]
                for box, label, score in zip(*decoded[i], strict=True):
                    x0, y0, x1, y1 = (box * torch.tensor([w, h, w, h])).tolist()
                    axes[0, i].add_patch(
                        plt.Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, color="lime")
                    )
                    axes[0, i].text(
                        x0, y0, f"{int(label)}:{float(score):.2f}", color="white", fontsize=7
                    )
                for row in (1, 2):
                    axes[row, i].axis("off")
        elif payload["kind"] == "classification":
            x, y, pred = images
            for i in range(min(x.shape[0], axes.shape[1])):
                axes[0, i].imshow(_as_image(x[i]))
                axes[0, i].set_title(f"true {int(y[i])} / pred {int(pred[i])}")
                axes[0, i].axis("off")
                axes[1, i].axis("off")
                axes[2, i].axis("off")
        fig.tight_layout()
        path = output_dir / f"predictions-epoch-{epoch:04d}.png"
        fig.savefig(path, dpi=130)
        plt.close(fig)
        paths.append(path)
    return paths


def _as_image(tensor):
    image = torch.as_tensor(tensor).detach().float().cpu()
    if image.ndim == 2:
        return image.numpy()
    if image.shape[0] == 1:
        return image[0].numpy()
    if image.shape[0] in (3, 4):
        return image[:3].permute(1, 2, 0).clamp(0, 1).numpy()
    return image[0].numpy()


class MLflowDiagnosticsCallback(Callback):
    def __init__(self, artifact_path: str = "diagnostics"):
        self.artifact_path = artifact_path

    def on_validation_epoch_end(self, trainer: pl.Trainer, pl_module: pl.LightningModule):
        if trainer.sanity_checking or not hasattr(pl_module, "diagnostics"):
            return
        payload = pl_module.diagnostics()
        if not payload:
            return
        with tempfile.TemporaryDirectory(prefix="model-studio-diag-") as temp:
            files = render_diagnostics(payload, Path(temp), trainer.current_epoch)
            logger = trainer.logger
            if logger is not None and hasattr(logger, "experiment"):
                experiment = logger.experiment
                run_id = getattr(logger, "run_id", None)
                for path in files:
                    experiment.log_artifact(run_id, str(path), artifact_path=self.artifact_path)
            else:
                target = (
                    Path(trainer.default_root_dir)
                    / self.artifact_path
                    / f"epoch-{trainer.current_epoch:04d}"
                )
                target.mkdir(parents=True, exist_ok=True)
                for path in files:
                    (target / path.name).write_bytes(path.read_bytes())
