<!-- GENERATED_ARCH_FAMILY_SPEC -->
# Object detection

Family ID: `ms.arch.family.04`. This document defines the specification gate for 38 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.04.yolov1` | YOLOv1 | MMYOLO as a framework for native implementation | P2 | not-reviewed |
| `ms.arch.04.yolov2` | YOLOv2 | PyTorch-YOLOv2 | P2 | not-reviewed |
| `ms.arch.04.yolov3` | YOLOv3 | PyTorch-YOLOv3 | P1 | not-reviewed |
| `ms.arch.04.yolov4` | YOLOv4 | PyTorch-YOLOv4 | P1 | not-reviewed |
| `ms.arch.04.yolov5` | YOLOv5 | Ultralytics YOLOv5 | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.04.yolov6` | YOLOv6 | Meituan YOLOv6 | P1 | not-reviewed |
| `ms.arch.04.yolov7` | YOLOv7 | Official YOLOv7 | P1 | not-reviewed |
| `ms.arch.04.yolov8` | YOLOv8 | Ultralytics | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.04.yolov9` | YOLOv9 | Official YOLOv9 | P1 | not-reviewed |
| `ms.arch.04.yolov10` | YOLOv10 | Official YOLOv10 | P0 | not-reviewed |
| `ms.arch.04.yolo11` | YOLO11 | Ultralytics | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.04.yolov12` | YOLOv12 | Official YOLOv12 | P1 | not-reviewed |
| `ms.arch.04.yolox` | YOLOX | Megvii YOLOX | P0 | not-reviewed |
| `ms.arch.04.yolo-nas` | YOLO-NAS | SuperGradients | P1 | not-reviewed |
| `ms.arch.04.yolo-world` | YOLO-World | Official YOLO-World | P1 | not-reviewed |
| `ms.arch.04.custom-1d-yolo` | Custom 1D YOLO | Native implementation using PyTorch and YOLO head references | P0 | not-reviewed |
| `ms.arch.04.spectrogram-yolo` | Spectrogram YOLO | TorchSig with detection backends | P0 | not-reviewed |
| `ms.arch.04.ssd` | SSD | TorchVision | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.04.ssdlite` | SSDLite | TorchVision | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.04.faster-r-cnn` | Faster R-CNN | MMDetection | P1 | not-reviewed |
| `ms.arch.04.mask-r-cnn` | Mask R-CNN | Detectron2 | P1 | not-reviewed |
| `ms.arch.04.cascade-r-cnn` | Cascade R-CNN | MMDetection | P1 | not-reviewed |
| `ms.arch.04.retinanet` | RetinaNet | TorchVision | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.04.fcos` | FCOS | MMDetection | P0 | not-reviewed |
| `ms.arch.04.centernet` | CenterNet | Official CenterNet | P1 | not-reviewed |
| `ms.arch.04.cornernet` | CornerNet | Official CornerNet | P2 | not-reviewed |
| `ms.arch.04.efficientdet` | EfficientDet | EfficientDet PyTorch | P0 | not-reviewed |
| `ms.arch.04.nanodet` | NanoDet | Official NanoDet | P0 | not-reviewed |
| `ms.arch.04.rtmdet` | RTMDet | MMDetection | P0 | not-reviewed |
| `ms.arch.04.detr` | DETR | Official DETR | P1 | not-reviewed |
| `ms.arch.04.deformable-detr` | Deformable DETR | Official Deformable DETR | P1 | not-reviewed |
| `ms.arch.04.dab-detr` | DAB-DETR | Official DAB-DETR | P2 | not-reviewed |
| `ms.arch.04.dino-detector` | DINO Detector | Official DINO | P1 | not-reviewed |
| `ms.arch.04.rt-detr` | RT-DETR | Official RT-DETR | P0 | not-reviewed |
| `ms.arch.04.rt-detrv2` | RT-DETRv2 | Official RT-DETR | P1 | not-reviewed |
| `ms.arch.04.grounding-dino` | Grounding DINO | Official Grounding DINO | P1 | not-reviewed |
| `ms.arch.04.owl-vit` | OWL-ViT | Transformers | P2 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.04.rotated-object-detectors` | Rotated object detectors | MMRotate | P1 | not-reviewed |

## Task queue

See [architecture-04-object-detection.md](../../../tasks/generated/architecture-04-object-detection.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
