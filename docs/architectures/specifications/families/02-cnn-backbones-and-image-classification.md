<!-- GENERATED_ARCH_FAMILY_SPEC -->
# CNN backbones and image classification

Family ID: `ms.arch.family.02`. This document defines the specification gate for 40 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.02.lenet-5` | LeNet-5 | PyTorch Examples | P0 | not-reviewed |
| `ms.arch.02.alexnet` | AlexNet | TorchVision | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.vgg-11-13-16-19` | VGG 11/13/16/19 | TorchVision | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.resnet-18-34-50-101-152` | ResNet 18/34/50/101/152 | TorchVision | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.wide-resnet` | Wide ResNet | timm | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.resnext` | ResNeXt | timm | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.res2net` | Res2Net | timm | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.resnest` | ResNeSt | timm | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.se-resnet` | SE-ResNet | timm | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.densenet` | DenseNet | TorchVision | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.googlenet` | GoogLeNet | TorchVision | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.inception-v3-v4` | Inception V3/V4 | timm | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.inception-resnet` | Inception-ResNet | timm | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.xception` | Xception | timm | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.squeezenet` | SqueezeNet | TorchVision | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.shufflenet-v1-v2` | ShuffleNet V1/V2 | TorchVision (V2) | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.mobilenet-v1-v2-v3-v4` | MobileNet V1/V2/V3/V4 | timm | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.efficientnet-b0-b7` | EfficientNet B0–B7 | timm | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.efficientnet-v2` | EfficientNet V2 | timm | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.efficientnet-lite` | EfficientNet-Lite | timm | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.efficientnet-edgetpu` | EfficientNet-EdgeTPU | timm | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.mixnet` | MixNet | timm | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.mnasnet` | MnasNet | TorchVision | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.regnetx-regnety` | RegNetX/RegNetY | timm | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.convnext-v1-v2` | ConvNeXt V1/V2 | timm | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.cspnet` | CSPNet | timm | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.darknet-19-53` | Darknet-19/53 | timm | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.hrnet` | HRNet | timm | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.dpn` | DPN | timm | P2 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.nfnet` | NFNet | timm | P2 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.repvgg` | RepVGG | Official RepVGG | P0 | not-reviewed |
| `ms.arch.02.repvit` | RepViT | Official RepViT | P0 | not-reviewed |
| `ms.arch.02.mobileone` | MobileOne | Apple MobileOne | P0 | not-reviewed |
| `ms.arch.02.fastvit` | FastViT | Apple FastViT | P0 | not-reviewed |
| `ms.arch.02.ghostnet` | GhostNet | Huawei Efficient AI | P0 | not-reviewed |
| `ms.arch.02.ghostnet-v2` | GhostNet V2 | Huawei Efficient AI | P0 | not-reviewed |
| `ms.arch.02.pp-lcnet` | PP-LCNet | timm | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.efficientformer` | EfficientFormer | Official EfficientFormer | P1 | not-reviewed |
| `ms.arch.02.edgenext` | EdgeNeXt | Official EdgeNeXt | P1 | not-reviewed |
| `ms.arch.02.starnet` | StarNet | Rewrite the Stars | P1 | not-reviewed |

## Task queue

See [architecture-02-cnn-backbones-and-image-classification.md](../../../tasks/generated/architecture-02-cnn-backbones-and-image-classification.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
