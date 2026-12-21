# Model Studio verification plan

This plan defines the wider platform test strategy. Implemented model, dataset,
training, metric, and artifact checks are in tests/; runnable commands and
capability limits are recorded in
[the training and deployment guide](implementation/MODEL_STUDIO_TRAINING_AND_DEPLOYMENT.md).
Compiler, simulator, hardware, security, and release gates remain separate
evidence obligations and do not pass by inference from synthetic training.

## Test layers

1. **Schema/unit:** strict config parsing, registry identity, manifests, tensor validation, hashing, state machines, and error translation.
2. **Property/shape:** generated legal and illegal dimensions, dtype/layout combinations, round-trip config serialization, deterministic hashes, and parameter-count/shape formulas.
3. **Numerical/gradient:** compare native and pinned reference outputs; check gradients, finite values, edge shapes, masks, and mixed precision. Use architecture-appropriate tolerances; store the tolerance in each evidence record.
4. **Training integration:** tiny deterministic fixtures, loss decrease where meaningful, checkpoint save/resume, cancellation, seed behavior, validation/test isolation, and distributed failure reporting.
5. **Artifact/export:** checkpoint key mapping, export graph validity, input/output contract preservation, independent runtime comparison, dynamic/static shape boundaries, and model metadata integrity.
6. **Target integration:** compiler capability discovery, compile success, host-functional tests, device smoke tests, quantization accuracy, and runtime recovery. A missing licensed SDK or device creates `blocked` evidence, not a pass.
7. **System/release:** end-to-end dataset-to-qualified-artifact flow, access control, offline mode, dependency/license reports, crash recovery, upgrade/migration, and reproducible release manifests.

## Required fixture classes

- Tiny synthetic fixtures generated deterministically for each modality.
- Frozen reference tensors and labels with checksums.
- Boundary shapes (minimum valid, odd spatial dimensions, dynamic axes, empty batch where supported, maximum declared size).
- Malformed metadata, NaN/Inf values, corrupted checkpoints, missing optional dependencies, and unsupported operators.
- Calibration data disjoint from the final evaluation split.

## Numerical comparison policy

Every comparison records framework/provider, hardware, precision, deterministic flags, absolute and relative tolerance, maximum and percentile error, exact input digest, and output digest. Classification uses both tensor-level comparisons and task metrics; detection/segmentation use decoded task outputs with stable matching and declared metric implementation. Quantized candidates must satisfy a task-specific accuracy budget and target performance/memory objective.

## Release gates

- All required unit and integration jobs pass on pinned environments.
- No untriaged numerical regression or provenance gap.
- Export and target rows report verified/unverified independently.
- Any production target has physical-device functional tests and performance evidence from the declared firmware/runtime/toolchain.
- Required docs, licenses, SBOM, hashes, rollback instructions, and compatibility notes are attached to the release.
