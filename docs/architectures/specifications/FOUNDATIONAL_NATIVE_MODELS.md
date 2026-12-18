# Foundational native architecture specifications

This document defines the first-party P0 tensor/model contracts that can be specified without choosing an external model repository. It does not claim that the modules exist in the current checkout. Stable catalog IDs are in `registry/architectures.json`. Numerical behavior must match PyTorch reference modules for the pinned framework version.

## 1. Shared module contract

Native model builders accept a validated versioned config and return `torch.nn.Module`, a model signature, and a deterministic shape/cost report. Constructors must not start training, download weights, allocate accelerators, or import UI/SDK packages. Every parameter has a documented default, valid range, units, shape effect, and serialization behavior. Unknown parameters fail before allocation.

All public tensor contracts name axes. Floating tensors are required to be finite unless a task explicitly masks missing values. Layout and dtype are never inferred from rank alone. Empty batches, variable-length masks, and dynamic dimensions are supported only if the architecture declares them. Shape inference must not allocate tensors proportional to user input size.

## 2. Linear and MLP family

### Linear network

For input feature vector `x ∈ R^F`, weights `W ∈ R^(O×F)`, optional bias `b ∈ R^O`, compute `y = x W^T + b`. Inputs have shape `[..., F]`; output shape is `[..., O]`. The final axis is the feature axis, and preceding dimensions are preserved. PyTorch weight initialization and state-dict layout are the compatibility reference.

### Multilayer perceptron

An MLP is an ordered sequence of affine layers. Hidden stages may compose `Linear -> optional Normalization -> Activation -> optional Dropout`; the output stage applies only a task-declared output transform. For widths `[d0, d1, ..., dL]`, output shape is `[..., dL]`; parameter count is `Σ(i=1..L)(d(i-1)*di + (bias_i ? di : 0))` plus enabled normalization parameters.

Config fields: `input_features` (positive integer), `hidden_features` (nonempty positive integer list), `output_features` (positive integer), `activation` (registered stable ID), `normalization` (`none|layer_norm|batch_norm_1d`), `dropout` (`0 <= p < 1`), `bias`, and `output_activation` (task-owned, default none). Reject an output width inconsistent with `task.output_schema`.

### Residual MLP

For same-width block input `x`, a residual block computes `y = x + F(x)`; if widths differ, a projection `P(x)` is explicit and the output is `P(x) + F(x)`. Activation order, normalization order, dropout, and projection are named config choices. Do not silently insert a projection or change pre/post-activation semantics. Residual addition requires matching shape/dtype; validate before forward.

### Data, training, evaluation

For classification, targets are integer class IDs and the default loss consumes raw logits (`CrossEntropyLoss` semantics); for multi-label classification use an explicit multi-hot schema and binary logits loss; for regression the output transform and loss are task-declared. Class weights, ignore index, label smoothing, and reduction are config parameters. Log class counts and split identities. Metrics include task-specific primary metric plus sample count and confusion details when applicable.

## 3. Convolution families

### Tensor contracts

`Conv1d`: `[N,C,L]`; `Conv2d`: `[N,C,H,W]`; `Conv3d`: `[N,C,D,H,W]`. Batch-first is fixed for these native contracts. Channel count is positive. Spatial/temporal dimensions are positive integers; symbolic dimensions are permitted only in export profiles that support them. The input preprocessing contract, not the module, owns color conversion and normalization.

For one spatial axis with input `L`, kernel `K`, stride `S`, padding `P`, dilation `D`, output length is `floor((L + 2P - D(K-1) - 1)/S + 1)`. Apply independently per axis. `padding="same"` must state its odd-kernel/asymmetric-padding semantics rather than map ambiguously to a target operator.

### Conv1D / Conv2D / Conv3D

Config includes input/output channels, kernel, stride, padding, dilation, groups, bias, normalization, and activation. Require channels divisible by `groups`; depthwise convolution is `groups == input_channels` with explicit channel multiplier. A classifier uses a task-declared pooling/head; dense prediction preserves spatial dimensions according to the head contract. 3D models declare voxel spacing and patch/volume policy in the dataset contract; memory estimates must account for activation volume.

### CNN blocks and classifier

A native `ConvNormAct` block has explicit operation order and padding. A residual block has two convolutions and a skip identity or declared projection. A depthwise-separable block is depthwise convolution followed by pointwise convolution; parameter/MAC estimates must include both. Global average pooling operates over declared spatial axes. The classifier head maps the pooled feature vector to logits.

Do not call a generic stack a ResNet/MobileNet/EfficientNet without matching a pinned architecture specification. Those named families have separate upstream variants and weight contracts.

