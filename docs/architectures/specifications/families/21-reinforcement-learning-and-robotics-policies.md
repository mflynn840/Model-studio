<!-- GENERATED_ARCH_FAMILY_SPEC -->
# Reinforcement learning and robotics policies

Family ID: `ms.arch.family.21`. This document defines the specification gate for 25 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.21.dqn` | DQN | Stable Baselines3 | P0 | not-reviewed |
| `ms.arch.21.double-dqn` | Double DQN | CleanRL | P0 | not-reviewed |
| `ms.arch.21.dueling-dqn` | Dueling DQN | TorchRL | P1 | not-reviewed |
| `ms.arch.21.rainbow-dqn` | Rainbow DQN | Dopamine PyTorch alternatives via TorchRL | P1 | not-reviewed |
| `ms.arch.21.reinforce` | REINFORCE | PyTorch Examples | P0 | not-reviewed |
| `ms.arch.21.a2c` | A2C | Stable Baselines3 | P0 | not-reviewed |
| `ms.arch.21.ppo` | PPO | Stable Baselines3 | P0 | not-reviewed |
| `ms.arch.21.sac` | SAC | Stable Baselines3 | P0 | not-reviewed |
| `ms.arch.21.td3` | TD3 | Stable Baselines3 | P0 | not-reviewed |
| `ms.arch.21.ddpg` | DDPG | Stable Baselines3 | P1 | not-reviewed |
| `ms.arch.21.trpo` | TRPO | SB3 Contrib | P1 | not-reviewed |
| `ms.arch.21.recurrent-ppo` | Recurrent PPO | SB3 Contrib | P1 | not-reviewed |
| `ms.arch.21.decision-transformer` | Decision Transformer | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.21.dreamer-v3` | Dreamer V3 | DreamerV3 PyTorch | P2 | not-reviewed |
| `ms.arch.21.muzero` | MuZero | MuZero General | P2 | not-reviewed |
| `ms.arch.21.behavioral-cloning` | Behavioral cloning | Imitation | P0 | not-reviewed |
| `ms.arch.21.gail` | GAIL | Imitation | P1 | not-reviewed |
| `ms.arch.21.cql` | CQL | d3rlpy | P1 | not-reviewed |
| `ms.arch.21.iql` | IQL | d3rlpy | P1 | not-reviewed |
| `ms.arch.21.diffusion-policy` | Diffusion Policy | Official Diffusion Policy | P0 | not-reviewed |
| `ms.arch.21.action-chunking-transformer` | Action Chunking Transformer | LeRobot | P0 | not-reviewed |
| `ms.arch.21.vq-bet` | VQ-BeT | Official VQ-BeT | P1 | not-reviewed |
| `ms.arch.21.openvla` | OpenVLA | Official OpenVLA | P1 | not-reviewed |
| `ms.arch.21.pi0-pi0-5` | Pi0/Pi0.5 | LeRobot | P1 | not-reviewed |
| `ms.arch.21.smolvla` | SmolVLA | LeRobot | P0 | not-reviewed |

## Task queue

See [architecture-21-reinforcement-learning-and-robotics-policies.md](../../../tasks/generated/architecture-21-reinforcement-learning-and-robotics-policies.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
