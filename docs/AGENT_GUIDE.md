# Agent implementation guide

## Before taking a task

1. Read this file, [current status](CURRENT_STATUS.md), [blockers](BLOCKERS.md), the referenced specification, and only the task shard you are assigned.
2. Verify the repository and worktree state. Do not reset, move, stage, or overwrite unrelated edits. `external/` is user-owned untracked material.
3. Inspect actual code/config/tests before naming modules or marking a feature implemented. The current source/config/test trees are empty.
4. Check dependencies and task prerequisites. Do not implement a blocked architecture claim by assuming an upstream API or Modalix SDK symbol.

## While implementing

- Keep one primary objective per task and normally limit product tasks to 1–4 related files.
- Use stable public contracts and strict config validation. Keep optional frameworks in isolated extras/workers.
- Capture the upstream URL, revision, source file, code license, and weight license independently.
- Attach meaningful tests and update provenance/status records with their actual outputs.
- Do not change generated catalog/checklist files directly. Update the seed or generator, then regenerate.
- Do not vendor a full upstream repository. Curate needed files with full notices and provenance or use a reviewed adapter.

## Before reporting complete

Record changed files, objective, verification command/results, limitations, evidence paths, and any follow-up task IDs. Do not claim a target is verified when only export or compilation succeeded. Do not update `verified` status without attached evidence for the stated gate.

## Context loading

The architecture plan has 30,104 per-model tasks plus 216 reusable-block tasks. Checklists are sharded in `docs/tasks/generated/`; per-model work includes independent LiteRT, TensorRT, Hailo, and Modalix stages. Open only the relevant family checklist and canonical JSONL record(s). Task identity and dependency state are in `docs/tasks/index.json` and `dependency_graph.json`.
