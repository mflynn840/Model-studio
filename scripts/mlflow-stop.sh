#!/usr/bin/env bash
set -euo pipefail
mlflow_home="$HOME/Mlflow"
if printenv MLFLOW_HOME >/dev/null 2>&1; then mlflow_home="$(printenv MLFLOW_HOME)"; fi
pid_file="$mlflow_home/mlflow.pid"
if [[ ! -s "$pid_file" ]]; then
  echo "No MLflow PID file at $pid_file."
  exit 0
fi
pid="$(cat "$pid_file")"
if systemctl --user is-active --quiet model-studio-mlflow.service; then
  systemctl --user stop model-studio-mlflow.service
elif kill -0 "$pid" 2>/dev/null; then
  kill "$pid"
  for _ in $(seq 1 15); do
    kill -0 "$pid" 2>/dev/null || break
    sleep 1
  done
  if kill -0 "$pid" 2>/dev/null; then
    echo "MLflow did not stop after SIGTERM (pid $pid)." >&2
    exit 1
  fi
fi
rm -f "$pid_file"
if [[ -s "$mlflow_home/postgres.mode" ]]; then
  mode="$(cat "$mlflow_home/postgres.mode")"
  if [[ "$mode" == local && -x "$mlflow_home/runtime/usr/lib/postgresql/16/bin/pg_ctl" ]]; then
    export LD_LIBRARY_PATH="$mlflow_home/runtime/usr/lib/x86_64-linux-gnu"
    "$mlflow_home/runtime/usr/lib/postgresql/16/bin/pg_ctl" -D "$mlflow_home/pgdata" stop -m fast || true
  elif [[ "$mode" == docker ]] && docker info >/dev/null 2>&1; then
    docker compose --project-directory "$mlflow_home" -f "$mlflow_home/compose.yaml" stop postgres
  fi
fi
echo "MLflow server stopped."

