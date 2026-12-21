"""Run the Hydra starter configuration from values in params.yaml."""

import subprocess
from pathlib import Path

import yaml

if __name__ == "__main__":
    params = yaml.safe_load(Path("params.yaml").read_text())
    command = [
        "uv",
        "run",
        "--project",
        ".",
        "python",
        "-m",
        "model_studio.train",
        f"model={params['model']['name']}",
        f"data={params['data']['name']}",
        f"training.max_epochs={params['training']['max_epochs']}",
        f"seed={params['seed']}",
        "hydra.run.dir=outputs/dvc-train",
    ]
    raise SystemExit(subprocess.call(command))
