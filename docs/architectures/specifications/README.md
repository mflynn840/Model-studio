# Architecture family specifications

The registry includes 568 individual architecture rows. Architecture-specific specs are completed as evidence tasks are reviewed; a family document does not fill in unknown variant details. The authoritative work items are in [`docs/tasks/domains/architecture_registry.jsonl`](../../tasks/domains/architecture_registry.jsonl).

Detailed shared/native contracts already written:

- [Foundational native models](FOUNDATIONAL_NATIVE_MODELS.md): linear/MLP, convolution, RNN/LSTM/GRU, TCN, complex-valued operations, training/checkpoint, and export boundaries.
- [Embedded vision backbones](EMBEDDED_VISION_BACKBONES.md): image input, residual/depthwise/inverted residual, embedded search, optimization, export and target evidence.
- [Dense prediction and detection](DENSE_PREDICTION_AND_DETECTION.md): box/label/output contracts, decode/NMS, segmentation, pose, depth, stereo and optical flow.
- [RFML and signal processing](RFML_AND_SIGNAL_PROCESSING.md): raw IQ and spectrogram contracts, DSP graph, RF training/evaluation, streaming, and deployment checks.

For every row, record the precise module/revision and operations, tensor contract, config schema, tasks/modalities, training/data recipe, loss/metrics, checkpoint mapping, surgery/pruning, quantization/distillation/NAS, ONNX/LiteRT/TensorRT/Hailo/Modalix status, failure modes, numerical/gradient/performance tests, and acceptance evidence. Exact variants and dimension constraints must come from inspected code/paper, not generated assumptions.

Shared family topics are specified in [the reusable block catalog](../REUSABLE_BLOCK_CATALOG.md), [modality matrix](../MODALITY_SUPPORT_MATRIX.md), and [target matrix](../TARGET_COMPATIBILITY_MATRIX.md). An entry remains `not-reviewed` until its source is pinned and inspected.
