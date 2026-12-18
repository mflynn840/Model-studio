<!-- GENERATED_ARCH_FAMILY_SPEC -->
# Language models and transformer architectures

Family ID: `ms.arch.family.11`. This document defines the specification gate for 53 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.11.original-transformer` | Original Transformer | PyTorch | P0 | not-reviewed |
| `ms.arch.11.bert` | BERT | Transformers | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.roberta` | RoBERTa | Transformers | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.distilbert` | DistilBERT | Transformers | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.albert` | ALBERT | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.deberta-v1-v2-v3` | DeBERTa V1/V2/V3 | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.electra` | ELECTRA | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.modernbert` | ModernBERT | Transformers | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.longformer` | Longformer | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.bigbird` | BigBird | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.t5` | T5 | Transformers | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.flan-t5` | FLAN-T5 | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.bart` | BART | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.mt5` | mT5 | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.pegasus` | Pegasus | Transformers | P2 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.gpt-2` | GPT-2 | nanoGPT | P0 | not-reviewed |
| `ms.arch.11.gpt-neo` | GPT-Neo | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.gpt-neox` | GPT-NeoX | EleutherAI GPT-NeoX | P1 | not-reviewed |
| `ms.arch.11.gpt-j` | GPT-J | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.opt` | OPT | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.bloom` | BLOOM | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.pythia` | Pythia | EleutherAI Pythia | P0 | not-reviewed |
| `ms.arch.11.llama-family` | Llama family | Transformers | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.mistral-family` | Mistral family | Transformers | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.mixtral-moe` | Mixtral MoE | Transformers | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.qwen-dense` | Qwen dense | Transformers | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.qwen-moe` | Qwen MoE | Transformers | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.gemma` | Gemma | Transformers | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.phi` | Phi | Transformers | P0 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.falcon` | Falcon | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.deepseek-dense` | DeepSeek dense | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.deepseek-moe-mla` | DeepSeek MoE/MLA | DeepSeek-V3 | P0 | not-reviewed |
| `ms.arch.11.olmo` | OLMo | AllenAI OLMo | P0 | not-reviewed |
| `ms.arch.11.olmoe` | OLMoE | AllenAI OLMoE | P1 | not-reviewed |
| `ms.arch.11.granite` | Granite | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.smollm` | SmolLM | Hugging Face SmolLM | P0 | not-reviewed |
| `ms.arch.11.glm-family` | GLM family | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.kimi-moe` | Kimi MoE | Kimi-K2 reference | P1 | not-reviewed |
| `ms.arch.11.gpt-oss` | GPT-OSS | OpenAI GPT-OSS | P1 | not-reviewed |
| `ms.arch.11.mamba` | Mamba | Official Mamba | P0 | not-reviewed |
| `ms.arch.11.mamba-2` | Mamba-2 | Official Mamba | P0 | not-reviewed |
| `ms.arch.11.s4` | S4 | State Spaces | P1 | not-reviewed |
| `ms.arch.11.s5` | S5 | S5 PyTorch | P2 | not-reviewed |
| `ms.arch.11.hyena` | Hyena | Safari | P1 | not-reviewed |
| `ms.arch.11.rwkv` | RWKV | RWKV-LM | P1 | not-reviewed |
| `ms.arch.11.retnet` | RetNet | TorchScale | P1 | not-reviewed |
| `ms.arch.11.xlstm` | xLSTM | Official xLSTM | P1 | not-reviewed |
| `ms.arch.11.jamba` | Jamba | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.griffin` | Griffin | Google RecurrentGemma | P2 | not-reviewed |
| `ms.arch.11.reformer` | Reformer | Transformers | P2 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.linear-attention` | Linear attention | Flash Linear Attention | P1 | not-reviewed |
| `ms.arch.11.gated-deltanet` | Gated DeltaNet | Flash Linear Attention | P1 | not-reviewed |
| `ms.arch.11.kimi-linear` | Kimi Linear | Flash Linear Attention | P2 | not-reviewed |

## Task queue

See [architecture-11-language-models-and-transformer-architectures.md](../../../tasks/generated/architecture-11-language-models-and-transformer-architectures.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
