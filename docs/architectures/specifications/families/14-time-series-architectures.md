<!-- GENERATED_ARCH_FAMILY_SPEC -->
# Time-series architectures

Family ID: `ms.arch.family.14`. This document defines the specification gate for 24 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.14.fcn1d` | FCN1D | tsai | P0 | not-reviewed |
| `ms.arch.14.resnet1d` | ResNet1D | tsai | P0 | not-reviewed |
| `ms.arch.14.inceptiontime` | InceptionTime | tsai | P0 | not-reviewed |
| `ms.arch.14.lstm-fcn` | LSTM-FCN | tsai | P0 | not-reviewed |
| `ms.arch.14.gru-fcn` | GRU-FCN | tsai | P0 | not-reviewed |
| `ms.arch.14.tcn` | TCN | TCN | P0 | not-reviewed |
| `ms.arch.14.deepar` | DeepAR | GluonTS | P1 | not-reviewed |
| `ms.arch.14.n-beats` | N-BEATS | NeuralForecast | P1 | not-reviewed |
| `ms.arch.14.n-hits` | N-HiTS | NeuralForecast | P1 | not-reviewed |
| `ms.arch.14.temporal-fusion-transformer` | Temporal Fusion Transformer | PyTorch Forecasting | P0 | not-reviewed |
| `ms.arch.14.informer` | Informer | Time Series Library | P1 | not-reviewed |
| `ms.arch.14.autoformer` | Autoformer | Time Series Library | P1 | not-reviewed |
| `ms.arch.14.fedformer` | FEDformer | Time Series Library | P1 | not-reviewed |
| `ms.arch.14.patchtst` | PatchTST | Time Series Library | P0 | not-reviewed |
| `ms.arch.14.timesnet` | TimesNet | Time Series Library | P0 | not-reviewed |
| `ms.arch.14.itransformer` | iTransformer | Time Series Library | P1 | not-reviewed |
| `ms.arch.14.dlinear` | DLinear | Time Series Library | P0 | not-reviewed |
| `ms.arch.14.nlinear` | NLinear | Time Series Library | P0 | not-reviewed |
| `ms.arch.14.tsmixer` | TSMixer | NeuralForecast | P1 | not-reviewed |
| `ms.arch.14.timemixer` | TimeMixer | Time Series Library | P1 | not-reviewed |
| `ms.arch.14.chronos` | Chronos | Amazon Chronos | P1 | not-reviewed |
| `ms.arch.14.timesfm` | TimesFM | Google TimesFM | P1 | not-reviewed |
| `ms.arch.14.moment` | MOMENT | Official MOMENT | P1 | not-reviewed |
| `ms.arch.14.moirai` | Moirai | Salesforce Uni2TS | P1 | not-reviewed |

## Task queue

See [architecture-14-time-series-architectures.md](../../../tasks/generated/architecture-14-time-series-architectures.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
