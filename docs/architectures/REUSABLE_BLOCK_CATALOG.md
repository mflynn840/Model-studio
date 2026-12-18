# Reusable block catalog

Reusable blocks are the preferred base for first-party configurable models and NAS. Each block has a versioned config schema and must expose a deterministic `forward` contract; block registration is explicit and does not import optional libraries.

| Block family | P0 contract | Shape and gradient checks | Export/target risks |
|---|---|---|---|
| Linear, embedding | Input feature/token axes and output feature/vocab axes | Empty/invalid dimensions, padding index, initialization, finite gradients | Dynamic vocab/indices and gather/scatter operators |
| Conv1D/2D/3D | Explicit channel/temporal/spatial axes, kernel/stride/padding/dilation/groups | Formula for output size, odd/even boundaries, groups divisibility | Conv3d support, asymmetric padding, dynamic dimensions |
| Depthwise/separable/grouped convolution | Channel multiplier and legal group constraints | Equivalence to explicit decomposition, gradients | Channel multiple constraints, operator fusion |
| Residual/bottleneck/inverted residual/dense blocks | Main/skip branch contract and projection rule | Branch equality, zero/identity initialization where applicable | Add/concat support, static channel shapes |
| Normalization | Axis, running-stat behavior, epsilon, affine state | Train/eval switch, tiny batch, variance stability | Folding, batch-stat semantics, per-channel quantization |
| Activation/dropout/stochastic depth | Elementwise or sample/sequence behavior | deterministic inference, expected train/eval semantics | Unsupported/custom nonlinearities |
| Pooling/upsample/resize | Kernel, stride, alignment, interpolation mode | Shape formulas, boundary/padding | `align_corners`, nearest mode, dynamic scale |
| Attention | Q/K/V layout, masks, causal semantics, scale, dropout | Mask edge cases, causal leakage, gradient/precision | MatMul/Softmax memory, fused kernels, sequence dynamics |
| Positional encoding/RoPE | Position axis, rotary dimensions, scaling | Offset/cache consistency, odd dimensions, long sequence | Sin/Cos and dynamic indexing support |
| FFN/gated FFN | Expansion factor, activation, gate order | Parameter count, finite outputs, gradients | Fused activation/operator coverage |
| Recurrent LSTM/GRU/TCN | Sequence layout, state, directionality, padding mask | Sequence lengths, packed batches, state continuation | PackedSequence and stateful streaming limitations |
| State-space/MoE | Scan/state, routing/top-k, expert capacity and overflow | Long sequence, deterministic routing, load balance | Custom scans, dynamic dispatch, data-dependent branches |
| FPN/feature fusion/skip paths | Named pyramid levels, stride/channels, fusion rule | Alignment, odd spatial shapes, missing level | Resize/concat support and memory use |
| Complex/DSP | Real/imag or complex representation; units and sampling metadata | Complex gradient convention, numerical stability | FFT/complex operator support often target-specific |
| Graph/point cloud | Sparse indices, aggregation, neighborhood construction | Empty graph, batch isolation, permutation tests | Dynamic sparse ops and custom CUDA |

Every implementation record must add exact constructor parameters, defaults/ranges, mathematical operation, input/output shapes, initialization, serialization, parameter/MAC/memory estimates, no-allocation shape inference, test vectors, optional dependency, ONNX behavior, quantization behavior, and tested targets. Complex-valued, sparse, dynamic-routing, FFT, and scan blocks must default to `unverified` for embedded targets until compiler evidence exists.
