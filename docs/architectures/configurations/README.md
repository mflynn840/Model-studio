# Architecture configuration contracts

Illustrative examples: [MLP classification](mlp-classification.example.yaml), [RF IQ classification](rf-iq-classification.example.yaml), and [target qualification](target-qualification.example.yaml). Placeholder digests and target versions are deliberate; these examples are not executable until a loader, registered adapter, immutable dataset refs, and discovered hardware capabilities exist.

Hydra config is a composition format, not a substitute for validation. Resolve config groups and CLI overrides, validate the resulting object against a versioned strict schema, write the resolved config, then compute its canonical digest before scheduling a run.

## Required common fields

```yaml
schema_version: 1
architecture:
  id: ms.arch.01.multilayer-perceptron-mlp
  implementation_kind: native-pytorch # native-pytorch | upstream-adapter | isolated-worker
  variant: default
  params: {} # architecture-specific, closed schema; unknown keys rejected
inputs: [] # references named tensor contracts; no implicit shape/layout/dtype
outputs: []
task:
  id: classification
  num_classes: 4
dependencies: # lock/artifact group identity; not arbitrary pip strings
  group: train-core
  lock_digest: null
provenance:
  upstream_url: null
  upstream_revision: null
  source_license: not-verified
  weight_license: not-verified
```

This is a schema example only; the named config is not yet registered in source. Architecture-specific fields must define type, default, range, units, shape impact, serialization compatibility, and invalid combinations. Values such as image size, input channels, sequence length, class count, precision, and batch size must not be duplicated inconsistently across model/data/task configs.

## Run config composition

Use groups for `architecture`, `modality`, `dataset`, `task`, `training`, `optimizer`, `scheduler`, `augmentation`, `distributed`, `optimization`, `export`, and `deployment`. Pin versions and migrations. A resolved run stores group choices, all overrides, schema version, lockfile digest, random seeds, and environment fingerprint. Secrets are references to an external secret provider, never literal values.

## Validation checklist

- Reject unknown fields and unsupported schema versions.
- Reject shapes that violate divisibility, head/channel, patch, or target constraints before allocating device memory.
- Validate cross-field rules, including task/output/loss compatibility and train/eval preprocessing agreement.
- Normalize scalar/list fields deterministically before hashing.
- Round-trip serialization and migration with golden fixtures.
- Keep references to dataset/model artifacts content-addressed and immutable.
