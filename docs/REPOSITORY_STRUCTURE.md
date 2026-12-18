# Proposed repository structure

The repository currently contains planning directories but no tracked implementation files. This is the intended dependency layout; adapt it to actual package structure as implementation begins.

```text
src/model_studio/
  core/          # IDs, errors, events, job state, provenance, filesystem/artifact contracts
  config/        # Hydra resolver and strict schemas
  registry/      # architecture/task/modality/plugin descriptors
  data/          # manifests, DVC, split/quality/leakage services
  modalities/    # storage, tensor contracts, transforms and visualizers
  blocks/        # native reusable PyTorch modules
  architectures/ # native family implementations; no UI imports
  adapters/      # thin adapters and dependency capability declarations
  training/      # Lightning and specialized backend bridges
  evaluation/    # metrics, reports and prediction artifacts
  optimization/  # surgery/pruning/quantization/distillation/NAS orchestration
  export/        # portable export and manifest construction
  deployment/    # target analysis and qualification coordinator
  mlops/         # DVC/MLflow/artifact registry clients
  api/ cli/      # public user surfaces
studio/          # web UI/backend; depends on public service contracts
workers/         # isolated environment definitions and entry points
configs/         # versioned Hydra groups
docs/            # source of truth for interfaces and status
tests/           # unit/property/numerical/integration/hardware shards
references/      # curated external reading corpus; never imported by package
```

Dependency direction: `api/cli/studio -> services/core -> contracts`; workers implement contracts; architecture adapters depend on core contracts but core does not import adapters. The `references/` directory is read-only evidence and cannot be in runtime `PYTHONPATH`.
