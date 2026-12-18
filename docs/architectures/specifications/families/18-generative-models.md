<!-- GENERATED_ARCH_FAMILY_SPEC -->
# Generative models

Family ID: `ms.arch.family.18`. This document defines the specification gate for 29 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.18.vanilla-gan` | Vanilla GAN | PyTorch-GAN | P0 | not-reviewed |
| `ms.arch.18.dcgan` | DCGAN | PyTorch Examples | P0 | not-reviewed |
| `ms.arch.18.conditional-gan` | Conditional GAN | PyTorch-GAN | P1 | not-reviewed |
| `ms.arch.18.wgan` | WGAN | PyTorch-GAN | P1 | not-reviewed |
| `ms.arch.18.wgan-gp` | WGAN-GP | PyTorch-GAN | P1 | not-reviewed |
| `ms.arch.18.lsgan` | LSGAN | PyTorch-GAN | P1 | not-reviewed |
| `ms.arch.18.pix2pix` | Pix2Pix | CycleGAN and Pix2Pix | P1 | not-reviewed |
| `ms.arch.18.cyclegan` | CycleGAN | CycleGAN and Pix2Pix | P1 | not-reviewed |
| `ms.arch.18.stylegan2` | StyleGAN2 | NVIDIA StyleGAN2-ADA | P2 | not-reviewed |
| `ms.arch.18.stylegan3` | StyleGAN3 | NVIDIA StyleGAN3 | P2 | not-reviewed |
| `ms.arch.18.srgan` | SRGAN | BasicSR | P1 | not-reviewed |
| `ms.arch.18.esrgan` | ESRGAN | BasicSR | P1 | not-reviewed |
| `ms.arch.18.ddpm` | DDPM | Diffusers | P0 | not-reviewed |
| `ms.arch.18.ddim` | DDIM | Diffusers | P1 | not-reviewed |
| `ms.arch.18.score-based-diffusion` | Score-based diffusion | Score SDE PyTorch | P1 | not-reviewed |
| `ms.arch.18.edm` | EDM | NVIDIA EDM | P1 | not-reviewed |
| `ms.arch.18.latent-diffusion` | Latent diffusion | CompVis Latent Diffusion | P1 | not-reviewed |
| `ms.arch.18.stable-diffusion` | Stable Diffusion | Diffusers | P1 | not-reviewed |
| `ms.arch.18.sdxl` | SDXL | Diffusers | P1 | not-reviewed |
| `ms.arch.18.stable-diffusion-3` | Stable Diffusion 3 | Diffusers | P2 | not-reviewed |
| `ms.arch.18.diffusion-transformer-dit` | Diffusion Transformer (DiT) | Official DiT | P1 | not-reviewed |
| `ms.arch.18.controlnet` | ControlNet | Official ControlNet | P1 | not-reviewed |
| `ms.arch.18.flux` | FLUX | Black Forest Labs FLUX | P2 | not-reviewed |
| `ms.arch.18.flow-matching` | Flow matching | Meta Flow Matching | P1 | not-reviewed |
| `ms.arch.18.rectified-flow` | Rectified flow | Rectified Flow | P1 | not-reviewed |
| `ms.arch.18.video-diffusion` | Video diffusion | Diffusers | P2 | not-reviewed |
| `ms.arch.18.realnvp` | RealNVP | nflows | P1 | not-reviewed |
| `ms.arch.18.glow-style-normalizing-flows` | Glow-style normalizing flows | nflows foundation | P2 | not-reviewed |
| `ms.arch.18.neural-spline-flows` | Neural spline flows | nflows | P1 | not-reviewed |

## Task queue

See [architecture-18-generative-models.md](../../../tasks/generated/architecture-18-generative-models.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
