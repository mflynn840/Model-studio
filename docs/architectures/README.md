# Architecture registry

The catalog starts from 568 inventory entries supplied for this workspace. The registry is intentionally evidence-first: a suggested library name does not prove that a repository exists, that a named model is implemented there, that the license is compatible, or that it runs on any edge target.

## Files

- [Master catalog](MASTER_ARCHITECTURE_CATALOG.md): all names, stable IDs, priorities, family, and status.
- [Registry JSON](registry/architectures.json): canonical machine-readable architecture records.
- [Registry schema](registry/architecture.schema.json): field and status contract for the generated registry.
- [Supplied inventory snapshot](registry/SUPPLIED_ARCHITECTURE_INVENTORY.txt): preserved source inventory.
- [Upstream repository registry](UPSTREAM_REPOSITORY_REGISTRY.md): current reference audit and pinning rules.
- [Support matrix](ARCHITECTURE_SUPPORT_MATRIX.md): independent training/export/target/qualification states.
- [Modality matrix](MODALITY_SUPPORT_MATRIX.md), [target matrix](TARGET_COMPATIBILITY_MATRIX.md), and [license matrix](LICENSE_COMPATIBILITY_MATRIX.md).
- [Reusable block catalog](REUSABLE_BLOCK_CATALOG.md) and [implementation priority](IMPLEMENTATION_PRIORITY.md).
- [Family specifications](specifications/README.md), [configuration contracts](configurations/README.md), and [test gates](tests/README.md).
- [Local reference code](../../references/code/README.md) and [paper manifest](../../references/papers/README.md).
- [Atomic architecture evidence tasks](../tasks/domains/architecture_registry.jsonl): 30,104 planned records, 53 per inventory entry; target-specific gates remain independent for LiteRT, TensorRT, Hailo, and Modalix.
- [Reusable block tasks](../tasks/domains/reusable_blocks.jsonl): 216 planned records for 36 components.

## Status model

Each architecture and target is tracked independently through these states:

`not-implemented -> implemented -> training-verified -> portable-export-verified -> target-analyzed -> quantization-verified -> native-compilation-verified -> host-functional-validated -> physical-hardware-executed -> hardware-performance-verified -> production-qualified`.

The record values are not a single ordered boolean. A model may have training verified while export is blocked, or compile successfully while numerical validation fails. Each state must link to a dated evidence record containing input/model digests, versions, test data digest, result, and logs. A change to weights, graph, preprocessing, toolchain, runtime, firmware, or hardware invalidates only the qualification dimensions allowed by a written compatibility policy.

## Entry requirements

Before an architecture is called supported, its specification must state: stable ID and family; canonical source URL and immutable revision; software license and per-file exceptions; pretrained weight provenance/terms separately; dependency group and supported versions; exact operations; tensor contracts; variants and parameters; tasks/modalities; data and training recipe; losses/metrics; checkpoint conversion; surgery/pruning/quantization/distillation/NAS boundaries; export constraints; every target's compatibility status; numerical/gradient/performance tests; failures; and acceptance criteria.

Unknown fields remain `unverified`. Do not fill gaps with inferred facts from a model name or library name.
