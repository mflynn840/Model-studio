# Agent roles

Roles describe review responsibilities, not separate services or autonomous agents that currently exist.

| Role | Owns | Must hand off |
|---|---|---|
| Architecture/specification | Stable interfaces, ADRs, task boundaries, status vocabulary | Versioned contract and affected task IDs |
| Model/data | Model construction, data lineage, splits, transforms, training and evaluation | Reproducible run/config/data evidence |
| MLOps/artifacts | Run state, DVC/MLflow integration, provenance, registries and recovery | Immutable manifests, hashes, migrations and failure behavior |
| Export/optimization | Surgery, quantization, distillation, NAS, portable export | Parent-child lineage and numerical/performance deltas |
| Runtime/SDK | SDK discovery, compiler/runtime adapters, device session lifecycle | Capability snapshot and append-only attempt reports |
| QA/performance | Test design, numerical comparisons, benchmark protocol, reliability | Reproducible results with environment and data identities |
| Integration/release | Cross-repository contracts, security, packaging, compatibility and release gates | Bundle/evidence compatibility review and rollback plan |

One task has one accountable implementer. A reviewer checks the task's acceptance criteria and evidence without rewriting unrelated components.
