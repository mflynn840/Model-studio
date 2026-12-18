# Master implementation plan

This plan delivers verified vertical slices and keeps the product architecture extensible without building all 568 catalog entries before the first user workflow works.

## Phase 0 — Repository and environment evidence

- Establish package boundaries and supported Python/platform matrix.
- Capture device/toolchain discovery; identify licensed SDK access and hardware availability.
- Lock core dependencies and define optional worker images/extras.
- Create task schema/index validation and status evidence conventions.

**Exit:** clean reproducible base environment; registry/task schemas validate; SDK facts are cited or remain `unverified`.

## Phase 1 — Core contracts and first native model

- Implement architecture/plugin descriptors, strict schema loading, tensor contracts, common errors, job lifecycle, artifact hashes, and deterministic seeds.
- Implement native linear/MLP and tiny tabular or image classifier with a versioned config.
- Add synthetic fixture, train/evaluate/checkpoint/resume workflow and model summary.

**Exit:** deterministic local run emits immutable manifest, metric report, checkpoint hash, config digest, environment lock digest, and passes unit/integration tests.

## Phase 2 — Dataset and MLOps foundation

- Add dataset manifest/catalog, licensing and provenance fields, integrity validation, grouped/time-aware split, leakage checks, DVC remote and local offline use.
- Compose Hydra configs and record resolved configs.
- Track MLflow runs while keeping durable local artifact/manifest authority.

**Exit:** dataset and model artifacts can be restored by hash and lineage is queryable without MLflow being the sole artifact store.

## Phase 3 — Native embedded vision and RF workflows

- Implement tested reusable convolution/residual/recurrent/attention blocks.
- Add small ResNet/MobileNet-style classifier and RF 1D/TCN/CLDNN reference workflows.
- Measure host baseline and record target analysis separately.

**Exit:** model-family-specific numerical/gradient/export tasks pass; model-size and cost estimates are compared with observed values.

## Phase 4 — Portable export and deployment manifests

- Export a small supported model to ONNX with explicit opset/shape policy.
- Run an independent ONNX runtime comparison; preserve preprocessing and postprocessing contract.
- Produce signed/hash-verified deployment bundle and send a versioned request to SiMa Runtime.

**Exit:** no inference claim passes on export alone; runtime returns compiler/host/device evidence or a structured blocked reason.

## Phase 5 — Target qualification and optimization

- Add SDK capability discovery, target compatibility analyzer, calibration, quantization, compilation, host functional check, physical board test, benchmark and release qualification.
- Add target-aware constraints to NAS only after benchmark evidence has defined valid cost features.

**Exit:** one named architecture/model/target combination completes end-to-end with accuracy budget, rollback package, performance evidence and production owner.

## Phase 6 — Catalog expansion by demand

Select architecture adapters in waves based on task priority, user need, license, dependency cost, data readiness, and edge feasibility. Complete architecture-specific evidence before calling a row supported. Keep research families isolated until justified.

## Work discipline

Tasks are canonical in `docs/tasks/domains/`; generated checklists are navigation only. Dependencies form a DAG. A `blocked` task must name its prerequisite and evidence owner. Keep task statuses separate from product implementation. Do not create tasks only to reach a numeric allocation.
