# Model Studio engineering documentation

This documentation records implemented foundations and planned platform scope.
Read the training and deployment guide for runnable source contracts and
verification status. The broader catalogs and plans remain proposals unless
connected to code and evidence.

## Start here

- [Architecture and engineering decisions](MASTER_ARCHITECTURE.md)
- [Decision record index](decisions/README.md)
- [Lifecycle and MLOps contract](lifecycle/ML_LIFECYCLE_AND_MLOPS.md)
- [Architecture registry](architectures/README.md)
- [Implementation and verification checklist](MASTER_TASK_CHECKLIST.md)
- [Current status and blockers](CURRENT_STATUS.md)
- [SiMa runtime handoff](RESPONSIBILITY_BOUNDARIES.md)
- [Training and deployment guide](implementation/MODEL_STUDIO_TRAINING_AND_DEPLOYMENT.md)

## Documentation rules

1. Keep one canonical specification per interface or capability and link to it from summaries.
2. Mark each assertion `implemented`, `planned`, `unverified`, or `blocked`; “planned” is not evidence.
3. Pin upstream source revisions and record source-code and weight licenses independently.
4. Treat architecture support, training, portable export, accelerator compatibility, compilation, host validation, physical execution, performance, and production qualification as separate gates.
5. Keep framework-specific requirements in optional workers. Importing an architecture adapter must not install every framework listed in the catalog.
6. Add task records with objective, dependencies, expected files, failure behavior, verification, and acceptance criteria. Do not manufacture checkboxes to hit a target count.

The 568-entry supplied inventory and its generated work records are in
[architectures/](architectures/README.md). It is a seed scope, not a verified
support catalog.
# Model Studio documentation

Start with [the training and deployment guide](implementation/MODEL_STUDIO_TRAINING_AND_DEPLOYMENT.md)
for implemented package entry points, dataset formats, local MLOps services,
evaluation, DVC, tuning, ONNX export, and the SiMa compiler handoff. This
repository owns training and export preparation; Sima-runtime owns model zoo
retrieval, runtime packaging, and device execution evidence. The architecture
catalog and master plans describe broader planned platform scope and should not
be read as completed capabilities unless this guide and executable checks say
so.
