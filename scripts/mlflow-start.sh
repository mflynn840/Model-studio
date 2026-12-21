#!/usr/bin/env bash
set -euo pipefail
repo_root="$(cd "$(dirname "$0")/.." && pwd)"
mlflow_home="$HOME/Mlflow"
if printenv MLFLOW_HOME >/dev/null 2>&1; then mlflow_home="$(printenv MLFLOW_HOME)"; fi
mkdir -p "$mlflow_home/artifacts" "$mlflow_home/postgres"
chmod 700 "$mlflow_home"
cp "$repo_root/infrastructure/mlflow/compose.yaml" "$mlflow_home/compose.yaml"
if [[ ! -s "$mlflow_home/.env" ]]; then
  password="$(openssl rand -hex 24)"
  umask 077
  printf 'POSTGRES_PASSWORD=%s\n' "$password" > "$mlflow_home/.env"
fi
chmod 600 "$mlflow_home/.env"
if systemctl --user is-active --quiet model-studio-mlflow.service; then
  echo "MLflow server already running (pid $(systemctl --user show -p MainPID --value model-studio-mlflow.service))."
  exit 0
fi
password="$(sed -n 's/^POSTGRES_PASSWORD=//p' "$mlflow_home/.env")"
postgres_bin="$mlflow_home/runtime/usr/lib/postgresql/16/bin"
local_pg=0
if [[ -x "$postgres_bin/pg_ctl" && -s "$mlflow_home/pgdata/PG_VERSION" ]]; then
  export LD_LIBRARY_PATH="$mlflow_home/runtime/usr/lib/x86_64-linux-gnu"
  if "$postgres_bin/pg_ctl" -D "$mlflow_home/pgdata" status >/dev/null 2>&1; then local_pg=1; fi
fi
if [[ "$local_pg" == 0 ]] && docker info >/dev/null 2>&1; then
  docker compose --project-directory "$mlflow_home" -f "$mlflow_home/compose.yaml" up -d postgres
  ready=0
  for _ in $(seq 1 60); do
    if docker compose --project-directory "$mlflow_home" -f "$mlflow_home/compose.yaml" exec -T postgres pg_isready -U mlflow -d mlflow >/dev/null 2>&1; then
      ready=1
      break
    fi
    sleep 2
  done
  if [[ "$ready" != 1 ]]; then
    echo "PostgreSQL did not become ready; inspect Docker Compose output." >&2
    exit 1
  fi
  printf 'docker\n' > "$mlflow_home/postgres.mode"
elif [[ "$local_pg" == 1 ]]; then
  printf 'local\n' > "$mlflow_home/postgres.mode"
else
  if [[ ! -x "$postgres_bin/initdb" ]]; then
    echo "Docker is unavailable and local PostgreSQL is not installed. Run scripts/install-local-postgres.sh first." >&2
    exit 1
  fi
  export LD_LIBRARY_PATH="$mlflow_home/runtime/usr/lib/x86_64-linux-gnu"
  if [[ ! -s "$mlflow_home/pgdata/PG_VERSION" ]]; then
    printf '%s\n' "$password" > "$mlflow_home/.pgpw"
    chmod 600 "$mlflow_home/.pgpw"
    "$postgres_bin/initdb" -D "$mlflow_home/pgdata" --username=mlflow \
      --auth-local=trust --auth-host=scram-sha-256 --pwfile="$mlflow_home/.pgpw" \
      --encoding=UTF8 --locale=C.UTF-8
    rm -f "$mlflow_home/.pgpw"
    "$postgres_bin/pg_ctl" -D "$mlflow_home/pgdata" -l "$mlflow_home/postgres.log" \
      -o "-h 127.0.0.1 -p 54329 -c listen_addresses=127.0.0.1 -c unix_socket_directories=$mlflow_home" start
    ready=0
    for _ in $(seq 1 30); do
      if "$postgres_bin/pg_isready" -h 127.0.0.1 -p 54329 -U mlflow -d postgres >/dev/null 2>&1; then
        ready=1
        break
      fi
      sleep 1
    done
    if [[ "$ready" != 1 ]]; then
      echo "Local PostgreSQL did not become ready; inspect $mlflow_home/postgres.log." >&2
      exit 1
    fi
    PGPASSWORD="$password" "$postgres_bin/psql" -h 127.0.0.1 -p 54329 -U mlflow -d postgres \
      -c 'CREATE DATABASE mlflow OWNER mlflow;'
  else
    "$postgres_bin/pg_ctl" -D "$mlflow_home/pgdata" -l "$mlflow_home/postgres.log" \
      -o "-h 127.0.0.1 -p 54329 -c listen_addresses=127.0.0.1 -c unix_socket_directories=$mlflow_home" start
  fi
  printf 'local\n' > "$mlflow_home/postgres.mode"
fi
systemd-run --user --unit=model-studio-mlflow.service \
  --property="WorkingDirectory=$repo_root" \
  --property="Restart=on-failure" --property="RestartSec=3" \
  --property="StandardOutput=append:$mlflow_home/mlflow.log" \
  --property="StandardError=append:$mlflow_home/mlflow.log" \
  "$repo_root/scripts/mlflow-server-entrypoint.sh"
server_pid="$(systemctl --user show -p MainPID --value model-studio-mlflow.service)"
printf '%s\n' "$server_pid" > "$mlflow_home/mlflow.pid"
for _ in $(seq 1 30); do
  if kill -0 "$server_pid" 2>/dev/null && curl --max-time 2 --fail --silent http://127.0.0.1:5000/health >/dev/null; then
    echo "MLflow is ready at http://127.0.0.1:5000 (pid $server_pid; PostgreSQL mode $(cat "$mlflow_home/postgres.mode"))."
    echo "Run: export MLFLOW_TRACKING_URI=http://127.0.0.1:5000"
    exit 0
  fi
  if ! systemctl --user is-active --quiet model-studio-mlflow.service; then
    echo "MLflow failed to start; inspect $mlflow_home/mlflow.log." >&2
    exit 1
  fi
  sleep 2
done
echo "MLflow did not become healthy; inspect $mlflow_home/mlflow.log." >&2
exit 1

