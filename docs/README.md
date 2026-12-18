# Model Studio engineering documentation

This documentation describes the intended platform and records its current evidence state. In this checkout, the tracked Model Studio repository contains planning and documentation files; the `src/`, `configs/`, `tests/`, and `studio/` trees have no tracked implementation files. Requirements below are therefore plans unless linked to concrete source and verification evidence.

## Start here

- [Architecture and engineering decisions](MASTER_ARCHITECTURE.md)
- [Decision record index](decisions/README.md)
- [Lifecycle and MLOps contract](lifecycle/ML_LIFECYCLE_AND_MLOPS.md)
- [Architecture registry](architectures/README.md)
- [Implementation and verification checklist](MASTER_TASK_CHECKLIST.md)
- [Current status and blockers](CURRENT_STATUS.md)
- [SiMa runtime handoff](RESPONSIBILITY_BOUNDARIES.md)

## Documentation rules

1. Keep one canonical specification per interface or capability and link to it from summaries.
2. Mark each assertion `implemented`, `planned`, `unverified`, or `blocked`; “planned” is not evidence.
3. Pin upstream source revisions and record source-code and weight licenses independently.
4. Treat architecture support, training, portable export, accelerator compatibility, compilation, host validation, physical execution, performance, and production qualification as separate gates.
5. Keep framework-specific requirements in optional workers. Importing an architecture adapter must not install every framework listed in the catalog.
6. Add task records with objective, dependencies, expected files, failure behavior, verification, and acceptance criteria. Do not manufacture checkboxes to hit a target count.

The 568-entry supplied inventory and its generated work records are in [`architectures/`](architectures/README.md). It is a seed scope, not a verified support catalog.
