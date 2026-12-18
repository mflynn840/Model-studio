# Architecture implementation priority

Priority labels are seed preferences. Delivery order follows shared dependencies and evidence risk.

## Wave A — contracts and reusable foundation

1. Strict architecture descriptor/config schema, registry API, artifact lineage, and evidence-state model.
2. Tensor contracts and modality schemas for RGB/grayscale, tabular, time-series, RF IQ, audio, and graph inputs.
3. Native linear, Conv1D/2D, residual, normalization, activation, pooling, and shape inference blocks.
4. MLP and small CNN classifier vertical slice with deterministic train/evaluate/checkpoint/export tests.
5. DVC/Hydra/MLflow/Lightning lifecycle per `lifecycle/ML_LIFECYCLE_AND_MLOPS.md`.

## Wave B — high-value embedded families

1. Small ResNet and MobileNet-style CNNs; assess Conv-BN folding, depthwise/grouped ops, static shapes, and target latency.
2. Native 1D CNN, residual 1D CNN, TCN, LSTM/GRU, CLDNN, and multi-antenna fusion for RF/time-series.
3. U-Net/FCN segmentation with 2D and 3D variants isolated by memory and operator contracts.
4. Detection heads and SSD/RetinaNet/RT-DETR-style families after preprocessing/decode/NMS contracts are stable.
5. Tiny transformer encoder and ViT patch embedding; sequence-length and attention-memory budget are explicit.

## Wave C — adapter families

Adopt versioned, isolated adapters for established timm, TorchVision, Transformers, TorchSig, MMDetection/MMSegmentation/MMPose, MONAI, PyG, Anomalib, Audio, timeseries, and robotics ecosystems only after source, license, dependency, and model-specific revision review. Favor family adapters over one registry entry per pretrained checkpoint release.

## Wave D — research and specialized stacks

MoE LLMs, Mamba/state-space kernels, complex CNNs, KAN/ODE/SDE, diffusion/generative, point-cloud sparse CUDA stacks, 3D Gaussian splatting, RL policies, scientific ML, and large vision-language models stay isolated until data, dependency, licensing, training-cost, and target value are justified.

## Promotion rule

A P0 label schedules investigation; it does not authorize import of a risky dependency or imply Modalix suitability. Promote a family only after code/weight licensing, train/evaluate repeatability, export parity, target analysis, quantization, compilation, hardware run, performance, and production criteria have passed for the exact variant.
