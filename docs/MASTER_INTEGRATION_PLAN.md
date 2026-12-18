# Master integration plan

## Interfaces between subsystems

1. **Dataset -> training:** immutable dataset manifest, split identifiers, transform graph and version, modality tensor contract, licenses, hashes, calibration/test separation.
2. **Architecture -> training:** stable architecture ID/API version, closed config schema, input/output contract, optional dependency group and checkpoint provenance.
3. **Training -> evaluation:** checkpoint hash, resolved config, dataset/split hashes, preprocessing identity, metric definitions and prediction artifacts.
4. **Optimization -> export:** parent artifact digest, transformation record, quantization/calibration lineage, accuracy and size deltas, output graph contract.
5. **Export -> runtime:** portable artifact digest, format/opset, normalized input/output metadata, preprocessing/postprocessing ownership, accepted tolerances, target constraints, provenance/license manifest.
6. **Runtime -> qualification:** compiler/runtime/firmware/device identities, compile artifacts and log hashes, operator/capability report, host and physical functional results, benchmark records, blockers.
7. **Qualification -> registry/release:** evidence links and scope, release decision, approved target/model version, rollback package, monitoring plan and signoff.

## Bundle invariants

- Every payload is content-addressed and verified before use.
- Every manifest is schema-versioned and rejects unknown mandatory fields.
- The request is immutable after submission; retries use request ID plus idempotency key.
- Runtime evidence references the exact request/bundle digest.
- Human readable model name is never used as artifact identity.
- Secrets and data payloads are not embedded in manifests.

The target-specific fields and result states are defined in the [SiMa Runtime contract](https://github.com/mflynn840/Sima-runtime/blob/main/docs/model-deployment/model-studio-contract.md). SDK symbols, compiler flags, and device capabilities must be discovered in the licensed toolchain.
