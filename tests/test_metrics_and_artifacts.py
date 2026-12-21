import torch

from model_studio.callbacks import render_diagnostics
from model_studio.metrics import box_iou, confusion_matrix, detection_metrics


def test_class_confusion_matrix_and_iou():
    matrix = confusion_matrix(torch.tensor([0, 1, 1]), torch.tensor([0, 0, 1]), 2)
    assert matrix.tolist() == [[1, 0], [1, 1]]
    assert (
        box_iou(torch.tensor([[0.0, 0.0, 1.0, 1.0]]), torch.tensor([[0.0, 0.0, 1.0, 1.0]])).item()
        == 1
    )


def test_detection_map50_and_background_confusion():
    records = [
        {
            "boxes": torch.tensor([[0.1, 0.1, 0.5, 0.5]]),
            "labels": torch.tensor([0]),
            "pred_boxes": torch.tensor([[0.1, 0.1, 0.5, 0.5]]),
            "pred_labels": torch.tensor([0]),
            "scores": torch.tensor([0.9]),
        }
    ]
    metrics, matrix = detection_metrics(records, 1)
    assert metrics["map50"] == 1
    assert matrix.tolist() == [[1, 0], [0, 0]]


def test_diagnostic_artifacts_render(tmp_path):
    artifacts = render_diagnostics(
        {
            "kind": "classification",
            "matrix": [[2, 0], [1, 1]],
            "class_names": ["cat", "dog"],
            "images": (torch.rand(2, 3, 8, 8), torch.tensor([0, 1]), torch.tensor([0, 0])),
        },
        tmp_path,
        2,
    )
    assert {p.suffix for p in artifacts} == {".png"}
    assert len(artifacts) == 2
