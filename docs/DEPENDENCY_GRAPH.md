# Dependency graph

```text
Core IDs/errors/events/config contracts
  -> plugin and capability registry
  -> dataset/artifact manifests
  -> modality/tensor contracts
  -> blocks -> architecture families -> task adapters
  -> training/evaluation -> optimization -> export
  -> deployment bundle -> SiMa Runtime qualification evidence
  -> Model Studio registry promotion

Hydra -> config composition/schema validation (core-facing)
DVC -> immutable dataset/model blob references
MLflow -> run/metric tracking (best-effort tracking adapter)
Lightning -> default training worker (optional worker dependency)
ONNX/LiteRT/TensorRT/Hailo/SiMa SDKs -> isolated export/compile workers
UI/API -> public service contracts only
```

No architecture module may depend on UI, MLflow availability, or hardware SDK imports. Data/artifact manifests are lower-level dependencies than training. Target qualification depends on portable artifact identity and explicit hardware/toolchain discovery. NAS hardware cost constraints depend on measured or toolchain-backed cost estimators; guessed MAC-to-latency conversions are not acceptable.

This is a planned dependency DAG. Machine-readable task prerequisites for the 568 architecture inventory are in `docs/tasks/dependency_graph.json`; those records must be reconciled with implementation task records as the platform is decomposed.
