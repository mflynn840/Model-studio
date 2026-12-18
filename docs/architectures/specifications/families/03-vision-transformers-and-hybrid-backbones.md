<!-- GENERATED_ARCH_FAMILY_SPEC -->
# Vision transformers and hybrid backbones

Family ID: `ms.arch.family.03`. This document defines the specification gate for 23 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.03.vision-transformer-vit` | Vision Transformer (ViT) | timm | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.03.deit` | DeiT | Official DeiT | P1 | not-reviewed |
| `ms.arch.03.swin-transformer-v1-v2` | Swin Transformer V1/V2 | Official Swin | P0 | not-reviewed |
| `ms.arch.03.pyramid-vision-transformer-v1-v2` | Pyramid Vision Transformer V1/V2 | Official PVT | P1 | not-reviewed |
| `ms.arch.03.mobilevit-v1-v2` | MobileViT V1/V2 | Apple CVNets | P0 | not-reviewed |
| `ms.arch.03.levit` | LeViT | Official LeViT | P1 | not-reviewed |
| `ms.arch.03.maxvit` | MaxViT | timm | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.03.coatnet` | CoAtNet | timm | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.03.crossvit` | CrossViT | timm | P2 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.03.twins-transformer` | Twins Transformer | timm | P2 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.03.cait` | CaiT | timm | P2 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.03.beit` | BEiT | Microsoft UniLM | P1 | not-reviewed |
| `ms.arch.03.masked-autoencoder-mae` | Masked Autoencoder (MAE) | Official MAE | P1 | not-reviewed |
| `ms.arch.03.dino` | DINO | Official DINO | P1 | not-reviewed |
| `ms.arch.03.dinov2` | DINOv2 | Official DINOv2 | P1 | not-reviewed |
| `ms.arch.03.dinov3` | DINOv3 | Official DINOv3 | P1 | not-reviewed |
| `ms.arch.03.poolformer` | PoolFormer | Official PoolFormer | P2 | not-reviewed |
| `ms.arch.03.metaformer` | MetaFormer | timm | P2 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.03.mlp-mixer` | MLP-Mixer | timm | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.03.gmlp` | gMLP | timm | P2 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.03.vision-mamba` | Vision Mamba | Official Vim | P2 | not-reviewed |
| `ms.arch.03.vmamba` | VMamba | Official VMamba | P2 | not-reviewed |
| `ms.arch.03.mambavision` | MambaVision | NVIDIA MambaVision | P2 | not-reviewed |

## Task queue

See [architecture-03-vision-transformers-and-hybrid-backbones.md](../../../tasks/generated/architecture-03-vision-transformers-and-hybrid-backbones.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
