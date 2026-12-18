# Model Studio lifecycle and MLOps specification

## 1. Purpose and scope

This document specifies one traceable lifecycle for datasets, model definitions, training runs, evaluations, exported graphs, compiled artifacts, and deployment qualification. It assigns clear ownership to DVC, Hydra, MLflow, PyTorch Lightning, Model Studio services, and the SiMa Runtime repository.

The lifecycle covers dataset intake through target-specific qualification and promotion. It does not define the internals of individual neural architectures, the SiMa compiler SDK, or production application behavior on Modalix. Architecture details belong in `docs/architectures/`; hardware execution belongs to the runtime integration contract in the SiMa Runtime documentation.

The product is expected to work locally and in air-gapped environments. Every external service therefore needs a local deployment option, an explicit offline mode, and a stable artifact contract that does not require the UI or a remote control plane to recover a run.

## 2. Repository evidence and status

The checkout contains a Model Studio master plan and checklist. At inspection time, `src/`, `configs/`, and `tests/` contain no files. There is no verified implementation of a dataset service, DVC pipeline, Hydra schema, MLflow adapter, Lightning training backend, model registry, export service, or deployment qualification workflow.

Status terms in this document:

| Status | Meaning |
|---|---|
| Planned | Specified here; implementation not evidenced. |
| Implemented | Source exists and has been inspected. |
| Verified | Acceptance evidence exists for the stated environment and target. |
| Blocked | A required SDK, device, credential, data right, or external capability is unavailable. |

No capability should be upgraded to Implemented or Verified from a design document, model card, successful training run, or successful ONNX export alone.

## 3. Architectural decisions

### ADR-LIFE-001: Model Studio owns the end-to-end model record

Model Studio is authoritative for model identity, dataset lineage, training and evaluation provenance, transformation history, deployment package identity, and promotion state. It requests execution from the SiMa Runtime system and consumes signed or otherwise integrity-protected evidence returned by it. Runtime owns device discovery, physical model loading, inference, device telemetry, and device-side profiling. Runtime does not own training, dataset semantics, or model promotion policy.

### ADR-LIFE-002: DVC tracks data and promoted model artifacts; MLflow tracks runs

DVC is the versioning and reproducibility mechanism for datasets, calibration sets, golden validation inputs, and release-grade model bundles. DVC pointer files and manifests live in Git; large object contents live in a configured DVC remote. Ordinary per-step checkpoints and transient training outputs live in the MLflow artifact store, not as a new DVC version on every checkpoint. When a candidate is selected for promotion, the exact checkpoint and associated export/compile outputs are staged as an immutable DVC artifact set, hashed, and linked back to the originating MLflow run.

MLflow is the experiment metadata and run index: parameters, metrics, tags, status, environment fingerprint, artifact references, and lineage IDs. Model Studio must not create a second source of truth for metrics or run states in a custom database. A future application database may cache views and job orchestration state, but MLflow and DVC identifiers remain the durable provenance references.

This separation avoids putting high-frequency training artifacts in Git while retaining durable, reviewable release inputs. It also permits offline use with local DVC and MLflow backends.

### ADR-LIFE-003: Hydra composes human-authored configuration; a strict schema validates it

Hydra is the configuration composition and override layer. Each run stores the fully resolved, redacted configuration as an immutable artifact and logs its SHA-256 digest to MLflow. The resolved config is validated before resource allocation and before any dataset mutation. Unknown keys fail closed. Defaults are versioned in the repository; environment-specific values and credentials are injected from environment or secret providers and are never copied into resolved config artifacts.

The Hydra config is not a substitute for a typed public API. A schema boundary validates field types, ranges, cross-field constraints, and schema version before the config reaches training, export, or deployment adapters. Config migrations must be explicit and produce a migrated config hash; they must never silently reinterpret an old run.

### ADR-LIFE-004: PyTorch Lightning is the default training orchestration backend

The default PyTorch backend uses LightningModule/LightningDataModule-compatible boundaries for optimizer configuration, train/validation/test steps, checkpoint callbacks, precision, distributed strategy, and resume. Model Studio owns the stable run contract and translates it to Lightning. Architecture packages do not own global experiment tracking, dataset versioning, or deployment qualification.

