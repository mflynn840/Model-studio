import lightning.pytorch as pl
import pytest
import torch
from lightning.pytorch.callbacks import Callback

from model_studio.data import SyntheticDataModule
from model_studio.models import build_model
from model_studio.modules import (
    CausalLanguageModelModule,
    ClassificationModule,
    DetectionModule,
    ReconstructionModule,
    SegmentationModule,
)


class LossHistory(Callback):
    def __init__(self):
        self.values = []

    def on_train_epoch_end(self, trainer, pl_module):
        metrics = trainer.callback_metrics
        value = metrics.get("train/loss_epoch", metrics.get("train/loss"))
        if value is not None:
            self.values.append(float(value.detach().cpu()))


@pytest.mark.parametrize(
    "case",
    [
        "cnn",
        "signal_cnn",
        "vit",
        "yolo",
        "unet",
        "denoising_autoencoder",
        "attention_autoencoder",
        "llm",
    ],
)
def test_lightning_models_fit_and_reduce_loss(case, tmp_path):
    torch.set_num_threads(2)
    classes = 3
    common = dict(
        batch_size=8,
        train_size=8,
        val_size=4,
        num_classes=classes,
        image_size=32,
        sequence_length=16,
    )
    if case in {"cnn", "vit"}:
        task, model = (
            "classification",
            build_model(case, num_classes=classes, width=8)
            if case == "cnn"
            else build_model(
                "vit", num_classes=classes, image_size=32, patch_size=4, dim=32, depth=1, heads=4
            ),
        )
        module = ClassificationModule(model, classes, learning_rate=0.003)
    elif case == "signal_cnn":
        task = "classification"
        model = build_model("signal_cnn", num_classes=classes, width=8)
        module = ClassificationModule(model, classes, learning_rate=0.003)
        # This case uses the synthetic image data shape only to exercise 1D below.
        from torch.utils.data import Dataset

        class SignalDataset(Dataset):
            def __len__(self):
                return 8

            def __getitem__(self, i):
                x = torch.zeros(2, 128)
                x[i % 2, 16:48] = 1
                return x, torch.tensor(i % classes)

        class SignalDM(SyntheticDataModule):
            def setup(self, stage=None):
                self.train_dataset = SignalDataset()
                self.val_dataset = SignalDataset()

        data = SignalDM(task=task, **common)
    elif case == "yolo":
        task, model = "detection", build_model("yolo", num_classes=classes, width=8)
        module = DetectionModule(model, classes, learning_rate=0.003)
    elif case == "unet":
        task, model = (
            "segmentation",
            build_model("unet", in_channels=3, num_classes=classes, width=8),
        )
        module = SegmentationModule(model, classes, learning_rate=0.003)
    elif case in {"denoising_autoencoder", "attention_autoencoder"}:
        task = "reconstruction"
        model = build_model(
            case,
            in_channels=3,
            width=8,
            **({"heads": 4} if case == "attention_autoencoder" else {}),
        )
        module = ReconstructionModule(model, learning_rate=0.003)
    else:
        task = "language_modeling"
        model = build_model("llm", vocab_size=258, width=32, heads=4, layers=1, max_length=16)
        module = CausalLanguageModelModule(model, learning_rate=0.003)

    if case != "signal_cnn":
        data = SyntheticDataModule(task=task, **common)
    data.setup("fit")
    history = LossHistory()
    trainer = pl.Trainer(
        accelerator="cpu",
        devices=1,
        max_epochs=4,
        logger=False,
        callbacks=[history],
        enable_checkpointing=False,
        enable_model_summary=False,
        enable_progress_bar=False,
        num_sanity_val_steps=0,
        limit_train_batches=1,
        limit_val_batches=1,
        default_root_dir=tmp_path / case,
    )
    trainer.fit(module, datamodule=data)
    assert len(history.values) == 4
    assert all(torch.isfinite(torch.tensor(history.values)))
    assert history.values[-1] < history.values[0], (case, history.values)
    assert module.diagnostics() is not None
