"""Compile an ONNX vision model with the installed SiMa Model Compiler SDK.

This wrapper deliberately performs no implicit downloads or installation. Run it
inside the activated SiMa SDK/Model Compiler environment.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path

import numpy as np


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def prepare_calibration_images(
    images: np.ndarray, input_shape: tuple[int, ...], sample_limit: int
) -> np.ndarray:
    """Return contiguous NHWC images for AFE calibration and software execution."""
    if len(input_shape) != 4 or input_shape[0] != 1:
        raise ValueError("Modalix image compilation requires a static NCHW batch size of one")
    if sample_limit < 1:
        raise ValueError("calibration_samples must be at least one")
    images = np.asarray(images, dtype=np.float32)
    if images.ndim == 3:
        images = images[None]
    if images.ndim != 4:
        raise ValueError("Modalix vision calibration currently expects a 4D image array")

    _, channels, height, width = input_shape
    if tuple(images.shape[1:]) == (channels, height, width):
        images = images.transpose(0, 2, 3, 1)
    elif tuple(images.shape[1:]) != (height, width, channels):
        raise ValueError(
            f"calibration data shape {images.shape} is incompatible with ONNX shape {input_shape}"
        )
    images = np.ascontiguousarray(images[:sample_limit])
    if len(images) == 0:
        raise ValueError("calibration data must contain at least one sample")
    return images


def output_shapes(outputs) -> dict[str, list[int]]:
    """Normalize Model SDK software output containers to a stable manifest map."""
    if isinstance(outputs, dict):
        values = outputs.items()
    elif isinstance(outputs, (list, tuple)):
        values = ((str(index), value) for index, value in enumerate(outputs))
    else:
        values = (("0", outputs),)
    return {name: list(np.asarray(value).shape) for name, value in values}


def compile_onnx_model(
    onnx_path: str | Path,
    calibration_npz: str | Path,
    output_dir: str | Path,
    input_name: str,
    input_shape: tuple[int, ...],
    calibration_key: str | None = None,
    model_name: str = "model_studio_model",
    target_name: str = "modalix",
    calibration_samples: int = 128,
) -> dict:
    if target_name != "modalix":
        raise ValueError("this Model Studio integration currently targets Modalix (gen2_target)")
    onnx_path, calibration_npz, output_dir = map(
        lambda x: Path(x).expanduser().resolve(), (onnx_path, calibration_npz, output_dir)
    )
    if not onnx_path.is_file() or not calibration_npz.is_file():
        raise FileNotFoundError("ONNX model and representative calibration NPZ must both exist")
    try:
        import afe
        from afe.apis.defines import (
            CalibrationMethod,
            QuantizationParams,
            gen2_target,
            quantization_scheme,
        )
        from afe.apis.loaded_net import load_model
        from afe.core.utils import convert_data_generator_to_iterable
        from afe.ir.tensor_type import ScalarType
        from afe.load.importers.general_importer import onnx_source
        from sima_utils.data.data_generator import DataGenerator
    except ImportError as exc:
        raise RuntimeError(
            "SiMa AFE is unavailable. Install a Model Compiler version compatible with the "
            "Palette SDK, enter that SDK with `sima-cli sdk neat`, and run "
            "`activate-model-compiler` before invoking this module."
        ) from exc

    key = calibration_key or input_name
    with np.load(calibration_npz) as bundle:
        if key not in bundle:
            raise KeyError(f"calibration archive has no array named {key!r}")
        images = prepare_calibration_images(bundle[key], input_shape, calibration_samples)

    importer = onnx_source(
        str(onnx_path), {input_name: input_shape}, {input_name: ScalarType.float32}
    )
    loaded_net = load_model(importer, target=gen2_target)
    calib_data = convert_data_generator_to_iterable(DataGenerator({input_name: images}))
    quantization = QuantizationParams(
        calibration_method=CalibrationMethod.from_str("mse"),
        activation_quantization_scheme=quantization_scheme(
            asymmetric=True, per_channel=False, bits=8
        ),
        weight_quantization_scheme=quantization_scheme(asymmetric=False, per_channel=True, bits=8),
    )
    sdk_net = loaded_net.quantize(calib_data, quantization, model_name=model_name)
    # Software execution catches incompatible input wiring before compilation.
    sdk_output = sdk_net.execute(inputs={input_name: np.ascontiguousarray(images[:1])})
    output_dir.mkdir(parents=True, exist_ok=True)
    sdk_net.save(model_name=model_name, output_directory=str(output_dir))
    sdk_net.compile(output_path=str(output_dir), tessellate_parameters=None)
    archives = sorted(output_dir.glob("*_mpk.tar.gz"))
    if not archives:
        raise RuntimeError(
            f"SiMa compiler finished without producing an MPK archive in {output_dir}"
        )
    compiled_archives = [
        {"path": str(path), "sha256": sha256(path), "bytes": path.stat().st_size}
        for path in archives
    ]
    report = {
        "schema": "model-studio.sima-compile.v1",
        "created_at_utc": datetime.now(UTC).isoformat(),
        "model_name": model_name,
        "target": target_name,
        "model_sdk_version": str(getattr(afe, "__version__", "unknown")),
        "input_name": input_name,
        "input_shape_nchw": list(input_shape),
        "calibration_samples": len(images),
        "calibration_npz_sha256": sha256(calibration_npz),
        "quantization": {
            "scheme": "int8",
            "activation": "asymmetric_per_tensor",
            "weights": "symmetric_per_channel",
            "calibration_method": "mse",
        },
        "software_execute": "passed",
        "software_output_shapes": output_shapes(sdk_output),
        "onnx": str(onnx_path),
        "onnx_sha256": sha256(onnx_path),
        "compiled_archives": compiled_archives,
        "device_validation": "not_run",
    }
    (output_dir / "sima-compile-manifest.json").write_text(json.dumps(report, indent=2))
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--onnx", required=True)
    parser.add_argument(
        "--calibration-npz", required=True, help="NPZ with representative input array"
    )
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--input-name", default="input")
    parser.add_argument("--input-shape", default="1,3,224,224", help="Static ONNX NCHW shape")
    parser.add_argument("--calibration-key")
    parser.add_argument("--model-name", default="model_studio_model")
    parser.add_argument("--target", choices=["modalix"], default="modalix")
    parser.add_argument("--calibration-samples", type=int, default=128)
    args = parser.parse_args()
    report = compile_onnx_model(
        args.onnx,
        args.calibration_npz,
        args.output_dir,
        args.input_name,
        tuple(int(v) for v in args.input_shape.split(",")),
        args.calibration_key,
        args.model_name,
        args.target,
        args.calibration_samples,
    )
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