Specialized backends (for example, speech, LLM, or RL frameworks) may be isolated optional worker environments. They must implement the same run-input, event, checkpoint, metric, and provenance contract. They must not be imported by the base Model Studio environment merely because one architecture family needs them.

### ADR-LIFE-005: Every transition is evidence-gated and append-only

Lifecycle records are append-only events. A transition records actor, timestamp, prior state, next state, reason, and evidence references. Repeating an idempotent request returns the existing transition result; it does not create an unlinked artifact or duplicate promotion. Corrections create a superseding event with an explanation instead of editing historical evidence in place.

## 4. Ownership and system boundaries

| Concern | Owner | Durable reference |
|---|---|---|
| Dataset files, split definitions, calibration inputs, golden inputs | Dataset Studio + DVC | DVC revision, manifest hash |
| Experiment intent and composed configuration | Hydra + Model Studio config service | Resolved config artifact and hash |
| Training lifecycle, checkpoint selection, metrics | Model Studio training service using Lightning by default | MLflow experiment/run IDs |
| Candidate identity and release bundle | Model Studio registry + DVC | Candidate ID, DVC revision, bundle manifest |
| Portable graph export, input/output manifest, and portable numerical comparison | Model Studio export/validation workers | Export record and report hashes |
| Target compatibility discovery, target-specific quantization/compilation, and compiler metadata | SiMa Runtime C++/SDK adapter invoked by a versioned Model Studio request | Compile record, toolchain fingerprint, compiled artifact digest |
| Physical inference, device telemetry and target benchmark | SiMa Runtime | Runtime job ID and evidence report |
| Qualification and promotion decision | Model Studio release service | Qualification record and policy version |

The runtime adapter boundary must be versioned. Model Studio sends an immutable candidate and a target request containing the portable export, model I/O contract, preprocessing/postprocessing versions, calibration and golden-data references, target identity constraints, acceptance tolerances, and requested measurements. SiMa Runtime owns target SDK/compiler discovery, target-specific compatibility, supported quantization/compilation, C++ execution, and device profiling. It returns compiled artifact hashes, raw output or task-level results, per-sample status, timing/telemetry where available, runtime/firmware/device fingerprints, and errors. Model Studio consumes that evidence and alone decides qualification and promotion.

## 5. Lifecycle state machine

```text
Draft
  -> DataValidated
  -> ConfigValidated
  -> TrainingQueued
  -> TrainingRunning
  -> TrainingCompleted | TrainingFailed | TrainingCancelled
  -> EvaluationPassed | EvaluationFailed
  -> CandidateRegistered
  -> PortableExportPassed | PortableExportFailed
  -> TargetAnalysisPassed | TargetAnalysisBlocked
  -> QuantizationValidated | QuantizationRejected | QuantizationNotApplicable
  -> CompilationPassed | CompilationFailed | CompilationBlocked
  -> HostValidationPassed | HostValidationFailed
  -> DeviceValidationPassed | DeviceValidationFailed | DeviceValidationPending
  -> Qualified | Rejected
  -> Promoted
```

`NotApplicable` is allowed only when a versioned policy explains why a stage does not apply. `Blocked` means the stage could not be evaluated because a required capability or resource was unavailable; it is not a pass. A new dataset, config, checkpoint, surgery operation, preprocessing implementation, quantization calibration set, compiler, compiler option, runtime, or target firmware creates a new lineage node and invalidates downstream evidence that depends on it.

State updates use compare-and-swap on the expected prior state and a stable idempotency key. A worker crash leaves a run resumable or explicitly failed; it must not leave a candidate marked complete without a terminal result and manifest.

## 6. Data and artifact contracts

### 6.1 Dataset manifest

Every registered dataset version has a manifest with at least:

