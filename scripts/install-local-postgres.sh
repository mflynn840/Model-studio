#!/usr/bin/env bash
# Extract Ubuntu PostgreSQL packages beneath ~/Mlflow without changing system packages.
set -euo pipefail
mlflow_home="$HOME/Mlflow"
if printenv MLFLOW_HOME >/dev/null 2>&1; then mlflow_home="$(printenv MLFLOW_HOME)"; fi
version="$(printenv POSTGRES_VERSION 2>/dev/null || printf '16')"
download_dir="$mlflow_home/downloads"
runtime="$mlflow_home/runtime"
mkdir -p "$download_dir" "$runtime"
if ! command -v apt-get >/dev/null || ! command -v dpkg-deb >/dev/null; then
  echo "This installer supports Debian/Ubuntu hosts with apt-get and dpkg-deb." >&2
  exit 1
fi
(
  cd "$download_dir"
  apt-get download "postgresql-$version" "postgresql-client-$version" libpq5
)
for package in "$download_dir"/postgresql-"$version"_*.deb \
               "$download_dir"/postgresql-client-"$version"_*.deb \
               "$download_dir"/libpq5_*.deb; do
  dpkg-deb -x "$package" "$runtime"
done
test -x "$runtime/usr/lib/postgresql/$version/bin/pg_ctl"
echo "Extracted PostgreSQL $version under $runtime (no system package installation)."

