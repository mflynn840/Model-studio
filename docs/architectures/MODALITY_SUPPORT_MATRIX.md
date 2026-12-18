# Modality support matrix

All modality rows below are planned contracts, not implemented loaders. A model declares concrete modality contracts; do not treat every architecture as accepting every listed modality.

| Modality | Canonical representation to specify | Required metadata and validation | Status |
|---|---|---|---|
| Tabular | Named numeric/categorical columns, batch × feature | Schema version, missing-value and category policy, units, leakage-safe fit scope | Unverified |
| RGB/grayscale/thermal images | NCHW or explicit alternate layout; integer or floating input | Color order, bit depth, range, resize/crop, camera calibration where relevant | Unverified |
| Multispectral/hyperspectral | NCHW/NCTHW with band metadata | Band names/order, wavelength, calibration, sensor response, nodata policy | Unverified |
| Video | Batch × time × channel × height × width (explicit layout) | Frame rate, timestamps, sampling, padding/mask, decode/color policy | Unverified |
| Stereo/depth | Separate left/right images and metric/disparity map contracts | Intrinsics/extrinsics, baseline, depth units, invalid-pixel representation | Unverified |
| Point cloud/LiDAR | Ragged point sets or voxel/pillar tensors | Coordinate frame, units, timestamp, point features, sampling/voxel policy | Unverified |
| Radar | Range-Doppler/angle tensors or raw ADC with explicit axes | Chirp profile, sensor calibration, coordinate convention, timestamp | Unverified |
| RF IQ/complex samples | B × antenna × time × I/Q or explicitly complex tensor | Sample rate, center frequency, channelization, interleaving, scale, phase convention, timestamps | Unverified |
| Spectrogram/audio/speech | B × channel × frequency × time or waveform | Sample rate, FFT/window/hop, units, channel order, padding, text/token alignment | Unverified |
| Text/token sequence | B × sequence IDs plus attention/position masks | Tokenizer revision, vocab hash, BOS/EOS/pad IDs, truncation and language metadata | Unverified |
| Time series | B × time × feature, with optional masks/time deltas | Sampling cadence, timezone/clock, units, missingness, forecast horizon | Unverified |
| Graph | Node/edge features plus index and batch vectors | Node/edge schema, graph direction, stable IDs, sparse representation | Unverified |
| Geospatial | Raster/vector coordinates with CRS | CRS, axis order, units, georeferencing, temporal coverage | Unverified |
| Sensor fusion | Named synchronized per-sensor inputs and masks | Clock alignment, calibration, missing sensor policy, coordinate transforms | Unverified |
| Robotics trajectories/action | Observation/state/action sequences | Frame definitions, action units, safety bounds, episode boundaries and policy version | Unverified |

Each modality implementation must own storage adapters, validation, transform graph, augmentation, batching/padding/masking, visualization, evaluation decode, calibration, export, and representative malformed-input tests. RF workflows additionally require explicit DSP transforms (FFT/STFT/windowing/filtering/resampling/channelization), signal-impairment simulation, SNR, multi-antenna and streaming contracts. `torch` complex dtype availability does not imply target support for complex operators.
