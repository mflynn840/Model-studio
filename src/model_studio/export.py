"""Export native starter models to ONNX and check PyTorch/ONNX Runtime parity."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import torch

from model_studio.models import build_model, count_parameters, load_transfer_weights


def export_onnx(
    model,
    sample: torch.Tensor,
    output: str | Path,
    input_name: str = "input",
    output_name: str = "output",
    opset: int = 17,
) -> dict:
    output = Path(output).expanduser()
    output.parent.mkdir(parents=True, exist_ok=True)
    model.eval().cpu()
    sample = sample.cpu()
    with torch.no_grad():
        expected = model(sample).detach().cpu().numpy()
    torch.onnx.export(
        model,
        sample,
        output,
        input_names=[input_name],
        output_names=[output_name],
        opset_version=opset,
        do_constant_folding=True,
        dynamo=False,
    )
    import onnx
    import onnxruntime as ort

    graph = onnx.load(str(output))
    onnx.checker.check_model(graph)
    session = ort.InferenceSession(str(output), providers=["CPUExecutionProvider"])
    actual = session.run([output_name], {input_name: sample.numpy()})[0]
    max_abs = float(np.max(np.abs(expected - actual)))
    close = bool(np.allclose(expected, actual, rtol=2e-3, atol=2e-4))
    report = {
        "onnx": str(output.resolve()),
        "input_name": input_name,
        "input_shape": list(sample.shape),
        "output_shape": list(actual.shape),
        "max_absolute_error": max_abs,
        "onnxruntime_parity": close,
    }
    output.with_suffix(".parity.json").write_text(json.dumps(report, indent=2))
    if not close:
        raise RuntimeError(f"ONNX Runtime parity failed: max absolute error {max_abs}")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--model",
        choices=[
            "cnn",
            "signal_cnn",
            "vit",
            "yolo",
            "unet",
            "denoising_autoencoder",
            "attention_autoencoder",
            "llm",
        ],
        required=True,
    )
    parser.add_argument("--checkpoint")
    parser.add_argument("--output", required=True)
    parser.add_argument("--input-shape", default="1,3,64,64")
    parser.add_argument(
        "--model-kwargs", default="{}", help="JSON object passed to model constructor"
    )
    parser.add_argument("--input-name", default="input")
    parser.add_argument("--output-name", default="output")
    args = parser.parse_args()
    kwargs = json.loads(args.model_kwargs)
    model = build_model(args.model, **kwargs)
    if args.checkpoint:
        load_transfer_weights(model, args.checkpoint)
    shape = tuple(int(value) for value in args.input_shape.split(","))
    sample = torch.randn(shape)
    report = export_onnx(model, sample, args.output, args.input_name, args.output_name)
    report.update(
        {
            "model": args.model,
            "parameters": count_parameters(model),
            "checkpoint": str(Path(args.checkpoint).resolve()) if args.checkpoint else None,
        }
    )
    Path(args.output).with_suffix(".manifest.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