- `dataset_id`, semantic version, and immutable DVC revision.
- Source URI or acquisition record, acquisition time, and provenance.
- Dataset and annotation license identifiers, attribution, permitted uses, and redistribution status.
- Per-file or shard checksums, byte counts, and media types.
- Modality, task, label schema version, units, sampling metadata, and tensor conventions.
- Train/validation/test/calibration/golden split membership or reproducible split recipe and seed.
- Group/time/entity constraints used to prevent leakage.
- Schema and quality report hashes, counts, class distributions, missing/corrupt sample counts.
- Preprocessing/augmentation code version references; training augmentation is distinct from deterministic evaluation preprocessing.
- Privacy, retention, consent, and export restrictions where applicable.

Dataset validation is read-only. Normalization, filtering, deduplication, relabeling, splitting, and derived feature creation produce a new dataset version and lineage edge. The system records rejected and skipped samples with reason codes; silent drops are forbidden.

### 6.2 Run manifest

Each run manifest binds:

- `run_id`, MLflow experiment/run IDs, parent run IDs, and run type (train, fine-tune, distill, NAS trial, evaluation, export, compile, benchmark).
- Dataset IDs and exact DVC revisions for every consumed split.
- Architecture stable ID, implementation package/revision, model config, initialization source, and pretrained-weight license/provenance.
- Resolved Hydra config hash and redacted config artifact reference.
- Git commit and dirty-tree status; container/worker image digest; Python, PyTorch, Lightning, CUDA/ROCm/CPU library, and optional backend versions.
- Random seeds and determinism settings; distributed world size and strategy; hardware resource fingerprint.
- Start/end times, state transitions, cancellation/failure reason, and retry lineage.
- Checkpoint selection rule, chosen checkpoint checksum, metrics and metric definitions.

If code is dirty, the run can execute for exploration but cannot qualify for release unless the exact source diff is captured and an explicit policy permits it. No run may claim full reproducibility without immutable data, config, code, dependency, and environment references.

### 6.3 Candidate and release bundle

A candidate is immutable and contains or references:

- Selected training checkpoint and checkpoint metadata.
- Architecture/config snapshot and input/output tensor contracts.
- Model signature, label/token mapping, normalization constants, and preprocessing/postprocessing package versions.
- Evaluation metrics, slice/fairness results where applicable, and evaluation dataset revisions.
- Exported portable model, export settings, opset/runtime version, graph hash, and conversion report.
- Quantization specification, calibration dataset revision, calibration report, and quantized graph hash if applicable.
- Native compiler output, compile logs/reports, compiler/SDK/toolchain fingerprint, and target identity constraints.
- Host and physical-device validation reports, raw evidence references, tolerances, and hardware/firmware/runtime fingerprints.
- Software bill of materials, third-party notices, code and weight licenses, usage restrictions, and release notes.

The bundle manifest is canonical JSON with sorted keys and normalized numeric representations before hashing. Files are content-addressed; a manifest must not embed transient absolute paths, secrets, or user-specific home directories. A candidate ID is derived from immutable lineage and bundle digest, not from a mutable display name.

## 7. Workflow contracts

### 7.1 Dataset registration and preparation

1. Import or register a source without mutating it.
2. Record provenance, licenses, permissions, and original checksums.
3. Validate modality metadata, file readability, labels, ranges, dimensions, timestamps, and sample rates as relevant.
4. Detect duplicates and possible leakage across entities, sessions, video sequences, emitters, subjects, or time windows.
5. Create explicit splits and calibration/golden subsets; record group keys and deterministic seeds.
6. Run statistics and task-specific quality checks; store report and manifest hashes.
7. DVC-track the dataset version and verify remote availability before scheduling an offline/distributed job.

No training begins if required license, schema, split, or integrity fields are absent. Dataset licensing concerns trigger `blocked`, never an inferred grant.

### 7.2 Configuration resolution and preflight

Hydra resolves composition and command-line overrides into one effective config. The preflight validator then checks:

- Every referenced architecture, data adapter, loss, metric, optimizer, scheduler, callback, and optional backend exists in the selected worker environment.
- Tensor and label contracts agree with the task and architecture.
- Dataset revisions exist locally or in a reachable permitted DVC remote.
- Batch size, accumulation, precision, workers, and distributed strategy are mutually valid for the requested devices.
- Checkpoint resume, pretrained initialization, and fine-tuning transformations are compatible and report missing/unexpected keys.
- Target constraints do not leak into training semantics; target-aware NAS parameters are separately declared.
- Resource budgets, output paths, retention, and artifact store capacity are acceptable.

