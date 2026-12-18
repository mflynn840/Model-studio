<!-- GENERATED_ARCH_FAMILY_SPEC -->
# Scientific machine learning and engineering

Family ID: `ms.arch.family.22`. This document defines the specification gate for 18 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.22.physics-informed-neural-networks` | Physics-informed neural networks | DeepXDE | P1 | not-reviewed |
| `ms.arch.22.fourier-neural-operator` | Fourier Neural Operator | NeuralOperator | P1 | not-reviewed |
| `ms.arch.22.tensorized-fno` | Tensorized FNO | NeuralOperator | P1 | not-reviewed |
| `ms.arch.22.deeponet` | DeepONet | DeepXDE | P1 | not-reviewed |
| `ms.arch.22.physics-informed-neural-operator` | Physics-informed neural operator | NeuralOperator | P1 | not-reviewed |
| `ms.arch.22.graph-neural-operator` | Graph neural operator | NeuralOperator | P2 | not-reviewed |
| `ms.arch.22.meshgraphnet` | MeshGraphNet | NVIDIA PhysicsNeMo | P1 | not-reviewed |
| `ms.arch.22.neural-ode` | Neural ODE | torchdiffeq | P1 | not-reviewed |
| `ms.arch.22.neural-sde` | Neural SDE | torchsde | P2 | not-reviewed |
| `ms.arch.22.neural-controlled-differential-equation` | Neural controlled differential equation | torchcde | P2 | not-reviewed |
| `ms.arch.22.deep-equilibrium-model` | Deep equilibrium model | TorchDEQ | P2 | not-reviewed |
| `ms.arch.22.learned-inverse-problems` | Learned inverse problems | DeepInv | P1 | not-reviewed |
| `ms.arch.22.gaussian-processes` | Gaussian processes | GPyTorch | P1 | not-reviewed |
| `ms.arch.22.deep-gaussian-processes` | Deep Gaussian processes | GPyTorch | P2 | not-reviewed |
| `ms.arch.22.bayesian-neural-networks` | Bayesian neural networks | Bayesian-Torch | P1 | not-reviewed |
| `ms.arch.22.probabilistic-neural-networks` | Probabilistic neural networks | Pyro | P1 | not-reviewed |
| `ms.arch.22.neural-radiance-fields` | Neural radiance fields | Nerfstudio | P2 | not-reviewed |
| `ms.arch.22.3d-gaussian-splatting` | 3D Gaussian splatting | gsplat | P2 | not-reviewed |

## Task queue

See [architecture-22-scientific-machine-learning-and-engineering.md](../../../tasks/generated/architecture-22-scientific-machine-learning-and-engineering.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
