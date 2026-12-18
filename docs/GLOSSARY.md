# Glossary

| Term | Meaning |
|---|---|
| Architecture descriptor | Stable registry record describing implementation/config API, tensor contracts, capabilities, dependencies, and evidence refs |
| Portable export | Framework-neutral graph/artifact such as ONNX; not proof of accelerator compilation |
| Target analysis | Operator, shape, dtype, quantization and resource review for one named toolchain/device |
| Native compilation | Successful target compiler output with exact SDK and target versions |
| Host functional validation | Execution through the target runtime/API on host and comparison against reference outputs |
| Physical hardware execution | Inference actually executed on the identified device/firmware |
| Production qualification | Release gate including functional/performance evidence, operations, rollback, monitoring and approval |
| Calibration dataset | Versioned representative data used to determine quantization parameters; separate from final test data |
| DVC artifact identity | Content-addressed reference and metadata for a data/model object stored in a DVC remote/cache |
| Resolved config | Fully composed, validated configuration with overrides and schema version recorded |
| Adapter | Thin translation layer between a pinned upstream framework and Model Studio contracts |
| Isolated worker | Separately locked runtime environment for optional/native/license-constrained dependencies |
| Reference code snapshot | Selected upstream source files copied from a pinned revision with license and provenance; not a product dependency |
