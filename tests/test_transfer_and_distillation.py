import lightning.pytorch as pl
import torch
from lightning.pytorch.callbacks import Callback
from omegaconf import OmegaConf

from model_studio.data import SyntheticDataModule
from model_studio.models import build_model
from model_studio.train import build_task_module


class LossHistory(Callback):
    def __init__(self):
        self.values = []

    def on_train_epoch_end(self, trainer, pl_module):
        value = trainer.callback_metrics.get("train/loss_epoch")
        if value is not None:
            self.values.append(float(value.detach().cpu()))


def _config(mode, checkpoint, teacher_checkpoint=None):
    return OmegaConf.create(
        {
            "model": {
                "name": "cnn",
                "task": "classification",
                "kwargs": {"num_classes": 3, "width": 4},
            },
            "training": {
                "mode": mode,
                "checkpoint": str(checkpoint),
                "teacher_checkpoint": str(teacher_checkpoint) if teacher_checkpoint else None,
                "freeze_backbone": True,
                "unfreeze_last_n": 0,
                "learning_rate": 0.003,
                "weight_decay": 0.0,
                "distillation_alpha": 0.5,
                "distillation_temperature": 2.0,
            },
        }
    )


def test_fine_tuning_loads_checkpoint_and_freezes_backbone(tmp_path):
    source = build_model("cnn", num_classes=3, width=4)
    checkpoint = tmp_path / "source.ckpt"
    torch.save(
        {"state_dict": {f"model.{k}": v for k, v in source.state_dict().items()}}, checkpoint
    )

    module = build_task_module(_config("fine_tune", checkpoint))

    assert all(not p.requires_grad for p in module.model.backbone.parameters())
    assert all(p.requires_grad for p in module.model.head.parameters())
    assert torch.equal(module.model.head.weight, source.head.weight)
    module.train()
    assert not module.model.backbone.training


def test_fine_tuning_can_unfreeze_last_weighted_backbone_block(tmp_path):
    source = build_model("cnn", num_classes=3, width=4)
    checkpoint = tmp_path / "source.ckpt"
    torch.save(source.state_dict(), checkpoint)
    cfg = _config("fine_tune", checkpoint)
    cfg.training.unfreeze_last_n = 1

    module = build_task_module(cfg)

    assert any(parameter.requires_grad for parameter in module.model.backbone[-2].parameters())
    assert all(not parameter.requires_grad for parameter in module.model.backbone[0].parameters())
    module.train()
    assert not module.model.backbone.training


def test_distillation_training_reduces_loss_with_frozen_teacher(tmp_path):
    torch.set_num_threads(2)
    source = build_model("cnn", num_classes=3, width=4)
    checkpoint = tmp_path / "teacher.ckpt"
    torch.save(source.state_dict(), checkpoint)
    module = build_task_module(_config("distill", checkpoint, checkpoint))
    data = SyntheticDataModule(
        task="classification",
        batch_size=8,
        train_size=8,
        val_size=4,
        image_size=32,
        num_classes=3,
    )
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
        default_root_dir=tmp_path / "distillation",
    )

    trainer.fit(module, datamodule=data)

    assert all(not parameter.requires_grad for parameter in module.teacher.parameters())
    assert not module.teacher.training
    assert len(history.values) == 4
    assert history.values[-1] < history.values[0]
    assert module.diagnostics() is not None
