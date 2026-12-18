<!-- GENERATED_ARCH_FAMILY_SPEC -->
# Image segmentation

Family ID: `ms.arch.family.05`. This document defines the specification gate for 24 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.05.fcn` | FCN | TorchVision | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.05.u-net` | U-Net | Segmentation Models PyTorch | P0 | not-reviewed |
| `ms.arch.05.u-net-plus-plus` | U-Net++ | Segmentation Models PyTorch | P0 | not-reviewed |
| `ms.arch.05.attention-u-net` | Attention U-Net | MONAI | P1 | not-reviewed |
| `ms.arch.05.3d-u-net` | 3D U-Net | MONAI | P1 | not-reviewed |
| `ms.arch.05.nnu-net` | nnU-Net | Official nnU-Net | P1 | not-reviewed |
| `ms.arch.05.deeplabv3` | DeepLabV3 | TorchVision | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.05.deeplabv3-plus` | DeepLabV3+ | MMSegmentation | P0 | not-reviewed |
| `ms.arch.05.pspnet` | PSPNet | MMSegmentation | P1 | not-reviewed |
| `ms.arch.05.fpn-segmentation` | FPN segmentation | Segmentation Models PyTorch | P0 | not-reviewed |
| `ms.arch.05.segformer` | SegFormer | MMSegmentation | P0 | not-reviewed |
| `ms.arch.05.segnext` | SegNeXt | MMSegmentation | P1 | not-reviewed |
| `ms.arch.05.bisenet-v1-v2` | BiSeNet V1/V2 | MMSegmentation | P0 | not-reviewed |
| `ms.arch.05.fast-scnn` | Fast-SCNN | MMSegmentation | P0 | not-reviewed |
| `ms.arch.05.ddrnet` | DDRNet | MMSegmentation | P0 | not-reviewed |
| `ms.arch.05.pidnet` | PIDNet | Official PIDNet | P0 | not-reviewed |
| `ms.arch.05.maskformer` | MaskFormer | Official MaskFormer | P1 | not-reviewed |
| `ms.arch.05.mask2former` | Mask2Former | Official Mask2Former | P1 | not-reviewed |
| `ms.arch.05.mask-dino` | Mask DINO | Official Mask DINO | P1 | not-reviewed |
| `ms.arch.05.segment-anything` | Segment Anything | Official SAM | P1 | not-reviewed |
| `ms.arch.05.sam-2` | SAM 2 | Official SAM 2 | P1 | not-reviewed |
| `ms.arch.05.mobilesam` | MobileSAM | Official MobileSAM | P0 | not-reviewed |
| `ms.arch.05.efficientsam` | EfficientSAM | Official EfficientSAM | P1 | not-reviewed |
| `ms.arch.05.fastsam` | FastSAM | Official FastSAM | P1 | not-reviewed |

## Task queue

See [architecture-05-image-segmentation.md](../../../tasks/generated/architecture-05-image-segmentation.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
