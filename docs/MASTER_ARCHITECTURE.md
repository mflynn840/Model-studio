# Model Studio architecture and decisions

## 1. Purpose and current state

Model Studio is a local-first ML development and deployment qualification
platform. It owns model and dataset lineage from dataset registration through
portable export and compiler preparation. Sima-runtime owns runtime packaging,
device execution, profiling, and device evidence; it does not own training,
datasets, or model selection.

The current native training foundation and its exact scope are documented in
[MODEL_STUDIO_TRAINING_AND_DEPLOYMENT.md](implementation/MODEL_STUDIO_TRAINING_AND_DEPLOYMENT.md).
The broader architecture catalog and platform plans are still proposals unless
they cite implementation and verification evidence. Local directories under
external/ are references and must be preserved. No SiMa hardware support is
claimed without compiler and device evidence.

## 2. Architectural decisions

### ADR-MS-001: Core plus isolated adapters

Keep the core package limited to stable contracts, registries, configuration validation, provenance, orchestration, and framework-neutral artifact metadata. Architecture families use one of three execution boundaries:

1. **Native PyTorch modules** for foundational blocks and families where configuration, model surgery, NAS, or embedded constraints require first-party control.
2. **Versioned upstream adapters** for established libraries when their maintenance and variants outweigh the cost of reimplementation.
3. **Isolated worker backends** for specialized stacks, research code, native extensions, or incompatible dependency trees.

The registry must record which boundary applies and why. A plugin declares API version, supported tasks/modalities, optional dependencies, serialization version, license metadata, and capabilities. Importing the registry must not import every plugin.

### ADR-MS-002: PyTorch training API with Lightning orchestration

PyTorch is the primary tensor/model API. PyTorch Lightning is the default experiment lifecycle adapter for supervised and self-supervised jobs. A specialized backend may implement the same job/artifact events when Lightning does not fit, but must emit the common run manifest. Model definitions remain ordinary `torch.nn.Module` instances and must not depend on Lightning for inference or export.

### ADR-MS-003: Hydra for composition, strict schemas for validation

Hydra composes named model, data, task, training, optimization, and target configurations. Resolve and freeze the final config before a run starts; validate it against versioned schemas, reject unknown keys, validate cross-field constraints, and store the resolved config plus digest with every run. CLI overrides are recorded as provenance.

### ADR-MS-004: DVC for large data and model artifacts; Git for small metadata

Use Git for code, schemas, small manifests, and documentation. Use DVC to address dataset/model blobs through content hashes and named remotes. Every dataset reference resolves to immutable content; every derived artifact records parent hashes and transformation versions. DVC availability is optional for read-only/offline inspection but required for managed dataset promotion.

### ADR-MS-005: MLflow for experiment tracking, not artifact authority

MLflow stores parameters, metrics, events, and artifact references. The Model Studio artifact manifest and DVC object identity remain authoritative. MLflow outage must not corrupt a training checkpoint; the worker queues locally durable events and reports synchronization state.

### ADR-MS-006: Deployment as an evidence-backed state machine

A model cannot be promoted based on successful training or ONNX export alone. Each target is tracked independently through:

`specified -> trained -> evaluated -> portable-export-verified -> target-analyzed -> quantized -> compiled -> host-validated -> hardware-executed -> performance-qualified -> production-qualified`.

Failures preserve evidence and return the artifact to the last valid state. Retrying a stage is idempotent by input digest, toolchain version, config digest, and target identity.

### ADR-MS-007: Canonical tensors are explicit, not guessed

Every model input/output is declared with semantic name, rank, axis names, dtype, layout, shape constraints, value range/normalization, dynamic axes, optionality, and preprocessing ownership. No universal channel layout, dtype, normalization, or dynamic-shape support is assumed. All conversions are named transforms in the manifest.

## 3. Component boundaries

```text
UI / CLI / API
    -> Job and Pipeline Orchestrator
        -> Config Resolver (Hydra + strict schema)
        -> Dataset and Artifact Services (DVC identities)
        -> Plugin Registry
            -> Architecture / Task / Modality adapters (worker environments)
        -> Training / Evaluation workers (PyTorch, Lightning by default)
        -> Optimization workers (surgery, pruning, QAT/PTQ, distillation, NAS)
        -> Export workers (portable formats and target adapters)
        -> Qualification coordinator
            -> SiMa Runtime contract -> device execution evidence
        -> Tracking adapter (MLflow)
```

Dependency direction is inward: UI and workers depend on public core contracts; core does not import UI, SDKs, or optional architecture packages. Runtime workers communicate through versioned manifests and job APIs, not direct imports of another repository's private modules.

## 4. Canonical contracts

### Architecture descriptor

`ArchitectureDescriptor` contains `architecture_id`, `family_id`, `api_version`, `implementation_kind`, `implementation_version`, `source_revision`, `source_license`, `weight_license_refs`, `dependency_group`, `supported_tasks`, `supported_modalities`, `input_contracts`, `output_contracts`, `config_schema_ref`, `capabilities`, and `evidence_refs`.

IDs are stable and never reused. A breaking input/config/output change requires a new API/config version and migration. A display-name change does not change the ID.

### Job and artifact lineage