Preflight failure returns structured field-level errors and starts no training process. Resolved configuration and preflight report are stored before queueing.

### 7.3 Training execution

The orchestration service creates an MLflow run and emits a `RunStarted` event only after preflight passes. A Lightning adapter owns the model/optimizer/loop integration. A DataModule or equivalent adapter owns deterministic data loading and worker seeding. Training progress events are structured and carry epoch/step, data and model throughput, losses, learning rates, resource use, and checkpoint references.

The trainer must support graceful cancellation at safe step boundaries, checkpoint resume, fault-aware cleanup, explicit precision mode, gradient accumulation, clipping, distributed strategy, and deterministic configuration. Failure records include exception category, sanitized message, retryability, last completed step, and checkpoint hash. Secrets, dataset contents, and raw user paths are not emitted to metrics/logs.

Checkpoint policy is explicit in config: save cadence, monitored metric, min/max mode, top-k retention, last checkpoint behavior, and resume behavior. The selected checkpoint is chosen by a deterministic rule and its checksum is verified after upload.

### 7.4 Evaluation and candidate selection

Evaluation uses the registered, immutable evaluation split with deterministic preprocessing and `eval()` semantics. Metrics declare name, version, task, aggregation, threshold policy, direction, confidence interval method where applicable, and handling of empty/undefined classes. Aggregate scores are accompanied by per-class/slice metrics and sample counts; unsupported slices are reported as unavailable rather than zero.

Candidate selection checks configured minimum performance, regression budget against a named baseline, calibration quality when relevant, robustness slices, and task-specific constraints. Thresholds belong to a versioned qualification policy, not hard-coded architecture code. Evaluation failure leaves the checkpoint available for research but does not create a promotable candidate.

### 7.5 Surgery, optimization, and distillation

Every transformation is a new graph node with parent artifact hash, operator list, tool/version, resolved config, before/after signatures, and validation report. Graph surgery, pruning, quantization-aware training, post-training quantization, and distillation never overwrite the source checkpoint. The transformed model must rerun numerical and task evaluation; inherited metrics are not evidence for the child artifact.

### 7.6 Export, compilation, and target qualification

The model is exported from an immutable checkpoint using a recorded input signature, dynamic/static shape policy, opset, exporter version, and decomposition configuration. Export validation checks graph loadability, supported operators, input/output names/shapes/dtypes/layouts, and a numerical comparison against the PyTorch reference on a versioned golden input set.

Target compatibility is a separate SiMa Runtime analysis step. It consumes capabilities discovered from the installed SDK, compiler, device and firmware versions; it produces per-operator support, shape/dtype constraints, estimated resource use where available, and explicit unsupported/unknown findings. Model Studio supplies the target requirements and consumes the report. Unknown capability is not treated as supported.

Quantization requires Model Studio to supply an immutable calibration-set reference and documented calibration preprocessing. SiMa Runtime performs only target/compiler-supported quantization and returns saturation/range reports and compiled artifact hashes. Compilation uses the exact discovered toolchain and is owned by the SiMa Runtime adapter. Successful compilation is not numerical validation. Host execution and physical device execution are separate evidence gates. Physical execution evidence includes device identity/firmware, runtime version, package hash, test-vector hashes, output comparison policy, errors, and measured timing conditions.

Only Model Studio's qualification policy can promote a candidate. The target qualification record names a target class and exact device/software fingerprints; results must not be generalized to all devices in a product family without evidence.

## 8. Numerical and task-level acceptance

Each architecture/task contract defines the comparison method. For raw tensors, reports include max absolute error, max relative error with an epsilon rule, mean absolute error, cosine similarity where meaningful, NaN/Inf count, and shape/dtype equality. Task-level reports include named metrics and the exact postprocessing version. Tolerances are declared per model, output, precision, and target; there is no universal tolerance.

