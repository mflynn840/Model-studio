<!-- GENERATED_ARCH_FAMILY_SPEC -->
# Image restoration, denoising and super-resolution

Family ID: `ms.arch.family.19`. This document defines the specification gate for 18 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.19.srcnn` | SRCNN | SRCNN PyTorch | P0 | not-reviewed |
| `ms.arch.19.fsrcnn` | FSRCNN | FSRCNN PyTorch | P0 | not-reviewed |
| `ms.arch.19.espcn` | ESPCN | ESPCN PyTorch | P0 | not-reviewed |
| `ms.arch.19.edsr` | EDSR | BasicSR | P1 | not-reviewed |
| `ms.arch.19.rcan` | RCAN | BasicSR | P1 | not-reviewed |
| `ms.arch.19.real-esrgan` | Real-ESRGAN | Official Real-ESRGAN | P1 | not-reviewed |
| `ms.arch.19.dncnn` | DnCNN | KAIR | P0 | not-reviewed |
| `ms.arch.19.ffdnet` | FFDNet | KAIR | P0 | not-reviewed |
| `ms.arch.19.drunet` | DRUNet | KAIR | P1 | not-reviewed |
| `ms.arch.19.nafnet` | NAFNet | Official NAFNet | P0 | not-reviewed |
| `ms.arch.19.restormer` | Restormer | Official Restormer | P1 | not-reviewed |
| `ms.arch.19.swinir` | SwinIR | Official SwinIR | P1 | not-reviewed |
| `ms.arch.19.hat` | HAT | Official HAT | P2 | not-reviewed |
| `ms.arch.19.mprnet` | MPRNet | Official MPRNet | P1 | not-reviewed |
| `ms.arch.19.mirnet` | MIRNet | Official MIRNet | P1 | not-reviewed |
| `ms.arch.19.noise2noise` | Noise2Noise | DeepInv | P1 | not-reviewed |
| `ms.arch.19.noise2void` | Noise2Void | CAREamics | P1 | not-reviewed |
| `ms.arch.19.basicvsr-plus-plus` | BasicVSR++ | MMagic | P1 | not-reviewed |

## Task queue

See [architecture-19-image-restoration-denoising-and-super-resolution.md](../../../tasks/generated/architecture-19-image-restoration-denoising-and-super-resolution.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
