<!-- GENERATED_ARCH_FAMILY_SPEC -->
# Foundational neural network architectures

Family ID: `ms.arch.family.01`. This document defines the specification gate for 19 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.01.linear-network` | Linear network | PyTorch | P0 | not-reviewed |
| `ms.arch.01.multilayer-perceptron-mlp` | Multilayer perceptron (MLP) | PyTorch | P0 | not-reviewed |
| `ms.arch.01.residual-mlp` | Residual MLP | timm | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.01.fully-convolutional-network` | Fully convolutional network | TorchVision | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.01.1d-cnn` | 1D CNN | PyTorch | P0 | not-reviewed |
| `ms.arch.01.2d-cnn` | 2D CNN | PyTorch | P0 | not-reviewed |
| `ms.arch.01.3d-cnn` | 3D CNN | TorchVision | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.01.recurrent-neural-network` | Recurrent neural network | PyTorch | P0 | not-reviewed |
| `ms.arch.01.lstm` | LSTM | PyTorch | P0 | not-reviewed |
| `ms.arch.01.bidirectional-lstm` | Bidirectional LSTM | PyTorch | P0 | not-reviewed |
| `ms.arch.01.gru` | GRU | PyTorch | P0 | not-reviewed |
| `ms.arch.01.temporal-convolutional-network` | Temporal convolutional network | TCN | P0 | not-reviewed |
| `ms.arch.01.complex-valued-neural-network` | Complex-valued neural network | complexPyTorch | P0 | not-reviewed |
| `ms.arch.01.kolmogorov-arnold-network` | Kolmogorov-Arnold network | pykan | P2 | not-reviewed |
| `ms.arch.01.neural-ordinary-differential-equation` | Neural ordinary differential equation | torchdiffeq | P2 | not-reviewed |
| `ms.arch.01.spiking-neural-network` | Spiking neural network | snnTorch | P2 | not-reviewed |
| `ms.arch.01.liquid-neural-network` | Liquid neural network | ncps | P2 | not-reviewed |
| `ms.arch.01.mixture-of-experts` | Mixture of experts | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.01.capsule-network` | Capsule network | CapsNet-PyTorch | P3 | not-reviewed |

## Task queue

See [architecture-01-foundational-neural-network-architectures.md](../../../tasks/generated/architecture-01-foundational-neural-network-architectures.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
