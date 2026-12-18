# Master requirements

Requirement IDs are stable references for implementation task records. Status is currently `planned` unless a linked evidence record establishes otherwise.

| ID range | Domain | Minimum product outcome | Current state |
|---|---|---|---|
| REQ-MS-CORE | Core/config/plugin | Local-first app with strict configs, stable contracts, capability-based plugins/workers, durable jobs, cancellation/retry, logs and offline operation | Planned |
| REQ-MS-DATA | Dataset Studio | Immutable dataset manifests, licensing/provenance, quality/leakage checks, deterministic splits, modality loaders/transforms and DVC lineage | Planned |
| REQ-MS-MOD | Modality support | Explicit tensor/storage/metadata/preprocess/augment/batch/eval/export contracts per modality | Planned |
| REQ-MS-ARCH | Architecture registry/builder | Versioned architecture descriptors, validated modules, block/family configs, graph/shape validation, serialization and evidence statuses | Planned |
| REQ-MS-TRAIN | Training Studio | Reproducible supervised/self-supervised/fine-tune workflows, distributed execution, checkpoint/resume, Lightning lifecycle adapter | Planned |
| REQ-MS-EVAL | Evaluation | Split-safe metrics, calibration, robustness/fairness where required, prediction inspection and report lineage | Planned |
| REQ-MS-OPT | Optimization | Graph surgery, pruning, quantization, distillation, HPO/NAS with parent/child artifact lineage and measured deltas | Planned |
| REQ-MS-EXPORT | Portable export | Versioned export profiles, explicit shape/opset policy, graph validation, independent runtime numerical check | Planned |
| REQ-MS-DEPLOY | Deployment Studio | DVC-addressed model package, compiler/SDK capability discovery, target quantization/compile, host/device test coordination, qualification | Planned |
| REQ-MS-MLOPS | MLOps | DVC data/artifacts, Hydra resolved configs, MLflow run metrics, registry promotion, model cards, rollback and reproducible release | Planned |
| REQ-MS-UI | UI/API | Accessible workflows for data, model, training, results, deployment and evidence states with loading/error/empty/permission handling | Planned |
| REQ-MS-SEC | Security/release | Least privilege, secret references, artifact integrity, dependency/SBOM/license review, audit logs and air-gapped operation | Planned |
| REQ-MS-TEST | Quality | Unit/property/numerical/gradient/integration/target/hardware/performance/system coverage with evidence provenance | Planned |

## Non-functional requirements

- Deterministic identity: canonical serialization and content hashes for config, data, code, weights, exported graph, compiled output, and evidence.
- Recoverability: durable job state, checkpoint-safe resume, idempotent stage keys, cancellation, and clear retryability.
- Extensibility: plugin API versions, schema migrations, capability discovery, no import-time plugin side effects.
- Isolation: native/optional dependencies separated by worker environment; SDK and accelerator libraries never required for base import.
- Security: access control for data/artifacts/devices, redacted secrets, verified source/download hashes, provenance/audit trail.
- Accuracy: explicit task metrics and error budgets for precision changes, quantization, and graph transformations.
- Edge performance: named target, software, firmware, input profile, pre/postprocess costs, percentile latency, throughput, memory, power/thermal when available.
- Offline use: local artifact store, mirrorable dependencies, no mandatory hosted tracking service.

## Acceptance convention

Requirements become accepted only when an implementation, tests, traceable evidence, and docs exist. A requirement with unavailable hardware or proprietary SDK access stays `blocked` with the missing dependency and a host-side path completed where possible.
