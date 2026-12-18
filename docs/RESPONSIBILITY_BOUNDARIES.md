# Model Studio and SiMa Runtime responsibility boundaries

## Ownership

| Concern | Model Studio | SiMa Runtime |
|---|---|---|
| Dataset registration, DVC identity, splits, and leakage control | Owns | Consumes a deployment test dataset reference where applicable |
| Architecture definition, training, tuning, evaluation, checkpoint lineage | Owns | Does not implement or own |
| Portable export and model input/output manifest | Owns and versions | Validates against the installed runtime/compiler contract |
| Quantization policy and calibration set lineage | Owns orchestration and evidence | Executes only SDK-supported compilation/runtime steps and returns evidence |
| Compiler invocation | Sends a versioned request to a declared toolchain adapter | Owns runtime-side adapter only where SDK integration lives |
| Device discovery and physical model execution | Requests a run | Owns device lifecycle, inference, telemetry, and raw execution evidence |
| End-to-end release qualification | Owns final decision and promotion | Supplies target execution evidence; never self-promotes a Model Studio artifact |

## Cross-repository contract

Exchange immutable bundles, not source-tree imports. A request contains artifact URI and digest, model/architecture IDs, graph/export format and version, tensor contracts, preprocessing/postprocessing contract, quantization and calibration references, target identity constraints, acceptance tolerances, and provenance/license metadata. A result contains request digest, toolchain/runtime/device/firmware versions, compiler output hashes, operator support report, test input hashes, output comparisons, failures, performance traces, and evidence status.

See [SiMa Runtime model-deployment contract](../../Sima-runtime/docs/model-deployment/model-studio-contract.md). That documentation repository currently has no runtime source tree in this workspace; all SDK calls and target facts require toolchain/documentation evidence.

## Promotion invariant

The Model Studio registry is authoritative for artifact lineage and release state. Runtime evidence is append-only and references the exact bundle digest. A changed model, preprocessing contract, compiler, firmware, or runtime version invalidates only the qualification dimensions declared by the compatibility policy; it never silently inherits a previous production-qualified label.
