# Current status

Inspection baseline: Model Studio branch `main`, commit `73a3a2ee45f18f73f8e23832464985d82e30b94b`; SiMa Runtime documentation branch `main`, commit `8771dfc554c758c99f4b819dd660ee61deb91068`.

## Evidence observed

- Model Studio tracked content consists of documentation and repository scaffolding. `src/`, `configs/`, `tests/`, and `studio/` have no tracked files in this checkout.
- Model Studio has six untracked local checkouts in `external/`; they are user-provided workspace state and were not modified by the initial inspection.
- SiMa Runtime in this workspace is a 154-file documentation site. It has system, board, and model compiler documentation, but no runtime SDK source or application tree.
- Existing planning documents describe desired platforms but do not demonstrate implemented behavior.
- The supplied architecture inventory produced 568 seed entries. The generated task queue contains 30,104 per-architecture tasks (53 per entry) plus 216 tasks for 36 reusable components. All tasks remain planned until supported by pinned source and execution evidence.
- Eleven curated, pinned code snapshots are under `references/code/`; these are shared reading references, not complete architecture-by-architecture source verification. Source path, dependency, weight, and rights review remains open for most entries.
- Seventeen arXiv PDFs have been downloaded to `references/papers/`; registry records link to only the subset whose paper has been mapped. This is a foundational subset, not a complete paper set for the 568-entry inventory.
- The inherited checklist has 1,645 stable-ID tasks and 22 unnumbered checkboxes. Together with 30,320 canonical registry tasks, Model Studio has 31,987 visible checkboxes, within 13 checkboxes of the approximate 32,000 planning target.

## State

| Area | State | Evidence |
|---|---|---|
| Architecture inventory | Seeded | `docs/architectures/registry/architectures.json` |
| Per-entry upstream source/license/weight license | Mostly unreviewed | Some upstream repositories and their repository-level licenses are pinned; architecture-specific source paths and checkpoint rights remain unverified |
| Training implementation | Not present in tracked source | No tracked files under `src/` or `tests/` |
| DVC/Hydra/MLflow integration | Planned | Lifecycle specification; no source/config evidence |
| Portable export | Not verified | No tracked implementation/tests |
| Modalix compilation/device run | Blocked/unverified | Runtime source/SDK/device evidence is absent here |
| Papers | Partial | `references/papers/manifest.json` |
| Reference code | 11 curated snapshots; per-architecture source paths remain pending | `external/` is untracked and preserved; see `references/code/README.md` |

This status is not a release claim. Update only when evidence changes and link to the exact verification record.
