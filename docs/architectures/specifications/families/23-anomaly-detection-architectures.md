<!-- GENERATED_ARCH_FAMILY_SPEC -->
# Anomaly detection architectures

Family ID: `ms.arch.family.23`. This document defines the specification gate for 16 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.23.autoencoder-anomaly-detection` | Autoencoder anomaly detection | Native PyTorch | P0 | not-reviewed |
| `ms.arch.23.variational-autoencoder-anomaly-detection` | Variational autoencoder anomaly detection | Native PyTorch | P0 | not-reviewed |
| `ms.arch.23.deep-svdd` | Deep SVDD | Deep SVDD PyTorch | P1 | not-reviewed |
| `ms.arch.23.padim` | PaDiM | Anomalib | P0 | not-reviewed |
| `ms.arch.23.patchcore` | PatchCore | Anomalib | P0 | not-reviewed |
| `ms.arch.23.fastflow` | FastFlow | Anomalib | P1 | not-reviewed |
| `ms.arch.23.stfpm` | STFPM | Anomalib | P1 | not-reviewed |
| `ms.arch.23.reverse-distillation` | Reverse Distillation | Anomalib | P1 | not-reviewed |
| `ms.arch.23.efficientad` | EfficientAD | Anomalib | P0 | not-reviewed |
| `ms.arch.23.draem` | DRAEM | Anomalib | P1 | not-reviewed |
| `ms.arch.23.cflow-ad` | CFLOW-AD | Anomalib | P1 | not-reviewed |
| `ms.arch.23.dfkde` | DFKDE | Anomalib | P1 | not-reviewed |
| `ms.arch.23.dfm` | DFM | Anomalib | P1 | not-reviewed |
| `ms.arch.23.ganomaly` | GANomaly | Anomalib | P1 | not-reviewed |
| `ms.arch.23.anomaly-transformer` | Anomaly Transformer | Time Series Library | P1 | not-reviewed |
| `ms.arch.23.tranad` | TranAD | Official TranAD | P1 | not-reviewed |

## Task queue

See [architecture-23-anomaly-detection-architectures.md](../../../tasks/generated/architecture-23-anomaly-detection-architectures.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
