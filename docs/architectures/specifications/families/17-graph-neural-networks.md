<!-- GENERATED_ARCH_FAMILY_SPEC -->
# Graph neural networks

Family ID: `ms.arch.family.17`. This document defines the specification gate for 20 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.17.gcn` | GCN | PyTorch Geometric | P0 | not-reviewed |
| `ms.arch.17.gat` | GAT | PyTorch Geometric | P0 | not-reviewed |
| `ms.arch.17.gatv2` | GATv2 | PyTorch Geometric | P1 | not-reviewed |
| `ms.arch.17.graphsage` | GraphSAGE | PyTorch Geometric | P0 | not-reviewed |
| `ms.arch.17.gin` | GIN | PyTorch Geometric | P1 | not-reviewed |
| `ms.arch.17.graph-isomorphism-network-with-edges` | Graph Isomorphism Network with edges | PyTorch Geometric | P1 | not-reviewed |
| `ms.arch.17.chebnet` | ChebNet | PyTorch Geometric | P1 | not-reviewed |
| `ms.arch.17.graph-u-net` | Graph U-Net | PyTorch Geometric | P1 | not-reviewed |
| `ms.arch.17.graph-autoencoder` | Graph autoencoder | PyTorch Geometric | P1 | not-reviewed |
| `ms.arch.17.variational-graph-autoencoder` | Variational graph autoencoder | PyTorch Geometric | P1 | not-reviewed |
| `ms.arch.17.graph-transformer` | Graph Transformer | PyTorch Geometric | P1 | not-reviewed |
| `ms.arch.17.graph-gps` | Graph GPS | PyTorch Geometric | P1 | not-reviewed |
| `ms.arch.17.relational-gcn` | Relational GCN | PyTorch Geometric | P1 | not-reviewed |
| `ms.arch.17.heterogeneous-graph-transformer` | Heterogeneous graph transformer | PyTorch Geometric | P2 | not-reviewed |
| `ms.arch.17.temporal-graph-network` | Temporal graph network | PyTorch Geometric | P1 | not-reviewed |
| `ms.arch.17.message-passing-neural-network` | Message-passing neural network | PyTorch Geometric | P0 | not-reviewed |
| `ms.arch.17.schnet` | SchNet | PyTorch Geometric | P2 | not-reviewed |
| `ms.arch.17.dimenet-plus-plus` | DimeNet++ | PyTorch Geometric | P2 | not-reviewed |
| `ms.arch.17.e-n-equivariant-gnn` | E(n)-equivariant GNN | EGNN PyTorch | P2 | not-reviewed |
| `ms.arch.17.se-3-transformer` | SE(3) Transformer | SE3 Transformer PyTorch | P2 | not-reviewed |

## Task queue

See [architecture-17-graph-neural-networks.md](../../../tasks/generated/architecture-17-graph-neural-networks.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
