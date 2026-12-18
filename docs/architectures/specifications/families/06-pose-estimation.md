<!-- GENERATED_ARCH_FAMILY_SPEC -->
# Pose estimation

Family ID: `ms.arch.family.06`. This document defines the specification gate for 17 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.06.simplebaseline` | SimpleBaseline | MMPose | P0 | not-reviewed |
| `ms.arch.06.hrnet-pose` | HRNet Pose | MMPose | P0 | not-reviewed |
| `ms.arch.06.higherhrnet` | HigherHRNet | MMPose | P1 | not-reviewed |
| `ms.arch.06.openpose` | OpenPose | PyTorch OpenPose | P1 | not-reviewed |
| `ms.arch.06.lightweight-openpose` | Lightweight OpenPose | Lightweight Human Pose | P0 | not-reviewed |
| `ms.arch.06.rtmpose` | RTMPose | MMPose | P0 | not-reviewed |
| `ms.arch.06.rtmo` | RTMO | MMPose | P0 | not-reviewed |
| `ms.arch.06.vitpose` | ViTPose | Official ViTPose | P1 | not-reviewed |
| `ms.arch.06.yolo-pose` | YOLO Pose | Ultralytics | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.06.associative-embedding` | Associative Embedding | MMPose | P1 | not-reviewed |
| `ms.arch.06.integral-pose-regression` | Integral Pose Regression | MMPose | P1 | not-reviewed |
| `ms.arch.06.poseformer` | PoseFormer | Official PoseFormer | P2 | not-reviewed |
| `ms.arch.06.motionbert` | MotionBERT | Official MotionBERT | P2 | not-reviewed |
| `ms.arch.06.videopose3d` | VideoPose3D | Official VideoPose3D | P1 | not-reviewed |
| `ms.arch.06.foundationpose` | FoundationPose | NVIDIA FoundationPose | P1 | not-reviewed |
| `ms.arch.06.densefusion` | DenseFusion | Official DenseFusion | P1 | not-reviewed |
| `ms.arch.06.megapose` | MegaPose | Official MegaPose | P2 | not-reviewed |

## Task queue

See [architecture-06-pose-estimation.md](../../../tasks/generated/architecture-06-pose-estimation.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
