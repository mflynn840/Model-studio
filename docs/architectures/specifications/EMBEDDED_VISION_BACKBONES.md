# Embedded vision backbone specification

## Scope and evidence

The inventory prioritizes ResNet, small MobileNet, EfficientNet, RepVGG, MobileOne, GhostNet, and related CNNs for edge inference. This document specifies the integration and measurement contract; the inventory's upstream references, exact variants, weight terms, and Modalix compatibility remain per-entry verification tasks.

Primary design sources: [ResNet, arXiv:1512.03385](https://arxiv.org/abs/1512.03385), [MobileNetV2, arXiv:1801.04381](https://arxiv.org/abs/1801.04381), and [EfficientNet, arXiv:1905.11946](https://arxiv.org/abs/1905.11946). Paper-derived operation descriptions do not replace pinning and inspecting the selected implementation.

## Image tensor and preprocessing contract

Training framework contract: `[N,C,H,W]` float or declared integer dtype with explicit color encoding, bit depth, channel order, range, normalization, crop/resize/interpolation, pad policy, and mean/std. Export contract may use NCHW or NHWC only when explicitly mapped to the compiler input. A model may have fixed input size, a set of legal sizes, or dynamic axes; each variant declares this. Do not hide letterboxing, color conversion, quantization, or image decode inside an undocumented model wrapper.

The deployed transform record includes decode library/version, EXIF/orientation handling, color order, resize rule, rounding, padding value/alignment, normalization and dtype/quantization. Golden inputs include landscape, portrait, odd dimensions, grayscale/alpha rejection or conversion, and extreme-range values.

## Native block and family contracts

- **Residual CNN:** identity or projection shortcut; each branch's stride/channels are explicit; addition occurs only at matching shapes. `BasicBlock` and `Bottleneck` are distinct variants, not inferred from a display name.
- **Depthwise-separable CNN:** depthwise convolution (`groups=C_in`) plus pointwise projection. The channel multiplier, expansion, stride, activation placement and normalization are explicit.
- **Inverted residual / linear bottleneck:** optional expansion pointwise conv, depthwise spatial conv, linear projection, and residual only when stride and input/output channels permit. Narrow projection is not followed by a nonlinear activation unless the pinned variant specifies it.
- **Squeeze-and-excitation / channel attention:** global pooling axes, reduction ratio, nonlinearities, scale activation and broadcasting are declared.
- **Compound scaling:** depth/width/resolution coefficients and channel rounding are recorded; a named B0–B7/EfficientNetV2 variant binds exact coefficients and stage schedule from a pinned source.
- **Re-parameterized block:** training-time branches and deploy-time fused convolution are separate graph states. Conversion is explicit and creates a child artifact; fused weights are numerically compared with the unfused model.
- **Ghost/Shuffle/RepViT/EdgeNeXt and similar:** treated as their own model families with exact module schedules and operator definitions; no generic approximation inherits the family name.

## Training requirements

Store architecture variant, image size, data split hashes, class map, interpolation and augmentation recipe, optimizer, schedule, batch/precision, seed, and checkpoint rule. Pretrained checkpoint load reports missing/unexpected keys and license/provenance. Fine-tuning must state which stages are frozen and how normalization statistics behave. Classification training consumes logits and integer labels unless a task declares otherwise. Evaluation uses the declared validation/test split with identical deterministic resize/normalization and reports per-class metrics and confidence policy.

## Edge optimization and NAS

Search choices may include input resolution, stage depth, channel widths, kernel size, expansion ratio, activation, normalization, shortcut, squeeze-excitation, and head width. Every candidate validates channel/group divisibility and target constraints before model construction. Cost estimation reports parameter bytes, activation memory upper bound, MACs with explicit counting convention, and measured target latency if a matching device profile exists. MACs alone are never used as a latency guarantee.

Surgery supports only transformations with verified numerical parity: classifier replacement, head removal, channel pruning with dependent tensor updates, BN folding, and re-parameterization. Record before/after graph and checkpoint maps. PTQ/QAT uses target-defined per-tensor/per-channel granularity and calibrated data representative of real camera preprocessing. Report task metric, tensor error, saturation, and measured target performance.

## Export and compiler gates

Begin with fixed shape and common convolution/normalization/activation/pooling/residual ops. Check graph structure and tensor contracts after export. Separate exporter graph validation, independent CPU/host runtime comparison, target operator report, native compilation, host functional run, physical device run, and benchmark. Target analyzers specifically report depthwise/grouped convolution, dilation, asymmetric padding, Resize/interpolation, concatenation/addition, quantization axis, sigmoid/SiLU/hard-swish, and dynamic shape support based on exact SDK evidence.

## Acceptance tests

- Verify output shapes and residual branch alignment across minimum/odd/legal input resolutions.
- Verify train/eval normalization and checkpoint load behavior.
- For fused/reparameterized forms, compare deterministic outputs and gradients where training form is differentiable.
- Run PyTorch-to-export numerical parity and task metric checks for each variant.
- Record per-target compile/host/device/performance statuses; absence of SDK/device is blocked/unverified.
- Compare measured parameter count and MAC formula with framework output; benchmark actual edge latency and memory separately.
