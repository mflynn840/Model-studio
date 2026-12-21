import pytest
import torch

from model_studio.export import export_onnx
from model_studio.models import build_model


@pytest.mark.parametrize(
    ("name", "kwargs", "shape"),
    [
        ("cnn", {"num_classes": 3, "width": 4}, (1, 3, 32, 32)),
        ("signal_cnn", {"num_classes": 3, "width": 4}, (1, 2, 128)),
        (
            "vit",
            {
                "num_classes": 3,
                "image_size": 32,
                "patch_size": 4,
                "dim": 32,
                "depth": 1,
                "heads": 4,
            },
            (1, 3, 32, 32),
        ),
        ("yolo", {"num_classes": 3, "width": 4}, (1, 3, 32, 32)),
        ("unet", {"num_classes": 3, "width": 4}, (1, 3, 32, 32)),
        ("denoising_autoencoder", {"in_channels": 3, "width": 4}, (1, 3, 32, 32)),
        (
            "attention_autoencoder",
            {"in_channels": 3, "width": 4, "heads": 4},
            (1, 3, 32, 32),
        ),
        (
            "llm",
            {"vocab_size": 258, "width": 32, "heads": 4, "layers": 1, "max_length": 16},
            (1, 16),
        ),
    ],
)
def test_registered_model_onnx_export_has_runtime_parity(name, kwargs, shape, tmp_path):
    model = build_model(name, **kwargs)
    sample = torch.randint(2, 258, shape) if name == "llm" else torch.randn(shape)
    report = export_onnx(model, sample, tmp_path / f"{name}.onnx")

    assert report["onnxruntime_parity"] is True
    assert report["input_shape"] == list(shape)
    assert report["output_shape"]
    assert (tmp_path / f"{name}.parity.json").is_file()
