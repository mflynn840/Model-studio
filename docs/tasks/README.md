# Task records and generated checklists

Canonical records are JSON Lines sharded by domain in `domains/`. Generated Markdown is for navigation and checkbox review; do not edit generated files directly.

## Current shard

- [`architecture_registry.jsonl`](domains/architecture_registry.jsonl): 30,104 planned source/specification/verification tasks across all 568 supplied architecture rows, including source pinning, code/weight licensing, source snapshots, paper mapping, model contracts, and distinct LiteRT, TensorRT, Hailo, and Modalix qualification gates.
- [`reusable_blocks.jsonl`](domains/reusable_blocks.jsonl): 216 planned contract, implementation, numerical, serialization, export, and target tasks across 36 reusable components.
- [`index.json`](index.json): task/family counts and shard paths.
- [`dependency_graph.json`](dependency_graph.json): canonical prerequisite edges.
- [`coverage_matrix.json`](coverage_matrix.json): inventory and family coverage counts.
- [`task_schema.json`](task_schema.json): required task record shape.
- [`generated/README.md`](generated/README.md): links to 24 family checklist shards.

The architecture and reusable-block shards contain 30,320 records. The inherited [`docs/plan/MASTER_TASK_CHECKLIST.md`](../plan/MASTER_TASK_CHECKLIST.md) has 1,645 stable-ID items and 22 unnumbered checkboxes. See the [master checklist index](../MASTER_TASK_CHECKLIST.md) for combined counts and campaign-target gaps.

## Status changes

Only change `planned` to `ready` when dependencies are satisfied. `implemented` requires code or specification output, `tests_passed` requires recorded automated evidence, `hardware_validation_pending` means all host gates passed but device evidence is absent, and `verified` requires all acceptance criteria for that task. `blocked` includes a named missing input or prerequisite. A task status never certifies a broader architecture or target than its acceptance criteria.

Across both repositories there are currently 32,668 visible checklist items against the approximate 50,000-task planning target. See the [master checklist index](../MASTER_TASK_CHECKLIST.md) for the gap by repository. Continue decomposition only into independently understandable and verifiable work; the count is not a correctness criterion.
