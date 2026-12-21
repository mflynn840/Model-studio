"""Ray Tune search around Lightning runs; metrics are reported at validation end."""

from __future__ import annotations

from pathlib import Path

import hydra
import lightning.pytorch as pl
import ray
import torch
from lightning.pytorch import Trainer
from lightning.pytorch.callbacks import ModelCheckpoint
from lightning.pytorch.loggers import MLFlowLogger
from mlflow.tracking import MlflowClient
from omegaconf import DictConfig, OmegaConf
from ray import tune
from ray.tune import RunConfig
from ray.tune.integration.pytorch_lightning import TuneReportCheckpointCallback
from ray.tune.schedulers import ASHAScheduler

from model_studio.callbacks import MLflowDiagnosticsCallback
from model_studio.train import build_datamodule, build_task_module


def _trial(config: dict, base_config: dict):
    torch.set_num_threads(2)
    cfg = OmegaConf.merge(OmegaConf.create(base_config), config)
    pl.seed_everything(int(cfg.seed), workers=True)
    data = build_datamodule(cfg.data, cfg.model.task)
    module = build_task_module(cfg)
    trial_id = tune.get_context().get_trial_id()
    logger = MLFlowLogger(
        experiment_name=str(cfg.experiment_name),
        run_name=f"{cfg.run_name}-{trial_id}",
        tracking_uri=str(cfg.tracking_uri),
        tags={"ray.trial_id": trial_id},
        log_model=False,
    )
    logger.log_hyperparams({"ray.trial_id": trial_id})
    callbacks = [
        ModelCheckpoint(monitor="val/loss", mode="min", save_top_k=1),
        MLflowDiagnosticsCallback(),
        TuneReportCheckpointCallback({"val_loss": "val/loss"}, on="validation_end"),
    ]
    trainer = Trainer(
        accelerator="cpu",
        devices=1,
        max_epochs=int(cfg.training.max_epochs),
        log_every_n_steps=int(cfg.training.log_every_n_steps),
        logger=logger,
        callbacks=callbacks,
        enable_checkpointing=True,
        enable_model_summary=False,
        enable_progress_bar=False,
        limit_train_batches=cfg.training.limit_train_batches,
        limit_val_batches=cfg.training.limit_val_batches,
    )
    try:
        trainer.fit(module, datamodule=data)
    except BaseException:
        logger.finalize("failed")
        raise
    else:
        # Close the experiment run before reporting to Ray. Reporting from a
        # validation hook can cause Ray to terminate the worker before Lightning
        # has finalized its logger.
        logger.finalize("success")


def run_tuning(cfg: DictConfig):
    ray.init(
        ignore_reinit_error=True,
        num_cpus=int(cfg.tuning.num_cpus),
        include_dashboard=False,
        runtime_env={
            "excludes": [
                ".git/**",
                ".venv/**",
                ".notebook/**",
                "references/**",
                "external/**",
                "docs/**",
                "outputs/**",
                "sima/**",
                "studio/**",
            ]
        },
    )
    try:
        base = OmegaConf.to_container(cfg, resolve=True)
        search = {
            "training": {
                "learning_rate": tune.loguniform(1e-4, 1e-2),
                "weight_decay": tune.loguniform(1e-6, 1e-3),
            },
        }
        scheduler = ASHAScheduler(
            metric="val_loss",
            mode="min",
            max_t=int(cfg.training.max_epochs),
            grace_period=1,
        )
        trainable = tune.with_parameters(_trial, base_config=base)
        trainable = tune.with_resources(
            trainable, {"cpu": int(cfg.tuning.cpus_per_trial), "gpu": 0}
        )
        tuner = tune.Tuner(
            trainable,
            param_space=search,
            tune_config=tune.TuneConfig(
                scheduler=scheduler,
                num_samples=int(cfg.tuning.num_samples),
            ),
            run_config=RunConfig(
                name=str(cfg.tuning.name),
                storage_path=str(Path(cfg.tuning.storage_path).expanduser().resolve()),
            ),
        )
        results = tuner.fit()
        client = MlflowClient(tracking_uri=str(cfg.tracking_uri))
        experiment = client.get_experiment_by_name(str(cfg.experiment_name))
        if experiment is not None:
            for result in results:
                trial_id = result.metrics.get("trial_id")
                if not trial_id:
                    continue
                runs = client.search_runs(
                    [experiment.experiment_id],
                    filter_string=f"tags.ray.trial_id = '{trial_id}'",
                    max_results=1,
                )
                if not runs:
                    continue
                completed_epochs = int(result.metrics.get("training_iteration", 0))
                if result.error is not None:
                    status = "FAILED"
                elif completed_epochs >= int(cfg.training.max_epochs):
                    status = "FINISHED"
                else:
                    # ASHA stopped this run early; preserve it as a pruned trial.
                    status = "KILLED"
                client.set_tag(runs[0].info.run_id, "ray.termination_status", status)
                client.set_terminated(runs[0].info.run_id, status=status)
        return results
    finally:
        ray.shutdown()


@hydra.main(version_base="1.3", config_path="conf", config_name="train")
def main(cfg: DictConfig):
    run_tuning(cfg)


if __name__ == "__main__":
    main()
