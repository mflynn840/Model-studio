#!/usr/bin/env bash
set -euo pipefail

machine_arch="$(uname -m)"
case "$machine_arch" in
  x86_64|amd64) compiler_arch=amd64 ;;
  aarch64|arm64) compiler_arch=arm64 ;;
  *)
    printf 'Unsupported SiMa compiler host architecture: %s\n' "$machine_arch" >&2
    exit 2
    ;;
esac

compiler_release="${SIMACLI_COMPILER_RELEASE:-model-compiler/${compiler_arch}@v3.0.0.1}"
sdk_release="${SIMACLI_SDK_RELEASE:-v3.0.0.1}"
install_dir="${SIMACLI_INSTALL_DIR:-$HOME/Mlflow/sima-model-compiler}"
release_stamp="$install_dir/.compiler-release"
repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if ! command -v sima-cli >/dev/null 2>&1; then
  echo "sima-cli is required; install and authenticate the vendor CLI first." >&2
  exit 127
fi

mkdir -p "$install_dir"

# The standalone host install requires system packages and administrator access.
# Keep the licensed bundle in the ignored user data directory and install it into
# the matching Palette SDK container instead.
download_bundle=false
if [[ ! -f "$install_dir/model-compiler-${compiler_arch}.zip" || ! -f "$release_stamp" ]]; then
  download_bundle=true
elif [[ "$(<"$release_stamp")" != "$compiler_release" ]]; then
  download_bundle=true
fi

if [[ "$download_bundle" == true ]]; then
  sima-cli neat install "$compiler_release" --install-dir "$install_dir" --download-only
  printf '%s\n' "$compiler_release" > "$release_stamp"
fi

cd "$install_dir"
printf 'When SDK setup prompts, use workspace %s and extensions directory %s/extensions.\n' \
  "$repo_root" "$install_dir"
printf 'Skip DevKit pairing if no board is attached, and select the local Model Compiler bundle.\n'
sima-cli neat install "sdk@$sdk_release"

printf 'Palette SDK %s setup finished. The Model Compiler archive is under %s.\n' \
  "$sdk_release" "$install_dir"
printf 'Enter the SDK with `sima-cli sdk neat`, then run `activate-model-compiler`.\n'
