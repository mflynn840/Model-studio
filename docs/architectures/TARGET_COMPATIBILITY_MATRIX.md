# Target compatibility matrix

No target compatibility is inferred from PyTorch training, ONNX checking, or another accelerator's success. Every row is per architecture revision, exported graph digest, quantized artifact, toolchain version, runtime version, and hardware revision.

| Target/export path | Compatibility analysis | Quantization | Native compilation | Host function | Physical execution | Performance |
|---|---|---|---|---|---|---|
| ONNX portable graph | Not verified for all inventory rows | Per-model method not verified | N/A | Independent runtime test required | N/A | Host-only baseline required |
| LiteRT | Not analyzed | Per-model method not verified | Delegate/device compile is separate evidence | Not verified | Not verified | Not verified |
| TensorRT | Not analyzed | Per-engine precision/calibration required | Not verified | Not verified | Not verified | Not verified |
| Hailo | Not analyzed | SDK-specific calibration and quantization required | SDK/device-specific | Not verified | Not verified | Not verified |
| SiMa Modalix | SDK/operator evidence not discovered in this workspace | Compiler contract to be discovered | Requires licensed SDK and matching target/firmware | Requires runtime contract | Requires physical Modalix evidence | Requires repeatable device benchmark |

For every target, analyze operator coverage, graph restrictions, static/dynamic shapes, supported layout/dtypes/precisions, quantization method, calibration volume, preprocessing placement, unsupported-node surgery, memory, concurrency, batch, compiler flags, runtime ABI, hardware revision, and SDK license constraints. Store `supported`, `unsupported`, `unverified`, or `blocked` with evidence. `unsupported` requires positive evidence of a constraint; lack of evidence is `unverified`.

Qualification sequence: pin graph and toolchain -> target analyze -> quantize/calibrate -> compile -> verify artifact -> host functional compare -> device functional compare -> repeated steady-state benchmark -> power/thermal and soak checks -> release review. Any change in artifact/SDK/runtime/firmware invalidates the scope defined by compatibility policy.
