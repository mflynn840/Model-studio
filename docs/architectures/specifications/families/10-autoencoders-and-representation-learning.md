<!-- GENERATED_ARCH_FAMILY_SPEC -->
# Autoencoders and representation learning

Family ID: `ms.arch.family.10`. This document defines the specification gate for 22 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.10.dense-autoencoder` | Dense autoencoder | PyTorch Examples | P0 | not-reviewed |
| `ms.arch.10.convolutional-autoencoder` | Convolutional autoencoder | Native PyTorch | P0 | not-reviewed |
| `ms.arch.10.residual-autoencoder` | Residual autoencoder | Native PyTorch | P0 | not-reviewed |
| `ms.arch.10.denoising-autoencoder` | Denoising autoencoder | Native PyTorch | P0 | not-reviewed |
| `ms.arch.10.sparse-autoencoder` | Sparse autoencoder | SAELens | P1 | not-reviewed |
| `ms.arch.10.variational-autoencoder` | Variational autoencoder | PyTorch-VAE | P0 | not-reviewed |
| `ms.arch.10.beta-vae` | Beta-VAE | PyTorch-VAE | P1 | not-reviewed |
| `ms.arch.10.conditional-vae` | Conditional VAE | PyTorch-VAE | P1 | not-reviewed |
| `ms.arch.10.vq-vae` | VQ-VAE | Vector Quantize PyTorch | P1 | not-reviewed |
| `ms.arch.10.vq-vae-2` | VQ-VAE-2 | Vector Quantize PyTorch foundation | P2 | not-reviewed |
| `ms.arch.10.vqgan` | VQGAN | Taming Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.10.masked-autoencoder` | Masked autoencoder | Official MAE | P1 | not-reviewed |
| `ms.arch.10.siamese-network` | Siamese network | PyTorch Metric Learning | P0 | not-reviewed |
| `ms.arch.10.triplet-network` | Triplet network | PyTorch Metric Learning | P0 | not-reviewed |
| `ms.arch.10.simclr` | SimCLR | Lightly | P1 | not-reviewed |
| `ms.arch.10.moco` | MoCo | Official MoCo | P1 | not-reviewed |
| `ms.arch.10.byol` | BYOL | Lightly | P1 | not-reviewed |
| `ms.arch.10.simsiam` | SimSiam | Official SimSiam | P1 | not-reviewed |
| `ms.arch.10.barlow-twins` | Barlow Twins | Lightly | P1 | not-reviewed |
| `ms.arch.10.vicreg` | VICReg | Lightly | P1 | not-reviewed |
| `ms.arch.10.jepa` | JEPA | I-JEPA | P2 | not-reviewed |
| `ms.arch.10.video-jepa` | Video JEPA | V-JEPA 2 | P2 | not-reviewed |

## Task queue

See [architecture-10-autoencoders-and-representation-learning.md](../../../tasks/generated/architecture-10-autoencoders-and-representation-learning.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
