<!-- GENERATED_ARCH_FAMILY_SPEC -->
# Vision-language and multimodal architectures

Family ID: `ms.arch.family.12`. This document defines the specification gate for 18 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.12.clip` | CLIP | OpenCLIP | P0 | not-reviewed |
| `ms.arch.12.siglip` | SigLIP | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.12.blip` | BLIP | Salesforce LAVIS | P1 | not-reviewed |
| `ms.arch.12.blip-2` | BLIP-2 | Salesforce LAVIS | P1 | not-reviewed |
| `ms.arch.12.instructblip` | InstructBLIP | Salesforce LAVIS | P1 | not-reviewed |
| `ms.arch.12.llava` | LLaVA | Official LLaVA | P1 | not-reviewed |
| `ms.arch.12.qwen-vl-family` | Qwen-VL family | Transformers | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.12.internvl` | InternVL | Official InternVL | P1 | not-reviewed |
| `ms.arch.12.idefics` | Idefics | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.12.paligemma` | PaliGemma | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.12.florence-2` | Florence-2 | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.12.smolvlm` | SmolVLM | Transformers | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.12.minicpm-v` | MiniCPM-V | Official MiniCPM-V | P1 | not-reviewed |
| `ms.arch.12.imagebind` | ImageBind | Official ImageBind | P1 | not-reviewed |
| `ms.arch.12.perceiver` | Perceiver | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.12.perceiver-io` | Perceiver IO | Perceiver PyTorch | P1 | not-reviewed |
| `ms.arch.12.flamingo-style-architectures` | Flamingo-style architectures | OpenFlamingo | P2 | not-reviewed |
| `ms.arch.12.beit-3` | BEiT-3 | Microsoft UniLM | P2 | not-reviewed |

## Task queue

See [architecture-12-vision-language-and-multimodal-architectures.md](../../../tasks/generated/architecture-12-vision-language-and-multimodal-architectures.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
