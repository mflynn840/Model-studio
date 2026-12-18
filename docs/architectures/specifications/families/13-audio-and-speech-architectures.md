<!-- GENERATED_ARCH_FAMILY_SPEC -->
# Audio and speech architectures

Family ID: `ms.arch.family.13`. This document defines the specification gate for 27 inventory rows; it does not assert that any row is implemented or supported.

## Required architecture-specific specification

For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.

Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.

## Inventory rows

| ID | Name | Suggested implementation | Priority seed | Current evidence state |
|---|---|---|---|---|
| `ms.arch.13.audio-cnn` | Audio CNN | PANNs | P0 | not-reviewed |
| `ms.arch.13.crnn` | CRNN | SpeechBrain | P0 | not-reviewed |
| `ms.arch.13.sincnet` | SincNet | Official SincNet | P0 | not-reviewed |
| `ms.arch.13.wavenet` | WaveNet | WaveNet Vocoder | P1 | not-reviewed |
| `ms.arch.13.wavernn` | WaveRNN | TorchAudio | P1 | not-reviewed |
| `ms.arch.13.audio-spectrogram-transformer` | Audio Spectrogram Transformer | Official AST | P1 | not-reviewed |
| `ms.arch.13.beats` | BEATs | Microsoft UniLM | P1 | not-reviewed |
| `ms.arch.13.wav2vec-2-0` | wav2vec 2.0 | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.13.hubert` | HuBERT | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.13.wavlm` | WavLM | Transformers | P1 | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.13.whisper` | Whisper | OpenAI Whisper | P0 | not-reviewed |
| `ms.arch.13.conformer` | Conformer | NVIDIA NeMo | P0 | not-reviewed |
| `ms.arch.13.rnn-transducer` | RNN Transducer | NVIDIA NeMo | P1 | not-reviewed |
| `ms.arch.13.deepspeech2` | DeepSpeech2 | SpeechBrain foundation | P1 | not-reviewed |
| `ms.arch.13.ecapa-tdnn` | ECAPA-TDNN | SpeechBrain | P0 | not-reviewed |
| `ms.arch.13.conv-tasnet` | Conv-TasNet | Asteroid | P0 | not-reviewed |
| `ms.arch.13.dprnn` | DPRNN | Asteroid | P1 | not-reviewed |
| `ms.arch.13.sepformer` | SepFormer | SpeechBrain | P1 | not-reviewed |
| `ms.arch.13.demucs` | Demucs | Official Demucs | P1 | not-reviewed |
| `ms.arch.13.deepfilternet` | DeepFilterNet | Official DeepFilterNet | P0 | not-reviewed |
| `ms.arch.13.dccrn` | DCCRN | SpeechBrain and native complex blocks | P1 | not-reviewed |
| `ms.arch.13.hifi-gan` | HiFi-GAN | Official HiFi-GAN | P1 | not-reviewed |
| `ms.arch.13.tacotron-2` | Tacotron 2 | NVIDIA DeepLearningExamples | P1 | not-reviewed |
| `ms.arch.13.fastspeech-2` | FastSpeech 2 | FastSpeech2 | P1 | not-reviewed |
| `ms.arch.13.vits` | VITS | Official VITS | P1 | not-reviewed |
| `ms.arch.13.encodec` | EnCodec | Meta AudioCraft | P1 | not-reviewed |
| `ms.arch.13.musicgen` | MusicGen | Meta AudioCraft | P2 | not-reviewed |

## Task queue

See [architecture-13-audio-and-speech-architectures.md](../../../tasks/generated/architecture-13-audio-and-speech-architectures.md) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).
