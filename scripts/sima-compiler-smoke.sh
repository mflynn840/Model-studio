#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
fixture_dir="${SIMA_COMPILER_FIXTURE_DIR:-$repo_root/outputs/sima-compiler-validation}"
output_root="${SIMA_COMPILER_OUTPUT_DIR:-/sdk-extensions/model-studio-validation}"
input_shape="${SIMA_COMPILER_INPUT_SHAPE:-1,3,32,32}"
models=(cnn yolo unet vit denoising_autoencoder attention_autoencoder)

if ! python -c 'import afe' >/dev/null 2>&1; then
  echo "AFE is unavailable; enter the compatible SiMa SDK and run activate-model-compiler first." >&2
  exit 2
fi
if [[ ! -f "$fixture_dir/calibration.npz" ]]; then
  echo "Missing calibration fixture: $fixture_dir/calibration.npz" >&2
  exit 2
fi

mkdir -p "$output_root"
for model in "${models[@]}"; do
  onnx_path="$fixture_dir/$model.onnx"
  if [[ ! -f "$onnx_path" ]]; then
    echo "Missing ONNX fixture: $onnx_path" >&2
    exit 2
  fi

  echo "Compiling $model for Modalix"
  PYTHONPATH="$repo_root/src${PYTHONPATH:+:$PYTHONPATH}" python -m model_studio.sima_compile \
    --onnx "$onnx_path" \
    --calibration-npz "$fixture_dir/calibration.npz" \
    --output-dir "$output_root/$model" \
    --model-name "model_studio_$model" \
    --input-name input \
    --input-shape "$input_shape" \
    --target modalix
done

python - "$output_root" "${models[@]}" <<'PY'
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

output_root = Path(sys.argv[1])
models = sys.argv[2:]
results = []
for name in models:
    manifest_path = output_root / name / "sima-compile-manifest.json"
    manifest = json.loads(manifest_path.read_text())
    if manifest.get("software_execute") != "passed" or not manifest.get("compiled_archives"):
        raise SystemExit(f"Missing software execution or MPK evidence for {name}: {manifest_path}")
    results.append(manifest)

summary = {
    "schema": "model-studio.sima-compiler-smoke.v1",
    "created_at_utc": datetime.now(timezone.utc).isoformat(),
    "sdk_image": os.environ.get("SIMA_SDK_IMAGE", "ghcr.io/sima-neat/sdk:v3.0.0.1"),
    "model_sdk_version": results[0]["model_sdk_version"],
    "target": "modalix",
    "fixture_policy": "synthetic calibration and starter weights; compile/software smoke only",
    "device_validation": "not_run",
    "models": results,
}
(output_root / "smoke-summary.json").write_text(json.dumps(summary, indent=2) + "\n")
PY

echo "SiMa compiler smoke checks passed for: ${models[*]}"
echo "MPK archives, compile manifests, and smoke-summary.json: $output_root"
