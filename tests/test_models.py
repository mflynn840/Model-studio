import torch

from model_studio.models import MODEL_REGISTRY, build_model, freeze_module, load_transfer_weights


def test_all_registered_models_have_finite_outputs():
    examples = {
        "cnn": ({"num_classes": 3, "width": 8}, torch.randn(2, 3, 32, 32)),
        "signal_cnn": ({"num_classes": 4, "width": 8}, torch.randn(2, 2, 128)),
        "vit": (
            {
                "num_classes": 3,
                "image_size": 32,
                "patch_size": 4,
                "dim": 32,
                "depth": 1,
                "heads": 4,
            },
            torch.randn(2, 3, 32, 32),
        ),
        "yolo": ({"num_classes": 3, "width": 8}, torch.randn(2, 3, 64, 64)),
        "unet": ({"in_channels": 3, "num_classes": 3, "width": 8}, torch.randn(2, 3, 32, 32)),
        "denoising_autoencoder": ({"in_channels": 3, "width": 8}, torch.rand(2, 3, 32, 32)),
        "attention_autoencoder": (
            {"in_channels": 3, "width": 8, "heads": 4},
            torch.rand(2, 3, 32, 32),
        ),
        "llm": (
            {"vocab_size": 258, "width": 32, "heads": 4, "layers": 1, "max_length": 16},
            torch.randint(2, 258, (2, 16)),
        ),
    }
    assert set(examples) == set(MODEL_REGISTRY)
    for name, (kwargs, sample) in examples.items():
        output = build_model(name, **kwargs)(sample)
        assert torch.isfinite(output).all(), name
        if name == "yolo":
            assert output.shape[-1] == 8
        elif name == "llm":
            assert output.shape == (2, 16, 258)
        elif name in {"denoising_autoencoder", "attention_autoencoder"}:
            assert output.shape == sample.shape


def test_checkpoint_loading_and_freezing(tmp_path):
    model = build_model("cnn", num_classes=3, width=8)
    path = tmp_path / "weights.pt"
    torch.save(model.state_dict(), path)
    clone = build_model("cnn", num_classes=3, width=8)
    missing, unexpected = load_transfer_weights(clone, path)
    assert not missing and not unexpected
    freeze_module(clone.backbone)
    assert all(not p.requires_grad for p in clone.backbone.parameters())
