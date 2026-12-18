# Architecture decision index

These records state planned design choices; they are not proof of implementation. Revisit a decision when evidence or requirements change, and preserve a dated superseding record instead of silently rewriting released interfaces.

## Model Studio platform

The following decisions are recorded in [MASTER_ARCHITECTURE.md](../MASTER_ARCHITECTURE.md):

- **ADR-MS-001:** Keep a small core with native modules, versioned adapters, and isolated workers.
- **ADR-MS-002:** Use PyTorch modules with Lightning as the default training lifecycle adapter.
- **ADR-MS-003:** Compose with Hydra and validate/freeze with strict versioned schemas.
- **ADR-MS-004:** Use DVC identities for large dataset/model artifacts and Git for code/manifests.
- **ADR-MS-005:** Use MLflow for run tracking; immutable artifact manifests remain authoritative.
- **ADR-MS-006:** Require independent, evidence-backed lifecycle gates before promotion.
- **ADR-MS-007:** Make tensor semantics explicit and versioned instead of inferring layout or normalization.

## Training and MLOps lifecycle

See [ML_LIFECYCLE_AND_MLOPS.md](../lifecycle/ML_LIFECYCLE_AND_MLOPS.md): ADR-LIFE-001 through ADR-LIFE-005 cover model lineage ownership, DVC/MLflow roles, Hydra/schema validation, Lightning boundaries, and append-only evidence transitions.

## SiMa Runtime boundary

See the companion SiMa Runtime [Model Studio deployment contract](https://github.com/mflynn840/Sima-runtime/blob/main/docs/model-deployment/model-studio-contract.md) and [runtime architecture](https://github.com/mflynn840/Sima-runtime/blob/main/docs/model-deployment/runtime-architecture.md). Their bundle, capability discovery, append-only evidence, session ownership, and qualification decisions are runtime-owned; SDK/device-dependent behavior stays pending until verified.
