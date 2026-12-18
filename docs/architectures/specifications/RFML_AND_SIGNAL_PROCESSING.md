# RFML and differentiable signal processing specification

## Scope

RF is a first-class modality with physical sampling metadata and complex signal semantics. It must not be silently treated as RGB imagery. The architecture inventory contains raw IQ, complex CNNs, temporal models, spectrogram image adapters, RF detection, emitter fingerprinting, multi-antenna fusion, and differentiable DSP blocks. This is a planned integration contract; none of these families has tracked Model Studio code in this checkout.

## Dataset and tensor contract

Every sample records waveform source/receiver, timestamp/clock domain, sample rate, center frequency, bandwidth if known, antenna/channel count and mapping, gain/AGC state, I/Q ordering, units/scaling, modulation/task labels, capture session/emitter/group identity, and license/collection authority. Dataset manifests preserve original raw samples and hash every shard. Train/test split groups by emitter, capture session, location, or time according to the intended generalization claim; adjacent windows from the same recording cannot leak across splits.

Canonical raw waveform contract: real `float32` tensor `[batch, antenna, time, iq_component]`, where final axis length is exactly 2 and component order is `[I,Q]`. A complex tensor `[batch, antenna, time]` is allowed only in an adapter that declares its exact conversion. Keep sampling metadata outside tensor values and validate sample count against recorded duration/rate.

Canonical spectrogram contract: `[batch, antenna_or_channel, frequency, time, real_imag_or_magnitude]` with representation ID (`complex_stft`, `magnitude`, `power`, `log_power`), sample rate, FFT size, hop, window, window periodicity, center/pad behavior, frequency ordering, normalization, and units. Do not compare models across different STFT definitions without recording the transform change.

## DSP transform graph

Transforms are composable typed nodes: IQ deinterleave/reorder, DC removal, filtering, decimation, resampling, windowing, FFT/STFT/inverse, channelization, whitening, normalization, and feature mapping. Each node defines input/output axes, unit conversion, phase/group delay, boundary padding, state for streaming, deterministic configuration, and target ownership (host, device preprocessing, or model graph). A transform changes are model-lineage changes and receive a new artifact digest.

Resampling records exact rational input/output rate and filter implementation. FIR/IIR records coefficients or stable parameterization, state initialization, delay, and numeric precision. STFT records overlap and boundary semantics; inverse STFT specifies overlap-add normalization and reconstruction tolerance. Frequency/phase augmentation specifies whether it preserves task labels and modifies metadata consistently.

## Model families and interfaces

### Native P0

- Raw-IQ 1D CNN and residual 1D CNN use `Conv1d` over time after a declared antenna/IQ projection or grouped-channel strategy.
- CNN-LSTM/GRU and CLDNN explicitly define whether temporal convolution precedes recurrent layers, what pooling occurs, and which mask/state is carried.
- TCN uses causal convolutions for forecasting/streaming; offline classification may declare non-causal mode separately.
- Multi-antenna fusion names the antenna axis and fusion point (raw, feature, or decision); missing antenna handling is explicit.
- Complex CNN uses complex convolution equations and complex normalization/activation definitions; split-real deployment path proves numerical equivalence.
- Denoising/autoencoder models state whether reconstruction is raw I/Q, complex spectrum, magnitude spectrum, or another representation and use a loss consistent with that representation.

### Adapters and isolated integrations

TorchSig provides RF data/simulation/modeling functionality only after its exact repository, revision, dependency tree and license are recorded. Sionna is a separate wireless communications simulation backend, not assumed to be a general-purpose PyTorch model layer. `tsai`, Lightly, Asteroid, DeepInv, Mamba, and detection/segmentation frameworks are adapter candidates; the seed list's mention is not proof of RF-specific functionality.

## Training and evaluation

Training recipes declare window length/overlap, SNR and channel impairment distributions, class balance, emitter/session grouping, train-only augmentations, normalization fit scope, batch composition, optimizer, loss, schedule, precision, seed, and checkpoint selection. Calibration and test captures must be independently identified. Metrics include task metric and confusion by SNR, frequency band, capture session, emitter, antenna configuration, and hardware/receiver when those slices are meaningful. Use balanced/robust metrics for class imbalance and report sample counts.

RF classification losses consume logits with explicit label map. Denoising records whether noise level is known and measures both waveform-domain and task-level preservation. Detection defines time/frequency bounds, units, threshold/NMS/matching semantics, and labels. Direction-of-arrival tasks record array geometry, phase calibration and angular convention. Neural channel/beamforming models record protocol, channel assumptions, output complex representation and physical metrics.

## Streaming and deployment

Streaming inference uses bounded windows, overlap, timestamps, transform state, recurrent state reset rules, latency budget and dropped-sample behavior. Device input metadata (sample rate, center frequency, gain) must be checked for each stream. No silent resampling or IQ swapping is allowed.

Before target analysis, decompose the model graph into supported operations. Complex conv can be lowered to four real convolutions plus add/sub only if graph/fusion/resource limits permit; FFT, dynamic channelizers and custom scans require separate compiler evidence. Quantization measures I/Q imbalance, phase error, amplitude/SNR shift, task accuracy by SNR, and calibration representativeness. Hardware acceptance includes throughput at the target sample rate, end-to-end buffering latency, sustained operation, memory, and power/thermal evidence where exposed.

## Acceptance gates

- Malformed IQ rank, wrong I/Q width/order, nonfinite values, missing rate/frequency metadata, and sample-count mismatches reject before training.
- Split/leakage report proves emitter/session grouping required by evaluation claim.
- DSP transforms have fixed-vector output tests and inverse/reconstruction checks where applicable.
- Eager native and adapter outputs/gradients match their pinned references within explicit tolerances.
- Training manifest records capture/simulation lineage, transforms, split groups and evaluation slices.
- Portable export, target analysis, quantization, compile, host, hardware, and performance each have separate evidence; no image-runtime success implies raw-IQ support.
