#!/usr/bin/env bash
set -euo pipefail
repo_root="$(cd "$(dirname "$0")/.." && pwd)"
mlflow_home="$HOME/Mlflow"
if printenv MLFLOW_HOME >/dev/null 2>&1; then mlflow_home="$(printenv MLFLOW_HOME)"; fi
password="$(sed -n 's/^POSTGRES_PASSWORD=//p' "$mlflow_home/.env")"
backend_uri="postgresql+psycopg://mlflow:$password@127.0.0.1:54329/mlflow"
exec env MLFLOW_TRACKING_URI="http://127.0.0.1:5000" \
  "$repo_root/.venv/bin/mlflow" server \
  --backend-store-uri "$backend_uri" \
  --artifacts-destination "$mlflow_home/artifacts" \
  --serve-artifacts --host 127.0.0.1 --port 5000 --workers 1

