<!-- GENERATED_ARCH_FAMILY_SPEC -->
# Tabular neural network architectures

Family ID: `ms.arch.family.24`. This document defines the specification gate for 12 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.24.tabular-mlp` | Tabular MLP | PyTorch Tabular | P0 | not-reviewed |
| `ms.arch.24.tabnet` | TabNet | PyTorch TabNet | P0 | not-reviewed |
| `ms.arch.24.tabtransformer` | TabTransformer | PyTorch Tabular | P1 | not-reviewed |
| `ms.arch.24.ft-transformer` | FT-Transformer | RTDL | P1 | not-reviewed |
| `ms.arch.24.tabular-resnet` | Tabular ResNet | RTDL | P0 | not-reviewed |
| `ms.arch.24.node` | NODE | PyTorch Tabular | P1 | not-reviewed |
| `ms.arch.24.saint` | SAINT | Official SAINT | P1 | not-reviewed |
| `ms.arch.24.tabpfn` | TabPFN | Prior Labs TabPFN | P1 | not-reviewed |
| `ms.arch.24.deepfm` | DeepFM | DeepCTR-Torch | P2 | not-reviewed |
| `ms.arch.24.wide-and-deep` | Wide & Deep | DeepCTR-Torch | P1 | not-reviewed |
| `ms.arch.24.deep-and-cross-network` | Deep & Cross Network | DeepCTR-Torch | P1 | not-reviewed |
| `ms.arch.24.dlrm` | DLRM | Official DLRM | P2 | not-reviewed |

## Task queue

See [architecture-24-tabular-neural-network-architectures.md](../../../tasks/generated/architecture-24-tabular-neural-network-architectures.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
