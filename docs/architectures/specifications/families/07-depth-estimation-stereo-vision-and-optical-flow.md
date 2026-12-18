<!-- GENERATED_ARCH_FAMILY_SPEC -->
# Depth estimation, stereo vision and optical flow

Family ID: `ms.arch.family.07`. This document defines the specification gate for 18 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.07.monodepth2` | Monodepth2 | Official Monodepth2 | P1 | not-reviewed |
| `ms.arch.07.midas` | MiDaS | Official MiDaS | P1 | not-reviewed |
| `ms.arch.07.dense-prediction-transformer` | Dense Prediction Transformer | Official DPT | P1 | not-reviewed |
| `ms.arch.07.depth-anything` | Depth Anything | Official Depth Anything | P1 | not-reviewed |
| `ms.arch.07.depth-anything-v2` | Depth Anything V2 | Official V2 | P0 | not-reviewed |
| `ms.arch.07.metric3d` | Metric3D | Official Metric3D | P1 | not-reviewed |
| `ms.arch.07.zoedepth` | ZoeDepth | Official ZoeDepth | P1 | not-reviewed |
| `ms.arch.07.psmnet` | PSMNet | Official PSMNet | P1 | not-reviewed |
| `ms.arch.07.stereonet` | StereoNet | TorchVision stereo references for a native adapter | P2 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.07.raft-stereo` | RAFT-Stereo | Official RAFT-Stereo | P0 | not-reviewed |
| `ms.arch.07.igev-stereo` | IGEV-Stereo | Official IGEV | P1 | not-reviewed |
| `ms.arch.07.foundationstereo` | FoundationStereo | NVIDIA FoundationStereo | P1 | not-reviewed |
| `ms.arch.07.flownet2` | FlowNet2 | NVIDIA FlowNet2 | P2 | not-reviewed |
| `ms.arch.07.pwc-net` | PWC-Net | MMFlow | P1 | not-reviewed |
| `ms.arch.07.raft` | RAFT | Official RAFT | P0 | not-reviewed |
| `ms.arch.07.gmflow` | GMFlow | Official GMFlow | P1 | not-reviewed |
| `ms.arch.07.flowformer` | FlowFormer | Official FlowFormer | P2 | not-reviewed |
| `ms.arch.07.unimatch` | UniMatch | Official UniMatch | P1 | not-reviewed |

## Task queue

See [architecture-07-depth-estimation-stereo-vision-and-optical-flow.md](../../../tasks/generated/architecture-07-depth-estimation-stereo-vision-and-optical-flow.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
