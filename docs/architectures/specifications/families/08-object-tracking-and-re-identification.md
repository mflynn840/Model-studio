<!-- GENERATED_ARCH_FAMILY_SPEC -->
# Object tracking and re-identification

Family ID: `ms.arch.family.08`. This document defines the specification gate for 14 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.08.sort` | SORT | Official SORT | P0 | not-reviewed |
| `ms.arch.08.deepsort` | DeepSORT | DeepSORT PyTorch | P0 | not-reviewed |
| `ms.arch.08.bytetrack` | ByteTrack | Official ByteTrack | P0 | not-reviewed |
| `ms.arch.08.bot-sort` | BoT-SORT | Official BoT-SORT | P0 | not-reviewed |
| `ms.arch.08.oc-sort` | OC-SORT | Official OC-SORT | P1 | not-reviewed |
| `ms.arch.08.strongsort` | StrongSORT | Official StrongSORT | P1 | not-reviewed |
| `ms.arch.08.fairmot` | FairMOT | Official FairMOT | P1 | not-reviewed |
| `ms.arch.08.siamrpn-plus-plus` | SiamRPN++ | PySOT | P1 | not-reviewed |
| `ms.arch.08.stark` | STARK | Official STARK | P2 | not-reviewed |
| `ms.arch.08.ostrack` | OSTrack | Official OSTrack | P1 | not-reviewed |
| `ms.arch.08.trackformer` | TrackFormer | Official TrackFormer | P2 | not-reviewed |
| `ms.arch.08.motr` | MOTR | Official MOTR | P2 | not-reviewed |
| `ms.arch.08.osnet` | OSNet | Torchreid | P1 | not-reviewed |
| `ms.arch.08.fastreid` | FastReID | Official FastReID | P1 | not-reviewed |

## Task queue

See [architecture-08-object-tracking-and-re-identification.md](../../../tasks/generated/architecture-08-object-tracking-and-re-identification.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
