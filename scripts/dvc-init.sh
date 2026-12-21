#!/usr/bin/env bash
set -euo pipefail
repo_root="$(cd "$(dirname "$0")/.." && pwd)"
mlflow_home="$HOME/Mlflow"
if printenv MLFLOW_HOME >/dev/null 2>&1; then mlflow_home="$(printenv MLFLOW_HOME)"; fi
mkdir -p "$mlflow_home/dvcstore"
cd "$repo_root"
if [[ ! -d .dvc ]]; then
  uv run --project "$repo_root" dvc init --no-scm
fi
if ! uv run --project "$repo_root" dvc remote list | awk '{print $1}' | grep -qx local; then
  uv run --project "$repo_root" dvc remote add -d local "$mlflow_home/dvcstore"
fi
echo "DVC local remote is $mlflow_home/dvcstore"

