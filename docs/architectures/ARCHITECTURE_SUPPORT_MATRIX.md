# Architecture support matrix

The canonical rows are in [architectures.json](registry/architectures.json). The supplied inventory currently contributes 568 rows. Every row remains `not-implemented`, `not-reviewed`, or `not-verified` until each claim has evidence. The generated [task queue](../tasks/domains/architecture_registry.jsonl) includes separate work for source pinning, code/weight licensing, implementation inspection, contracts, training, export, target analysis, numerical/gradient behavior, and qualification.

## Evidence dimensions

| Dimension | Required evidence | Does not imply |
|---|---|---|
| Architecture implemented | Model Studio code revision, config schema, forward/shape tests | Training quality or export |
| Training verified | Dataset/config/run digest, losses/metrics, checkpoint and resume evidence | Portable export |
| Portable export verified | Exporter/version/opset, graph check, independent runtime comparison | Any accelerator support |
| Target compatibility analyzed | Operator/shape/dtype/precision review against named target/toolchain | Compilation success |
| Quantization verified | Calibration/QAT method, metric delta, tensor error and target precision evidence | Native compilation |
| Native compilation verified | Compiler, SDK, flags, target, artifact hashes and compiler report | Numerical correctness or device run |
| Host functional validation | Runtime version, fixtures, numerical result and failures | Physical hardware execution |
| Physical hardware execution | Device/firmware identity, raw run evidence, I/O contract, output comparison | Performance or production readiness |
| Hardware performance verified | Warmup, repeated trials, latency percentiles, throughput, memory, power/thermal where available | Production qualification |
| Production qualified | Approved release criteria, deployment bundle, rollback, monitoring and owner | Other targets or model versions |

## Family-level initial order

P0/P1/P2 labels are requested priority seeds only; the executable order in [implementation priority](IMPLEMENTATION_PRIORITY.md) also considers reusable dependencies, target value, license risk, and verification cost. No family is currently supported by tracked code in this checkout.
