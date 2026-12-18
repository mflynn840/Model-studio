# Quality gates

| Gate | Minimum evidence | Failure disposition |
|---|---|---|
| Requirements and source | Stable task/architecture ID, pinned source path/revision, separate source and weight rights, accepted input contract | Block implementation claims when the canonical source or rights are unknown |
| Core implementation | Strict config validation, deterministic behavior where required, typed errors, documented API | Return to implementation with a bounded issue |
| Model correctness | Shape/property tests, reference output comparison, gradient checks where applicable, checkpoint round-trip | Preserve failed artifacts; do not proceed to export |
| Training and evaluation | Dataset/split hashes, resolved config, reproducible run, validation-only selection, test isolation | Mark blocked/failed with run and data digests |
| Portable export | Graph/schema validation and independent-runtime numerical/task comparison | Keep export state separate from target support |
| Target preparation | Versioned capability evidence, operator analysis, quantization/calibration report, compiler output hashes | `blocked` when SDK facts or prerequisites are unknown |
| Physical qualification | Named board/firmware/runtime, exact bundle digest, functional result, raw benchmark samples and tolerances | Do not infer physical support from simulation or host execution |
| Release | License/SBOM/provenance, target scope, accepted accuracy/performance budgets, rollback and owner | Do not promote incomplete evidence |

Every result names software versions, inputs, data/model digests, command, date, and artifact location. Retries append new attempt evidence; they do not overwrite failures.