The qualification policy must require:

- Reference-vs-export comparison on fixed, hashed golden samples.
- Reference-vs-quantized and reference-vs-compiled comparison when those artifacts exist.
- Task metric comparison on a held-out versioned evaluation set.
- Defined pass/fail behavior for outputs with thresholding, top-k, NMS, variable detections, sequence decoding, or stochastic sampling.
- Repeated-run stability checks for nondeterministic operations, with an explicit statistical bound where exact equality is not expected.
- A report of unsupported checks and reasons; missing reports block qualification.

## 9. Security, privacy, and supply chain

- Secrets are resolved at job execution and never persisted in Hydra outputs, MLflow params, model manifests, or logs.
- Dataset permission and model/weight license metadata are separate records. Code license does not grant weight, dataset, or output rights.
- Workers run with least-privilege read/write access and isolated optional dependency environments. Untrusted architecture plugins and model files are treated as executable inputs and run in constrained workers.
- Validate archive paths, symlinks, file size, tensor deserialization, ONNX external data paths, and package contents before opening artifacts.
- Preserve upstream notices and source revisions for adapters and vendored snippets. Generate an SBOM and vulnerability/license scan for release bundles.
- Retention and deletion policies cover MLflow artifacts, DVC objects, temporary data, logs, and exports; deletion records must not erase legal holds or immutable release evidence.
- In air-gapped mode, all needed model weights, datasets, wheels, compiler inputs, and notices must be available from approved local stores; missing assets fail preflight with actionable errors.

## 10. Observability and operations

Use structured logs with `run_id`, `job_id`, `candidate_id`, `dataset_revision`, `architecture_id`, and `stage` where available. Metrics include queue delay, stage duration, samples/sec, steps/sec, accelerator utilization when available, memory peaks, data wait time, artifact upload/download time, and failure codes. Trace IDs connect UI/API requests, worker execution, MLflow runs, DVC artifacts, compile jobs, and runtime jobs.

Operational dashboards distinguish service health from model quality. Alerts cover stuck jobs, lost workers, artifact upload failure, MLflow/DVC unavailability, disk pressure, repeated retries, and qualification evidence expiration. Device performance alerts are owned by the runtime integration and must include device and firmware context.

## 11. Failure semantics and recovery

| Failure | Required behavior |
|---|---|
| Dataset checksum or split mismatch | Fail preflight; do not start training; report expected and actual revision/hash. |
| Unknown config key or incompatible config version | Reject config; provide path and migration guidance. |
| Missing optional dependency | Mark selected backend unavailable; do not import-fail the core environment. |
| Worker termination | Mark interrupted; preserve last verified checkpoint and step; resume only from an integrity-checked checkpoint. |
| MLflow outage | Do not start an untracked production run. Optional local spool mode must persist an event journal and reconcile by idempotency key. |
| DVC remote unavailable | Permit only explicitly local exploratory work if all required immutable inputs are present; block release-grade candidate creation. |
| Export succeeds but parity fails | Mark export failed validation; retain artifacts for diagnosis but prevent compilation/promotion. |
| Compiler/SDK unknown or unsupported op | Mark target compatibility blocked or compile failed with operator/shape details; never infer device support. |
| Runtime/device timeout or mismatch | Capture runtime evidence and device state; stop the affected qualification attempt; do not promote. |
| Policy threshold or license check fails | Reject candidate with policy/version and reason; do not let a manual UI status override the gate. |
| Retry of a completed stage | Return existing result when inputs and tool fingerprints match; create a new child attempt if any input differs. |

All errors exposed to users have stable error codes, stage, retryability, sanitized message, and references to diagnostic artifacts. Worker logs preserve stack traces only in access-controlled diagnostic storage.

## 12. Configuration contract

The root experiment configuration is composed from versioned groups: `task`, `architecture`, `dataset`, `preprocessing`, `training`, `optimizer`, `scheduler`, `evaluation`, `logging`, `resources`, `export`, and optional `deployment`. The final resolved object has `schema_version`, `experiment_name`, `seed`, and immutable references to architecture/dataset/config artifacts.

