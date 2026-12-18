# Master release plan

## Promotion stages

`development -> reproducible -> validated -> target-qualified -> production -> deprecated`.

Promotion references immutable model, dataset, config, code, environment, portable export, target-compiled artifact, and evidence digests. Labels are scoped to a task, target, toolchain, runtime, and firmware profile.

## Release checklist

- [ ] Requirements and task IDs have evidence-backed status.
- [ ] Source revision, lockfiles, environment fingerprint, config and dataset hashes are captured.
- [ ] Model weights, source, data, tokenizer, and generated artifacts have separate license/provenance review.
- [ ] Train/validation/test split discipline and calibration separation are recorded.
- [ ] Model quality and regression budget passed on the declared evaluation sets.
- [ ] Portable export was executed by an independent runtime within declared tolerance.
- [ ] Named target compilation, host runtime and physical device functional evidence passed.
- [ ] Performance evidence includes preprocessing, inference, postprocessing, percentiles, throughput and resource context.
- [ ] Long-running stability, recovery, thermal/power constraints and concurrency were evaluated where product requirements demand them.
- [ ] Package integrity, SBOM/dependency/license report, model card, target matrix, release notes and rollback steps exist.
- [ ] Deployment owner, monitoring signals, alert thresholds, update cadence and retirement plan are named.

## Rollback and retirement

Keep the prior qualified artifact and deployment bundle immutable. Rollback is a pointer/promotion change to a previously qualified digest, never a rebuild from a mutable tag. Retire artifacts only after retention and audit requirements permit it; DVC references and evidence must remain resolvable for the required support period.
