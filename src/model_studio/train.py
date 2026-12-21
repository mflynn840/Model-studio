"""Hydra entry point for reproducible Lightning training runs."""

from __future__ import annotations

import json
from pathlib import Path

import hydra
import lightning.pytorch as pl
import torch
from lightning.pytorch.callbacks import EarlyStopping, LearningRateMonitor, ModelCheckpoint
from lightning.pytorch.loggers import MLFlowLogger
from omegaconf import DictConfig, OmegaConf

from model_studio.callbacks import MLflowDiagnosticsCallback
from model_studio.data import (
    COCODetectionDataModule,
    SegmentationDataModule,
    SigMFDataModule,
    SyntheticDataModule,
    TextDataModule,
)
from model_studio.models import build_model, load_transfer_weights
from model_studio.modules import (
    CausalLanguageModelModule,
    ClassificationModule,
    DetectionModule,
    DistillationModule,
    ReconstructionModule,
    SegmentationModule,
)


def _plain(value):
    return OmegaConf.to_container(value, resolve=True) if OmegaConf.is_config(value) else value


def build_datamodule(config: DictConfig, model_task: str):
    values = dict(_plain(config))
    kind = values.pop("kind")
    values.pop("name", None)
    if kind == "synthetic":
        values["task"] = model_task
        return SyntheticDataModule(**values)
    if kind == "coco":
        return COCODetectionDataModule(**values)
    if kind == "segmentation":
        return SegmentationDataModule(**values)
    if kind == "sigmf":
        return SigMFDataModule(**values)
    if kind == "text":
        return TextDataModule(**values)
    raise ValueError(f"unknown data kind {kind!r}")


def build_task_module(cfg: DictConfig):
    model_cfg = cfg.model
    kwargs = dict(_plain(model_cfg.kwargs))
    model = build_model(model_cfg.name, **kwargs)
    if cfg.training.checkpoint:
        missing, unexpected = load_transfer_weights(model, cfg.training.checkpoint)
        print(
            f"Loaded transfer checkpoint: {len(missing)} missing, {len(unexpected)} unexpected keys"
        )
    names = list(model_cfg.get("class_names", [])) or None
    common = {
        "learning_rate": float(cfg.training.learning_rate),
        "weight_decay": float(cfg.training.weight_decay),
    }
    mode, task = cfg.training.mode, model_cfg.task
    if mode == "distill":
        if not cfg.training.teacher_checkpoint:
            raise ValueError("training.teacher_checkpoint is required when training.mode=distill")
        teacher = build_model(model_cfg.name, **kwargs)
        load_transfer_weights(teacher, cfg.training.teacher_checkpoint)
        return DistillationModule(
            model,
            teacher,
            temperature=float(cfg.training.distillation_temperature),
            alpha=float(cfg.training.distillation_alpha),
            **common,
        )
    if task == "classification":
        module = ClassificationModule(
            model, int(kwargs["num_classes"]), class_names=names, **common
        )
    elif task == "detection":
        module = DetectionModule(model, int(kwargs["num_classes"]), class_names=names, **common)
    elif task == "segmentation":
        module = SegmentationModule(model, int(kwargs["num_classes"]), class_names=names, **common)
    elif task == "reconstruction":
        module = ReconstructionModule(model, **common)
    elif task == "language_modeling":
        module = CausalLanguageModelModule(model, **common)
    else:
        raise ValueError(f"unsupported model task {task!r}")
    if mode == "fine_tune":
        module.set_transfer_trainable(
            bool(cfg.training.freeze_backbone), int(cfg.training.unfreeze_last_n)
        )
    elif mode != "train":
        raise ValueError(f"unknown training.mode {mode!r}")
    return module


def train(cfg: DictConfig):
    pl.seed_everything(int(cfg.seed), workers=True)
    torch.set_num_threads(int(cfg.training.num_threads))
    datamodule = build_datamodule(cfg.data, cfg.model.task)
    datamodule.setup("fit")
    module = build_task_module(cfg)
    if hasattr(datamodule, "class_names") and hasattr(module, "class_names"):
        module.class_names = list(datamodule.class_names)
    if cfg.model.task == "detection" and hasattr(datamodule, "train_set"):
        dataset = getattr(datamodule, "train_set", None)
        names = getattr(dataset, "idx_to_name", None)
        if names and hasattr(module, "class_names"):
            module.class_names = [names.get(i, f"class_{i}") for i in range(len(names))]

    output_dir = Path(str(cfg.output_dir)).expanduser()
    output_dir.mkdir(parents=True, exist_ok=True)
    logger = MLFlowLogger(
        experiment_name=str(cfg.experiment_name),
        run_name=str(cfg.run_name),
        tracking_uri=str(cfg.tracking_uri),
        log_model="all",
    )
    logger.log_hyperparams(
        {
            "model.name": str(cfg.model.name),
            "model.task": str(cfg.model.task),
            "data.name": str(cfg.data.name),
            "seed": int(cfg.seed),
            **{
                f"training.{k}": v
                for k, v in _plain(cfg.training).items()
                if isinstance(v, (str, int, float, bool)) and v is not None
            },
        }
    )
    checkpoint = ModelCheckpoint(
        dirpath=output_dir / "checkpoints",
        filename="epoch-{epoch:03d}",
        monitor="val/loss",
        mode="min",
        save_top_k=1,
        save_last=True,
    )
    callbacks = [
        checkpoint,
        LearningRateMonitor(logging_interval="epoch"),
        MLflowDiagnosticsCallback(),
    ]
    if int(cfg.training.max_epochs) > 1:
        callbacks.append(EarlyStopping(monitor="val/loss", mode="min", patience=5))
    trainer = pl.Trainer(
        accelerator=str(cfg.training.accelerator),
        devices=int(cfg.training.devices),
        precision=str(cfg.training.precision),
        max_epochs=int(cfg.training.max_epochs),
        limit_train_batches=cfg.training.limit_train_batches,
        limit_val_batches=cfg.training.limit_val_batches,
        log_every_n_steps=int(cfg.training.log_every_n_steps),
        logger=logger,
        callbacks=callbacks,
        default_root_dir=str(output_dir),
        deterministic=True,
        enable_model_summary=True,
    )
    trainer.fit(module, datamodule=datamodule)
    metrics = {
        key: float(value.detach().cpu()) if hasattr(value, "detach") else float(value)
        for key, value in trainer.callback_metrics.items()
        if isinstance(value, (int, float)) or hasattr(value, "detach")
    }
    (output_dir / "metrics.json").write_text(json.dumps(metrics, indent=2, sort_keys=True))
    (output_dir / "resolved-config.yaml").write_text(OmegaConf.to_yaml(cfg, resolve=True))
    return {
        "trainer": trainer,
        "module": module,
        "datamodule": datamodule,
        "metrics": metrics,
        "checkpoint": checkpoint.best_model_path,
    }


@hydra.main(version_base="1.3", config_path="conf", config_name="train")
def main(cfg: DictConfig) -> None:
    train(cfg)


if __name__ == "__main__":
    main()
