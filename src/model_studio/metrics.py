"""Small dependency-light metric implementations shared by Lightning tasks."""

from __future__ import annotations

import torch
from torch import Tensor


def confusion_matrix(target: Tensor, prediction: Tensor, classes: int) -> Tensor:
    target, prediction = target.reshape(-1).long(), prediction.reshape(-1).long()
    valid = (target >= 0) & (target < classes) & (prediction >= 0) & (prediction < classes)
    return torch.bincount(
        target[valid] * classes + prediction[valid], minlength=classes * classes
    ).reshape(classes, classes)


def class_scores(matrix: Tensor) -> dict[str, Tensor]:
    matrix = matrix.float()
    tp = matrix.diag()
    precision = tp / matrix.sum(0).clamp_min(1)
    recall = tp / matrix.sum(1).clamp_min(1)
    f1 = 2 * precision * recall / (precision + recall).clamp_min(1e-12)
    return {
        "precision": precision,
        "recall": recall,
        "f1": f1,
        "support": matrix.sum(1),
        "accuracy": tp.sum() / matrix.sum().clamp_min(1),
    }


def box_iou(boxes1: Tensor, boxes2: Tensor) -> Tensor:
    if boxes1.numel() == 0 or boxes2.numel() == 0:
        return boxes1.new_zeros((boxes1.shape[0], boxes2.shape[0]))
    top_left = torch.maximum(boxes1[:, None, :2], boxes2[None, :, :2])
    bottom_right = torch.minimum(boxes1[:, None, 2:], boxes2[None, :, 2:])
    intersection = (bottom_right - top_left).clamp_min(0).prod(dim=-1)
    area_a = (boxes1[:, 2:] - boxes1[:, :2]).clamp_min(0).prod(dim=-1)
    area_b = (boxes2[:, 2:] - boxes2[:, :2]).clamp_min(0).prod(dim=-1)
    return intersection / (area_a[:, None] + area_b[None, :] - intersection).clamp_min(1e-9)


def detection_metrics(
    records: list[dict], classes: int, iou_threshold: float = 0.5
) -> tuple[dict, Tensor]:
    """Compute class AP@IoU and a background-aware confusion matrix."""
    matrix = torch.zeros(classes + 1, classes + 1, dtype=torch.long)
    ap_by_class = []
    for cls in range(classes):
        predictions, total_gt = [], 0
        for image_idx, record in enumerate(records):
            gt_mask = record["labels"] == cls
            gt_boxes = record["boxes"][gt_mask]
            total_gt += len(gt_boxes)
            pred_mask = record["pred_labels"] == cls
            for box, score in zip(
                record["pred_boxes"][pred_mask], record["scores"][pred_mask], strict=True
            ):
                predictions.append((float(score), image_idx, box))
        matched = {
            i: torch.zeros((int((r["labels"] == cls).sum()),), dtype=torch.bool)
            for i, r in enumerate(records)
        }
        predictions.sort(key=lambda item: item[0], reverse=True)
        tp, fp = [], []
        for _score, image_idx, box in predictions:
            gt = records[image_idx]["boxes"][records[image_idx]["labels"] == cls]
            if gt.numel() == 0:
                tp.append(0.0)
                fp.append(1.0)
                continue
            ious = box_iou(box[None], gt)[0]
            value, index = ious.max(dim=0)
            if value >= iou_threshold and not matched[image_idx][index]:
                matched[image_idx][index] = True
                tp.append(1.0)
                fp.append(0.0)
            else:
                tp.append(0.0)
                fp.append(1.0)
        if total_gt == 0:
            ap_by_class.append(float("nan"))
        elif not tp:
            ap_by_class.append(0.0)
        else:
            t = torch.tensor(tp).cumsum(0)
            f = torch.tensor(fp).cumsum(0)
            recall = t / total_gt
            precision = t / (t + f).clamp_min(1e-12)
            # 101 point interpolated AP.
            ap_by_class.append(
                float(
                    torch.stack(
                        [
                            precision[recall >= r].max()
                            if (recall >= r).any()
                            else torch.tensor(0.0)
                            for r in torch.linspace(0, 1, 101)
                        ]
                    ).mean()
                )
            )
    # Confusion matrix from greedy class-agnostic IoU matching per image.
    for record in records:
        gt_boxes, gt_labels = record["boxes"], record["labels"]
        pred_boxes, pred_labels = record["pred_boxes"], record["pred_labels"]
        used = set()
        if len(gt_boxes) and len(pred_boxes):
            ious = box_iou(gt_boxes, pred_boxes)
            pairs = [
                (float(ious[g, p]), g, p)
                for g in range(len(gt_boxes))
                for p in range(len(pred_boxes))
            ]
            for score, g, p in sorted(pairs, reverse=True):
                if score < iou_threshold:
                    break
                if g in used or p in used:
                    continue
                used.add(g)
                matrix[int(gt_labels[g]), int(pred_labels[p])] += 1
                # Retain prediction indices through a separate set below.
                if "_used_pred" not in record:
                    record["_used_pred"] = set()
                record["_used_pred"].add(p)
        for g, label in enumerate(gt_labels.tolist()):
            if g not in used:
                matrix[label, classes] += 1
        used_pred = record.pop("_used_pred", set())
        for p, label in enumerate(pred_labels.tolist()):
            if p not in used_pred:
                matrix[classes, int(label)] += 1
    valid = [v for v in ap_by_class if v == v]
    return {
        "map50": sum(valid) / len(valid) if valid else 0.0,
        "map50_per_class": ap_by_class,
    }, matrix