Every run has a unique `run_id`, immutable resolved-config digest, code revision, environment lock digest, seed policy, dataset content hashes, architecture descriptor/version, checkpoint hashes, metrics with split identity, and timestamps. An artifact manifest also records parent artifacts, transformations, exporter/toolchain versions, input/output tensor contracts, license/provenance, and validation evidence.

### Capability evidence

Capabilities use explicit values `supported`, `unsupported`, `unverified`, or `blocked`. Evidence includes method, tool and version, host/device identifiers, test data hashes, tolerance policy, date, result, and logs. Unknown is not silently converted to supported.

## 5. Model construction and reusable blocks

Architecture construction uses validated declarative configs and factories. Factories resolve a descriptor, validate config, construct modules, and expose a model graph. Shape inference runs on meta tensors or an equivalent no-allocation path where possible; dynamic or data-dependent shapes are marked unknown rather than guessed. Graph validation checks names, dimensions, cycles, device/dtype constraints, and output reachability before training.

Native blocks must document constructor parameters, forward contract, shape formula, parameter count, initialization, numerical stability, gradient behavior, serialization behavior, export constraints, quantization notes, and tests. Composition supports single/multiple inputs, shared modules, repeated blocks, DAGs, and multiple outputs. User modules load only from explicitly installed, versioned plugins.

Architecture family details and all supplied architecture names live in [the architecture catalog](architectures/MASTER_ARCHITECTURE_CATALOG.md). Each catalog entry remains unsupported until its evidence tasks are complete.

## 6. Data, training, evaluation, and release flow

The canonical lifecycle and MLOps handoffs are defined in [ML_LIFECYCLE_AND_MLOPS.md](lifecycle/ML_LIFECYCLE_AND_MLOPS.md). Key invariants:

- Dataset splits are grouped/time-aware when the sampling process requires it; split manifests are immutable and leakage checks run before training.
- Preprocessing has one owner per transform and is versioned. Export/deployment bundles carry the required preprocessing graph or a verified host implementation.
- Evaluation metrics name the dataset split, metric implementation/version, aggregation method, and confidence/variance policy.
- Checkpoint selection is based on a declared validation criterion and never on test data.
- Calibration data is disjoint from final test data and is versioned like training data.
- Model transformations create child artifacts with parent hashes and measured accuracy/performance deltas.

## 7. Optional dependency and worker policy

Dependency groups are capability-scoped: `train-core`, `vision`, `audio`, `rfml`, `llm`, `graph`, `pointcloud`, `generative`, `medical`, `nas`, `onnx-export`, `litert-export`, `tensorrt-export`, `hailo`, and `sima`. Names are proposals until locked and build-verified. Native CUDA/C++ extensions run only in workers whose OS, Python, CUDA, and compiler tuple is declared. The main API schedules a worker by capability metadata and transfers content-addressed inputs/outputs.

Air-gapped deployment mirrors wheels, model weights, datasets, and source archives. Downloads require checksum/signature validation and license/provenance metadata. Secrets never enter resolved configs or MLflow parameters.

## 8. Error, cancellation, and recovery

Public failures are structured by stage and stable code: `invalid_config`, `plugin_unavailable`, `dependency_mismatch`, `dataset_integrity`, `training_failed`, `checkpoint_corrupt`, `export_unsupported`, `target_incompatible`, `compiler_failed`, `numerical_mismatch`, `device_unavailable`, `timeout`, `cancelled`, and `provenance_incomplete`. Errors include safe user detail, retryability, and diagnostic reference; secrets and sample payloads are excluded.

Cancellation is cooperative at batch, epoch, or compiler-job boundaries. The worker atomically checkpoints metadata and reports whether resumable state is valid. Retry policies apply only to transient failures and reuse immutable inputs. Partial artifacts are staged under temporary IDs and become visible only after hashes and metadata validate.

## 9. Verification and acceptance gates

The detailed test plan is in [MASTER_TEST_PLAN.md](MASTER_TEST_PLAN.md). Minimum merge and release gates are:

1. Schema and registry validation; unknown IDs and configs fail closed.
2. Unit, property, and gradient tests for native operations.
3. Deterministic tiny-data train/evaluate smoke test, including resume and cancellation.
4. Checkpoint round-trip and provenance verification.
5. Export structure validation plus independent runtime numerical comparison.
6. Target-specific compilation and runtime evidence, without inferring support across targets.
7. Physical Modalix execution for hardware-qualified rows, followed by sustained performance tests.
8. Security, dependency/license, and artifact-integrity checks for releases.

No acceptance criterion is marked passed without a recorded run, tool versions, and evidence location.

## 10. Decisions requiring evidence before implementation

- The exact service/API deployment topology and persistent database are not represented by tracked code.
- The available SiMa SDK, compiler, Modalix device, firmware, and test access are unknown in this checkout.
- MLflow and DVC server/remote topology, authentication, and retention are unspecified.
- Data sensitivity, multi-user tenancy, and authorization policy need product-level requirements.
- Per-target operator coverage, dynamic-shape rules, quantization methods, and calibration requirements must be discovered from each licensed SDK/toolchain.

These are blockers to production architecture decisions, not reasons to fabricate capabilities.
