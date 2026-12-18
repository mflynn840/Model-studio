# Model Studio and SiMa Runtime responsibility boundaries

## Ownership

| Concern | Model Studio | SiMa Runtime |
|---|---|---|
| Dataset registration, DVC identity, splits, and leakage control | Owns | Consumes a deployment test dataset reference where applicable |
| Architecture definition, training, tuning, evaluation, checkpoint lineage | Owns | Does not implement or own |
| Portable export and model input/output manifest | Owns and versions | Validates against the installed runtime/compiler contract |
| Quantization policy and calibration set lineage | Owns policy, calibration data lineage, and portable evidence | Executes only SDK-supported target quantization/compilation steps and returns evidence |
| Target compatibility and compiler invocation | Supplies target requirements and a versioned request | Owns SDK/compiler discovery, compatibility checks, and the target compile adapter |
| Device discovery and physical model execution | Requests a run | Owns device lifecycle, inference, telemetry, and raw execution evidence |
| End-to-end release qualification | Owns final decision and promotion | Supplies target execution evidence; never self-promotes a Model Studio artifact |

## Cross-repository contract

Exchange immutable bundles, not source-tree imports. A request contains artifact URI and digest, model/architecture IDs, graph/export format and version, tensor contracts, preprocessing/postprocessing contract, quantization and calibration references, target identity constraints, acceptance tolerances, and provenance/license metadata. A result contains request digest, toolchain/runtime/device/firmware versions, compiler output hashes, operator support report, test input hashes, output comparisons, failures, performance traces, and evidence status.

See the SiMa Runtime [model-deployment contract](https://github.com/mflynn840/Sima-runtime/blob/main/docs/model-deployment/model-studio-contract.md) and [Neat C++ runtime guide](https://github.com/mflynn840/Sima-runtime/blob/main/docs/model-deployment/NEAT_CPP_RUNTIME.md). The runtime repository contains an SDK-independent route contract and optional SDK-linked app targets; SDK compilation and target facts still require the compatible toolchain and device evidence.

## Promotion invariant

The Model Studio registry is authoritative for artifact lineage and release state. Runtime evidence is append-only and references the exact bundle digest. A changed model, preprocessing contract, compiler, firmware, or runtime version invalidates only the qualification dimensions declared by the compatibility policy; it never silently inherits a previous production-qualified label.
