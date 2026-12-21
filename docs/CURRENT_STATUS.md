# Current status

Inspection baseline: Model Studio branch `main`, commit `73a3a2ee45f18f73f8e23832464985d82e30b94b`; SiMa Runtime documentation branch `main`, commit `8771dfc554c758c99f4b819dd660ee61deb91068`.

## Evidence observed

- The native training package, Hydra configs, MLOps scripts, test suite, and
  training/deployment guide are now present. See the implementation guide for
  exact entry points and verification status.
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
| Training implementation | Implemented and verified for eight starter architectures | `src/model_studio/`, `configs/`, `tests/`; 38 tests pass, including loss reduction, fine-tuning, distillation, and compiler input/output contracts |
| DVC/Hydra/MLflow integration | Implemented; DVC repro and PostgreSQL-backed MLflow training run verified | `dvc.yaml`, `configs/`, `scripts/`, `src/model_studio/`; user service at `http://127.0.0.1:5000` |
| ONNX export | Implemented; all eight registered starters pass ONNX Runtime parity tests | `src/model_studio/export.py`, `tests/test_export.py` |
| Modalix compilation/device run | SDK/compiler installed; six image starter graphs passed software execution and MPK compilation; physical-device validation pending | `src/model_studio/sima_compile.py`, `scripts/sima-compiler-smoke.sh`; artifacts and manifests under `~/Mlflow/sima-model-compiler/extensions/model-studio-validation` |
| Papers | Partial | `references/papers/manifest.json` |
| Reference code | 11 curated snapshots; per-architecture source paths remain pending | `external/` is untracked and preserved; see `references/code/README.md` |

The local MLflow/PostgreSQL service is running at `http://127.0.0.1:5000` and
the 38-test CPU suite, DVC smoke stage, package build, and Ray Tune trial have
passed. The standalone compiler installer extracted the licensed 3.0.0.1 bundle
but could not satisfy its host `apt` package checks without system administrator
access. The matching Palette SDK 3.0.0.1 image is installed in Docker, and the
Model Compiler 3.0.0.1 bundle/extension is under `~/Mlflow`. All six supported
rank-four starter exports completed quantization, Model SDK software execution,
and MPK compilation. Their manifests
and MPK digests are in the external validation directory. Device discovery found
no Modalix hardware, so physical execution remains unverified. The smoke run used
untrained starter weights and synthetic calibration data; it is compiler/runtime
plumbing evidence, not production accuracy or hardware qualification. The LLM
still requires its separate LLiMa path, and SigMF's 1D network needs a distinct
compiler contract. Update this status when trained checkpoints, representative
calibration data, C++ runtime integration, and device evidence are validated.
# Implemented training foundation (2026-12-19)

Model Studio now has a Python package with PyTorch/Lightning model and data
components, Hydra configuration groups, MLflow logging and diagnostic artifacts,
Ray Tune integration, DVC starter pipeline, ONNX export/parity checks, and a
SiMa Model Compiler adapter. See
[MODEL_STUDIO_TRAINING_AND_DEPLOYMENT.md](implementation/MODEL_STUDIO_TRAINING_AND_DEPLOYMENT.md)
for exact contracts and runnable commands.

This is a training foundation, not evidence that every family in the architecture
catalog is production-ready. Synthetic training checks establish optimizer
behavior only. The local PostgreSQL-backed MLflow service and DVC/Ray flows have
been exercised. SiMa compilation and software execution remain pending the
licensed compiler install; simulation and hardware profiling need the matching
SDK and a physical board.
