<!-- GENERATED_ARCH_FAMILY_SPEC -->
# Sensor fusion and autonomous vehicle architectures

Family ID: `ms.arch.family.16`. This document defines the specification gate for 21 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.16.early-fusion-network` | Early fusion network | Native PyTorch | P0 | not-reviewed |
| `ms.arch.16.late-fusion-network` | Late fusion network | Native PyTorch | P0 | not-reviewed |
| `ms.arch.16.intermediate-feature-fusion` | Intermediate feature fusion | Native PyTorch | P0 | not-reviewed |
| `ms.arch.16.gated-multimodal-fusion` | Gated multimodal fusion | Native PyTorch | P0 | not-reviewed |
| `ms.arch.16.cross-attention-fusion` | Cross-attention fusion | Native PyTorch | P0 | not-reviewed |
| `ms.arch.16.temporal-sensor-fusion` | Temporal sensor fusion | Native PyTorch | P0 | not-reviewed |
| `ms.arch.16.learned-kalman-filter` | Learned Kalman filter | KalmanNet | P1 | not-reviewed |
| `ms.arch.16.bevfusion` | BEVFusion | MIT BEVFusion | P1 | not-reviewed |
| `ms.arch.16.bevformer` | BEVFormer | Official BEVFormer | P1 | not-reviewed |
| `ms.arch.16.lift-splat-shoot` | Lift-Splat-Shoot | Official LSS | P1 | not-reviewed |
| `ms.arch.16.bevdet` | BEVDet | Official BEVDet | P1 | not-reviewed |
| `ms.arch.16.bevdepth` | BEVDepth | Official BEVDepth | P1 | not-reviewed |
| `ms.arch.16.petr` | PETR | Official PETR | P2 | not-reviewed |
| `ms.arch.16.detr3d` | DETR3D | Official DETR3D | P2 | not-reviewed |
| `ms.arch.16.surroundocc` | SurroundOcc | Official SurroundOcc | P2 | not-reviewed |
| `ms.arch.16.tpvformer` | TPVFormer | Official TPVFormer | P2 | not-reviewed |
| `ms.arch.16.uniad` | UniAD | Official UniAD | P2 | not-reviewed |
| `ms.arch.16.vad` | VAD | Official VAD | P2 | not-reviewed |
| `ms.arch.16.transfuser` | TransFuser | Official TransFuser | P1 | not-reviewed |
| `ms.arch.16.motion-forecasting` | Motion forecasting | MTR | P1 | not-reviewed |
| `ms.arch.16.vectorized-trajectory-forecasting` | Vectorized trajectory forecasting | LaneGCN | P2 | not-reviewed |

## Task queue

See [architecture-16-sensor-fusion-and-autonomous-vehicle-architectures.md](../../../tasks/generated/architecture-16-sensor-fusion-and-autonomous-vehicle-architectures.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
