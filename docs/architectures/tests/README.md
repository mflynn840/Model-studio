# Architecture test and acceptance matrix

No architecture tests are present in the tracked test tree yet. Tests must be added with each capability and named by architecture ID/version, not only generic family.

## Minimum per-architecture evidence

| Stage | Required checks |
|---|---|
| Construction | Valid config builds; invalid fields/ranges/cross-field rules fail before weight allocation; parameter count and output shapes match spec |
| Forward | Fixed reference input, expected outputs/ranks/layouts, finite values, masks/padding, min/odd/dynamic shapes |
| Gradient | Trainable parameters receive finite gradients; numerically sensitive ops use gradient check/reference comparison |
| Training | Tiny deterministic dataset, declared loss/metric, checkpoint save/resume, seed, validation/test isolation |
| Weights | Strict/partial key rules, missing/unexpected key report, checksum, source and weight licensing/provenance |
| Surgery | Graph invariants and output/metric comparison for each declared surgery; unsupported graph patterns reject |
| Quantization | Calibration disjointness, observer/config, error distribution, task metric delta, target-required precision |
| Export | ONNX checker and independent execution, graph/input/output metadata, static/dynamic boundaries; LiteRT/TensorRT are separate test jobs |
| Target | Operator analyzer, native compile logs, host/runtime functional compare, device execution; each target independent |
| Performance | Warmup policy, repeated samples, median/p90/p95/p99, throughput/batch, memory, preprocessing/postprocess, thermal/power if available |

## Fixtures and reproducibility

Store fixture generator version and seed, input/label hashes, config hash, source/model hashes, framework and exporter versions, device/runtime/firmware/toolchain IDs, tolerance, metrics, logs, and output hashes. Test data must be distributable under its own license. Never commit weight blobs or dataset samples into test fixtures without a documented rights decision.

## Acceptance

“Implemented” requires source review and unit/shape tests. “Training verified” requires a successful reproducible train/evaluate/checkpoint run. “Portable export verified” requires independent runtime parity. “Native compilation verified” requires target compiler output. “Host functional” and “physical hardware” require separate numerical evidence. “Performance verified” requires repeated target measurements with environment identifiers. “Production qualified” additionally requires release owner approval, rollout/rollback, monitoring, and artifact provenance. Missing hardware or SDK access is recorded as `blocked`, never as pass.
