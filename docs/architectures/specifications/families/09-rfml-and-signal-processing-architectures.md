<!-- GENERATED_ARCH_FAMILY_SPEC -->
# RFML and signal processing architectures

Family ID: `ms.arch.family.09`. This document defines the specification gate for 37 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.09.raw-iq-1d-cnn` | Raw IQ 1D CNN | PyTorch | P0 | not-reviewed |
| `ms.arch.09.residual-1d-cnn` | Residual 1D CNN | Native using PyTorch | P0 | not-reviewed |
| `ms.arch.09.complex-valued-cnn` | Complex-valued CNN | complexPyTorch | P0 | not-reviewed |
| `ms.arch.09.complex-valued-resnet` | Complex-valued ResNet | Native using complexPyTorch | P0 | not-reviewed |
| `ms.arch.09.complex-valued-autoencoder` | Complex-valued autoencoder | Native using complexPyTorch | P0 | not-reviewed |
| `ms.arch.09.1d-convolutional-autoencoder` | 1D convolutional autoencoder | Native PyTorch | P0 | not-reviewed |
| `ms.arch.09.1d-denoising-autoencoder` | 1D denoising autoencoder | Native PyTorch | P0 | not-reviewed |
| `ms.arch.09.1d-u-net` | 1D U-Net | Native PyTorch | P0 | not-reviewed |
| `ms.arch.09.rf-variational-autoencoder` | RF variational autoencoder | Native PyTorch | P1 | not-reviewed |
| `ms.arch.09.iq-lstm` | IQ LSTM | Native PyTorch | P0 | not-reviewed |
| `ms.arch.09.iq-gru` | IQ GRU | Native PyTorch | P0 | not-reviewed |
| `ms.arch.09.cldnn` | CLDNN | Native PyTorch CNN/LSTM/MLP composition | P0 | not-reviewed |
| `ms.arch.09.cnn-gru` | CNN-GRU | Native PyTorch | P0 | not-reviewed |
| `ms.arch.09.cnn-lstm` | CNN-LSTM | Native PyTorch | P0 | not-reviewed |
| `ms.arch.09.cnn-transformer` | CNN-Transformer | Native PyTorch | P0 | not-reviewed |
| `ms.arch.09.temporal-convolutional-network` | Temporal convolutional network | TCN | P0 | not-reviewed |
| `ms.arch.09.inceptiontime` | InceptionTime | tsai | P0 | not-reviewed |
| `ms.arch.09.xresnet1d` | XResNet1D | tsai | P0 | not-reviewed |
| `ms.arch.09.xceptiontime` | XceptionTime | tsai | P1 | not-reviewed |
| `ms.arch.09.omniscalecnn` | OmniScaleCNN | tsai | P1 | not-reviewed |
| `ms.arch.09.iq-transformer` | IQ transformer | TorchSig and native attention blocks | P0 | not-reviewed |
| `ms.arch.09.rf-foundation-encoder` | RF foundation encoder | TorchSig Models | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.09.rf-state-space-model` | RF state-space model | Mamba adaptation | P1 | not-reviewed |
| `ms.arch.09.spectrogram-resnet` | Spectrogram ResNet | timm adaptation | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.09.spectrogram-efficientnet` | Spectrogram EfficientNet | timm adaptation | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.09.spectrogram-mobilenet` | Spectrogram MobileNet | timm adaptation | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.09.spectrogram-yolo` | Spectrogram YOLO | MMYOLO adaptation | P0 | not-reviewed |
| `ms.arch.09.spectrogram-segmentation` | Spectrogram segmentation | MMSegmentation adaptation | P0 | not-reviewed |
| `ms.arch.09.siamese-emitter-fingerprinting` | Siamese emitter fingerprinting | PyTorch Metric Learning | P0 | not-reviewed |
| `ms.arch.09.contrastive-rf-encoder` | Contrastive RF encoder | Lightly adaptation | P1 | not-reviewed |
| `ms.arch.09.multi-antenna-fusion-network` | Multi-antenna fusion network | Native PyTorch | P0 | not-reviewed |
| `ms.arch.09.neural-direction-of-arrival-estimator` | Neural direction-of-arrival estimator | Native PyTorch | P1 | not-reviewed |
| `ms.arch.09.neural-channel-estimator` | Neural channel estimator | Native PyTorch | P1 | not-reviewed |
| `ms.arch.09.neural-beamforming-network` | Neural beamforming network | Native PyTorch | P1 | not-reviewed |
| `ms.arch.09.rf-source-separation-network` | RF source separation network | Asteroid adaptation | P1 | not-reviewed |
| `ms.arch.09.rf-diffusion-denoiser` | RF diffusion denoiser | Diffusers adaptation | P2 | not-reviewed |
| `ms.arch.09.deep-unfolding-network` | Deep unfolding network | DeepInv adaptation | P1 | not-reviewed |

## Task queue

See [architecture-09-rfml-and-signal-processing-architectures.md](../../../tasks/generated/architecture-09-rfml-and-signal-processing-architectures.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