## 4. Recurrent and temporal families

### Sequence contract

Native sequence inputs are `[N,T,F]` (`batch_first=true`) with optional boolean valid-token mask `[N,T]`, initial state, and lengths. Padded positions must not contribute to loss/metrics. Output is either sequence `[N,T,H]` or final state `[N,H]`, selected explicitly. Streaming state persistence is a separate capability from batch inference.

### RNN, LSTM, bidirectional LSTM, GRU

Use documented `torch.nn.RNN`, `torch.nn.LSTM`, and `torch.nn.GRU` semantics for the initial native implementation. Config declares input size, hidden size, number of layers, nonlinearity where applicable, bias, batch layout, dropout between layers, directionality, and output selection. Do not hand-roll gate ordering for checkpoint compatibility. For hidden size `H`, bidirectional sequence output has width `2H`; final state direction/layer ordering follows the selected PyTorch version and is covered by explicit tests.

LSTM state contains hidden and cell tensors. GRU/RNN state contains hidden tensor. State shapes are `[layers * directions, N, H]`, even when input uses batch-first layout. Validate state dimensions and device/dtype before execution. Bidirectional models require the full sequence and are not valid causal streaming models.

### Temporal convolutional network

TCN blocks use causal dilated 1D convolutions, residual connections, and explicit padding trim so output at time `t` depends only on inputs `<= t`. Config declares channels per block, kernel size `K`, dilation schedule, number of convolutions per block (fixed to 2 for the first supported variant), dropout, and residual projection. With two convolutions per block and dilation `d_i`, receptive field is `R = 1 + 2(K-1) Σ d_i`. Require integer dilation `>=1`; when exponential schedule is selected, `d_i=2^i` and the resulting receptive field must cover the task context window or the mismatch is reported.

## 5. Complex-valued network and RF-ready representation

The canonical RF input is real tensor `[N,A,T,2]`, axes `antenna,time,{I,Q}`; sample rate, center frequency, antenna calibration, and timestamp are required metadata. An alternate `[N,A,T]` complex dtype is allowed in training-only adapters but must be explicitly lowered to real/imag channels for a target/export backend unless that backend proves complex op support.

For complex convolution with `x=x_r+jx_i`, `W=W_r+jW_i`, the operation is `(W_r*x_r - W_i*x_i) + j(W_r*x_i + W_i*x_r)`, with a declared complex bias. BatchNorm/power normalization, activation, initialization, and gradient convention are explicit; do not apply ordinary ReLU independently to complex values without naming that operation. A split-real implementation must prove parity with the reference on fixed I/Q inputs.

FFT/STFT, FIR/IIR, decimation, resampling, and windowing are transform nodes with exact sampling units and parameters, not implicit model preprocessing. Edge compatibility is unverified for complex arithmetic, FFT, custom scan, and dynamic channelization until each target compiler proves otherwise.

## 6. Specialized or research families

KAN (`pykan`), neural ODE (`torchdiffeq`), spiking networks (`snnTorch`), liquid networks (`ncps`), mixture-of-experts, and capsule networks are isolated adapter/research families until their precise upstream revision, training semantics, optional kernels, convergence behavior, and export/target constraints are reviewed. Their names alone do not define equations or support levels. The registry requires per-variant source citations and mathematical operation details before implementation tasks can leave `planned`.

## 7. Training and checkpoint policy

Training uses deterministic data ordering when feasible, explicit seeds and worker seed derivation, task-defined loss/metric, optimizer/schedule configuration, gradient clipping/accumulation, precision mode, and checkpoint cadence. A checkpoint stores architecture ID/config schema version, framework version, state dict, optimizer/scheduler/scaler state when resumable, run ID, dataset/config hashes, and source/weight license references. Load reports list missing/unexpected keys; strict is default for same-variant resume. Fine-tune/head replacement is an explicit migration that creates a child artifact.

## 8. Export, edge analysis, and acceptance

Export is attempted only after eager parity and shape tests. Initial safe subset is fixed batch/shape, float input/output, standard Linear/Conv/activation/pooling/normalization/add/matmul operations. Dynamic axes, recurrent state, complex arithmetic, FFT, `grid_sample`, sparse ops, data-dependent routing, and custom extensions remain unverified until a backend-specific test succeeds.

Required tests: config negative cases; shape formulas over generated dimensions; forward parity to torch references; finite gradients and gradient checks where differentiable; checkpoint roundtrip; train/evaluate smoke; ONNX checker; independent ONNX runtime output error; target operator report; quantization delta; compiler and host/device run evidence. Accuracy and tolerance thresholds are specified per task/model and never copied from another family by default.