Every field specification must state type, default, allowed values/range, unit, whether nullable, secret status, and cross-field constraints. A config migration declares source and destination schema versions and has fixture-based compatibility evidence. No config may hide model topology or preprocessing in arbitrary Python expressions; registered, versioned components are referenced by stable IDs and parameters.

## 13. Test and release gates

### Gate A: dataset and config

- Manifest schema and hashes validate; split constraints and leakage checks pass.
- Dataset license/permission status is recorded.
- Hydra composition is reproducible; resolved config hashes match for identical inputs.
- Invalid and unknown fields fail before side effects.

### Gate B: training and evaluation

- Tiny deterministic smoke training completes with finite loss and gradients.
- Checkpoint save, restore, resume, and selected-checkpoint identity are verified.
- Run metadata captures required lineage fields and redacts secrets.
- Evaluation consumes the intended split and produces versioned metrics.
- Cancellation and worker failure preserve a recoverable terminal state.

### Gate C: candidate and export

- Candidate manifest is complete, immutable, and content-addressed.
- Export graph reloads in the named portable runtime and matches tensor contract.
- Numerical and task-level comparisons pass declared, versioned thresholds.
- Third-party code, pretrained weight, dataset, and output license checks are separate and recorded.

### Gate D: target qualification

- Target capabilities and compiler/runtime fingerprints are discovered rather than guessed.
- Calibration, quantization, compilation, host validation, and physical execution each have separate results.
- Device report binds exact artifact hashes and device/firmware/runtime identity.
- Performance measurement records warmup, repetitions, batch/stream settings, clock/power conditions when observable, and latency/throughput distributions.
- All required evidence is present, policy passes, and release bundle integrity verifies before promotion.

### Release acceptance

A release is accepted only when all required gates pass for its declared target profile, the release manifest and SBOM verify, restore instructions work from immutable stores, and a reviewer can reproduce the qualification decision from linked evidence. `Not tested`, `unknown`, `blocked`, and `not applicable` are distinct states and cannot be rendered as a green pass.

## 14. Proposed implementation decomposition

These are planning items to materialize in the canonical task system; they are not implementation claims.

1. Define versioned DatasetManifest and DatasetRevision contracts with checksum and license fields.
2. Implement DVC adapter for add, pull, status, revision lookup, and remote reachability with structured errors.
3. Define Hydra root config groups and strict typed validation, unknown-key rejection, and migration behavior.
4. Implement resolved config redaction, deterministic canonicalization, and hashing.
5. Define MLflow run adapter and required tags/params/metrics contract; verify local offline server/store behavior.
6. Implement Lightning worker adapter with deterministic seeding, event emission, cancellation, checkpoint save/restore, and cleanup.
7. Implement immutable run manifest serialization and lineage validation.
8. Define metric registry and versioned evaluation report contract with undefined metric behavior.
9. Implement candidate selection policy and append-only state transition log.
10. Define transformation lineage records for surgery, pruning, quantization, and distillation.
11. Implement export input/output signature and portable numerical comparison report.
12. Implement target capability discovery contract and compatibility report without guessed capabilities.
13. Implement separate compile, host validation, runtime execution, and qualification result contracts.
14. Implement content-addressed release bundle, SBOM/notice collection, DVC promotion, and restore procedure.
15. Implement integration/failure-injection coverage for every boundary and idempotent retry path.

Each task must be split into small units with explicit dependencies, files, structured failures, hardware/SDK requirements, and acceptance evidence in the canonical task schema. Do not mark a task verified based only on docs or mocked device results.

## 15. Definition of done for this specification

- Each lifecycle stage has an owner, immutable inputs, explicit outputs, and a terminal status.
- DVC, Hydra, MLflow, and Lightning have non-overlapping responsibilities and interoperable IDs.
- Candidate/release lineage binds source, data, config, weights, software, and target evidence.
- Target compilation and device execution cannot be inferred from training or ONNX export success.
- Failure, retry, cancellation, air-gap, license, privacy, and recovery behavior are specified.
- Implementation status remains visibly unverified until source and stage-appropriate evidence exists.
