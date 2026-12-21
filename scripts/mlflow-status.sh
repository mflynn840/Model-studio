#!/usr/bin/env bash
set -euo pipefail
mlflow_home="$HOME/Mlflow"
if printenv MLFLOW_HOME >/dev/null 2>&1; then mlflow_home="$(printenv MLFLOW_HOME)"; fi
if systemctl --user is-active --quiet model-studio-mlflow.service; then
  echo "Process: running (pid $(systemctl --user show -p MainPID --value model-studio-mlflow.service))"
elif [[ -s "$mlflow_home/mlflow.pid" ]] && kill -0 "$(cat "$mlflow_home/mlflow.pid")" 2>/dev/null; then
  echo "Process: running (pid $(cat "$mlflow_home/mlflow.pid"))"
else
  echo "Process: stopped"
fi
if curl --max-time 2 --fail --silent http://127.0.0.1:5000/health >/dev/null; then
  echo "HTTP health: ready at http://127.0.0.1:5000"
else
  echo "HTTP health: unavailable"
fi
if [[ -d "$mlflow_home/postgres" ]]; then
  echo "PostgreSQL data: $mlflow_home/postgres"
fi
if [[ -s "$mlflow_home/postgres.mode" && "$(cat "$mlflow_home/postgres.mode")" == local ]]; then
  export LD_LIBRARY_PATH="$mlflow_home/runtime/usr/lib/x86_64-linux-gnu"
  "$mlflow_home/runtime/usr/lib/postgresql/16/bin/pg_ctl" -D "$mlflow_home/pgdata" status
  "$mlflow_home/runtime/usr/lib/postgresql/16/bin/pg_isready" -h 127.0.0.1 -p 54329 || true
fi

