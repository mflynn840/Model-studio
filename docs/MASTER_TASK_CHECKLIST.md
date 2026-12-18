# Master task checklist index

This file is a navigation page. Do not paste the generated task shards into one Markdown file; use the canonical task records and family checklists linked below.

## Model Studio task sources

- [Inherited Model Studio plan checklist](plan/MASTER_TASK_CHECKLIST.md): 1,645 uniquely ID'd checkbox items and 22 additional unnumbered checkbox items. This file is preserved as the existing plan and has not been normalized into the canonical schema.
- [Architecture registry tasks](tasks/domains/architecture_registry.jsonl): 30,104 planned records covering 568 architecture entries.
- [Reusable block tasks](tasks/domains/reusable_blocks.jsonl): 216 planned records covering 36 components.
- [Task index and shard metadata](tasks/index.json): canonical counts, domains, and generated checklist paths.
- [Dependency graph](tasks/dependency_graph.json): task prerequisite edges.
- [Generated checklist index](tasks/generated/README.md): family-level checklists that mirror canonical JSONL records.

The current visible Model Studio checklists contain 31,987 checkboxes: 1,667 in the inherited checklist and 30,320 generated architecture/reusable-block tasks. Of those, 31,965 have stable task IDs; the 22 inherited unnumbered items still need reconciliation. This is 13 below the campaign's approximate 32,000 Model Studio planning target. No count-only tasks have been added to close the gap.

## SiMa Runtime task source

- [SiMa Runtime task checklist](https://github.com/mflynn840/Sima-runtime/blob/main/docs/plan/MASTER_TASK_CHECKLIST.md): 681 individually identified tasks across 23 phases. The separate 10,000-item runtime ledger is maintained in SiMa Runtime; hardware, SDK, compiler, and model-zoo qualification remain runtime-owned.
- [Runtime task index](https://github.com/mflynn840/Sima-runtime/blob/main/docs/plan/TASK_INDEX.md): phase counts and orchestration guidance.

Across both repositories there are 32,668 visible checklist items, 17,332 below the 50,000 planning target in the supplied campaign. The target is approximate and explicitly forbids filler. Continue decomposition from concrete requirements and verified SDK/model evidence.

SiMa Runtime has 681 of the requested approximate 18,000 runtime tasks. Its remaining task decomposition is not complete; expand it from discovered SDK behavior, actual model-zoo artifacts, device measurements, and independently reviewable requirements.

## Status rules

Generated architecture tasks start as `planned`. Change status only when the acceptance evidence required by that exact task is attached. `verified` means all applicable criteria passed for the named model, target, toolchain, and scope; it does not imply support for related variants or devices. See [task schema](tasks/task_schema.json), [task conventions](tasks/README.md), and the [agent guide](AGENT_GUIDE.md).
