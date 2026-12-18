<!-- GENERATED_ARCH_FAMILY_SPEC -->
# LiDAR, radar and point-cloud architectures

Family ID: `ms.arch.family.15`. This document defines the specification gate for 22 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.15.pointnet` | PointNet | PointNet PyTorch | P0 | not-reviewed |
| `ms.arch.15.pointnet-plus-plus` | PointNet++ | PointNet++ PyTorch | P0 | not-reviewed |
| `ms.arch.15.dgcnn` | DGCNN | PyTorch Geometric | P0 | not-reviewed |
| `ms.arch.15.point-transformer` | Point Transformer | Pointcept | P1 | not-reviewed |
| `ms.arch.15.point-transformer-v2-v3` | Point Transformer V2/V3 | Pointcept | P1 | not-reviewed |
| `ms.arch.15.pointnext` | PointNeXt | Official PointNeXt | P1 | not-reviewed |
| `ms.arch.15.kpconv` | KPConv | KPConv PyTorch | P1 | not-reviewed |
| `ms.arch.15.randla-net` | RandLA-Net | Open3D-ML | P1 | not-reviewed |
| `ms.arch.15.sparse-3d-cnn` | Sparse 3D CNN | MinkowskiEngine | P0 | not-reviewed |
| `ms.arch.15.voxelnet` | VoxelNet | MMDetection3D | P1 | not-reviewed |
| `ms.arch.15.second` | SECOND | OpenPCDet | P0 | not-reviewed |
| `ms.arch.15.pointpillars` | PointPillars | OpenPCDet | P0 | not-reviewed |
| `ms.arch.15.centerpoint` | CenterPoint | OpenPCDet | P0 | not-reviewed |
| `ms.arch.15.pv-rcnn` | PV-RCNN | OpenPCDet | P1 | not-reviewed |
| `ms.arch.15.pv-rcnn-plus-plus` | PV-RCNN++ | OpenPCDet | P1 | not-reviewed |
| `ms.arch.15.pointrcnn` | PointRCNN | OpenPCDet | P1 | not-reviewed |
| `ms.arch.15.voxel-r-cnn` | Voxel R-CNN | OpenPCDet | P1 | not-reviewed |
| `ms.arch.15.transfusion` | TransFusion | MMDetection3D | P1 | not-reviewed |
| `ms.arch.15.rangenet-plus-plus` | RangeNet++ | LiDAR-Bonnetal | P1 | not-reviewed |
| `ms.arch.15.salsanext` | SalsaNext | Official SalsaNext | P1 | not-reviewed |
| `ms.arch.15.radar-object-detection` | Radar object detection | RODNet | P1 | not-reviewed |
| `ms.arch.15.radar-camera-fusion` | Radar-camera fusion | CenterFusion | P1 | not-reviewed |

## Task queue

See [architecture-15-lidar-radar-and-point-cloud-architectures.md](../../../tasks/generated/architecture-15-lidar-radar-and-point-cloud-architectures.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
