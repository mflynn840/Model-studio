# MODEL STUDIO - Master Architecture Plan

## Universal Machine Learning Development, Training, Optimization, and Deployment Platform

---

## 1. Mission

Act as a complete machine learning engineering organization responsible for building a production-ready, extensible, self-hosted Model Studio.

The platform must support the complete machine learning development lifecycle:

1. Dataset acquisition
2. Dataset inspection
3. Dataset preparation
4. Dataset versioning
5. Model architecture construction
6. Model initialization
7. Pretraining
8. Supervised training
9. Self-supervised training
10. Fine-tuning
11. Post-training
12. Reinforcement learning
13. Knowledge distillation
14. Hyperparameter optimization
15. Neural architecture search
16. Model surgery
17. Model compression
18. Quantization
19. Model evaluation
20. Model registration
21. Model export
22. Hardware-specific compilation
23. Hardware benchmarking
24. Deployment
25. Monitoring
26. Continuous model improvement

The platform must accommodate computer vision, RFML, digital signal processing, robotics, natural language processing, large language models, audio, time-series, point clouds, sensor fusion, and multimodal machine learning.

Do not build a collection of disconnected training scripts. Build a coherent engineering platform with reusable components, consistent interfaces, validated configurations, reproducible workflows, automated tests, and production deployment capabilities.

The system must operate locally and support air-gapped environments.

---

## 2. Agent Orchestration and Task Decomposition

### 2.1 Engineering Teams

Organize available agents into the following teams:

- Architecture and integration
- Dataset engineering
- Neural network architecture engineering
- Computer vision engineering
- RFML and signal processing
- LLM and transformer engineering
- Training infrastructure
- Model optimization and compression
- Neural architecture search
- Hardware export and compilation
- MLOps and DevOps
- Frontend and visualization
- Testing and quality assurance
- Documentation

Do not assign an entire team responsibility to one agent in one session.

### 2.2 Atomic Task Requirements

Every task must:

- Have one objective
- Normally modify 1–4 related implementation files
- Identify dependencies
- Specify input and output contracts
- Specify expected tests
- Specify acceptance criteria
- Be independently reviewable
- Be independently committable
- Avoid unrelated refactoring
- Fit comfortably within one agent session

If a task is too large, split it again.

For example, do not assign: "Implement transformer architecture library."

Instead assign:

- Implement scaled dot-product attention
- Test attention masking
- Implement multi-head attention
- Implement grouped-query attention
- Implement rotary positional embeddings
- Test rotary positional embeddings
- Implement transformer feed-forward block
- Implement transformer residual block
- Integrate transformer encoder
- Integrate transformer decoder

### 2.3 Persistent Project State

Maintain:

```
docs/plan/
    MASTER_PLAN.md
    MASTER_TASK_CHECKLIST.md
    DEPENDENCY_GRAPH.md
    CURRENT_STATUS.md
    BLOCKERS.md
    KNOWN_ISSUES.md
    MODEL_SUPPORT_MATRIX.md
    MODALITY_SUPPORT_MATRIX.md
    EXPORT_SUPPORT_MATRIX.md
    HARDWARE_SUPPORT_MATRIX.md
    TEST_COVERAGE_MATRIX.md
    ACCEPTANCE_CRITERIA.md
    decisions/
    tasks/
```

Every task must have a machine-readable record:

```yaml
id: TASK-000001
title: Implement component
team: architecture
status: pending
dependencies: []
input_files: []
output_files: []
objective: ""
interface_contract: ""
acceptance_criteria: []
test_commands: []
hardware_required: false
estimated_complexity: small
```

Maintain a dependency-aware task scheduler.

Execute independent tasks in parallel where possible.

After every implementation wave:

1. Collect agent results
2. Review changes
3. Resolve integration conflicts
4. Execute tests
5. Fix regressions
6. Update documentation
7. Update task status
8. Commit verified changes
9. Select the next unblocked tasks

Do not mark incomplete or untested tasks as verified.

---

## 3. Repository Architecture

Use a modular monorepo with clearly defined package boundaries.

```
model-studio/
├── pyproject.toml
├── Makefile
├── README.md
├── CHANGELOG.md
├── configs/
│   ├── models/
│   ├── architectures/
│   ├── blocks/
│   ├── datasets/
│   ├── modalities/
│   ├── tasks/
│   ├── training/
│   ├── optimizers/
│   ├── schedulers/
│   ├── losses/
│   ├── metrics/
│   ├── augmentations/
│   ├── hardware/
│   ├── distributed/
│   ├── experiments/
│   ├── quantization/
│   ├── pruning/
│   ├── distillation/
│   ├── surgery/
│   ├── nas/
│   ├── export/
│   ├── deployment/
│   └── pipelines/
├── src/model_studio/
│   ├── core/
│   ├── config/
│   ├── registry/
│   ├── data/
│   ├── modalities/
│   ├── transforms/
│   ├── architectures/
│   ├── blocks/
│   ├── backbones/
│   ├── necks/
│   ├── heads/
│   ├── models/
│   ├── tasks/
│   ├── losses/
│   ├── metrics/
│   ├── training/
│   ├── distributed/
│   ├── llm/
│   ├── reinforcement/
│   ├── evaluation/
│   ├── optimization/
│   ├── compression/
│   ├── quantization/
│   ├── surgery/
│   ├── distillation/
│   ├── nas/
│   ├── export/
│   ├── compilation/
│   ├── benchmarking/
│   ├── deployment/
│   ├── pipelines/
│   ├── orchestration/
│   ├── mlops/
│   ├── visualization/
│   ├── api/
│   └── cli/
├── studio/
│   ├── frontend/
│   └── backend/
├── workers/
├── workflows/
├── infrastructure/
├── integrations/
├── plugins/
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── numerical/
│   ├── training/
│   ├── export/
│   ├── hardware/
│   ├── regression/
│   └── end_to_end/
├── examples/
├── notebooks/
├── scripts/
├── docs/
└── reports/
```

This structure is a proposed starting point. Adjust it through documented architecture decisions rather than blindly creating empty packages.

---

## 4. Phase 0: Environment and Hardware Discovery

Before implementation, inspect the available development and training environments.

- Discover host operating systems
- Discover Python environments
- Discover installed PyTorch versions
- Discover CUDA versions
- Discover ROCm versions
- Discover NVIDIA GPUs
- Discover AMD GPUs
- Discover available GPU memory
- Discover CPU topology
- Discover NUMA topology
- Discover available RAM
- Discover storage devices
- Discover local model archives
- Discover local dataset archives
- Discover installed Hailo SDK components
- Discover installed SiMa SDK components
- Discover TensorRT installations
- Discover ONNX Runtime execution providers
- Discover TFLite/LiteRT tooling
- Discover llama.cpp tooling
- Discover available Slurm infrastructure
- Discover existing MLflow infrastructure
- Discover existing DVC remotes
- Discover existing Git and CI infrastructure
- Discover existing container runtimes
- Generate hardware capability matrix
- Generate software compatibility matrix
- Generate dependency version lockfiles

Do not assume that CUDA-specific libraries work on AMD GPUs.

Do not assume heterogeneous AMD and NVIDIA devices can participate in one distributed training process.

Support independent hardware-specific workers where mixed-vendor distributed execution is unsupported.

---

## 5. Phase 1: Core Infrastructure

Implement common interfaces before building specialized subsystems.

- Initialize repository
- Configure Python packaging
- Configure development environments
- Configure dependency locking
- Configure Ruff
- Configure formatting
- Configure static type checking
- Configure pytest
- Implement structured logging
- Implement exception hierarchy
- Implement reproducibility utilities
- Implement random seed management
- Implement device discovery
- Implement device selection
- Implement dtype selection
- Implement precision policies
- Implement tensor metadata types
- Implement artifact metadata types
- Implement experiment metadata types
- Implement common result types
- Implement component registry
- Implement plugin discovery
- Implement plugin versioning
- Implement plugin validation
- Implement dependency injection
- Implement filesystem abstraction
- Implement artifact hashing
- Implement configuration hashing
- Implement environment fingerprinting
- Implement deterministic execution options
- Implement offline mode

---

## 6. Phase 2: Hydra Configuration System

Use Hydra, OmegaConf, and strongly validated schemas.

Every meaningful experimental parameter must be configurable without editing source code.

Support configuration groups for:

- Architecture
- Backbone
- Neck
- Head
- Neural network blocks
- Dataset
- Modality
- Task
- Loss
- Metrics
- Optimizer
- Learning rate scheduler
- Training
- Distributed training
- Augmentation
- Hardware
- Precision
- Quantization
- Distillation
- Pruning
- NAS
- Export
- Evaluation
- Deployment

### Implementation tasks

- Implement root configuration schema
- Implement model configuration schema
- Implement architecture configuration schema
- Implement dataset configuration schema
- Implement modality configuration schema
- Implement training configuration schema
- Implement optimizer configuration schema
- Implement scheduler configuration schema
- Implement augmentation configuration schema
- Implement hardware configuration schema
- Implement export configuration schema
- Implement quantization configuration schema
- Implement surgery configuration schema
- Implement NAS configuration schema
- Implement pipeline configuration schema
- Implement configuration composition
- Implement CLI overrides
- Implement schema validation
- Implement unknown-field rejection
- Implement cross-field validation
- Implement resolved configuration export
- Implement configuration versioning
- Implement configuration migrations
- Implement reproducibility manifests
- Implement configuration unit tests

Example conceptual configuration:

```yaml
defaults:
  - model: custom_detector
  - backbone: residual_cnn
  - neck: fpn
  - head: anchor_free_detection
  - dataset: custom_dataset
  - modality: image
  - task: object_detection
  - optimizer: adamw
  - scheduler: cosine
  - training: standard
  - hardware: cuda
  - _self_

experiment:
  name: detector_experiment
  seed: 42

model:
  input_channels: 3
  num_classes: 20

training:
  max_epochs: 100
  batch_size: 32
  precision: 16-mixed

export:
  targets:
    - onnx
    - tensorrt
    - hailo
    - sima
```

Validate actual target compatibility before export.

---

## 7. Phase 3: Dataset Studio

Build a reusable data engineering subsystem.

### 7.1 Supported Modalities

Support:

- RGB images
- Grayscale images
- Multispectral images
- Hyperspectral images
- Thermal images
- Depth maps
- Stereo images
- Video
- Audio
- Speech
- RF IQ samples
- Spectrograms
- Radar
- LiDAR point clouds
- IMU data
- GPS data
- Tabular data
- Time-series
- Text
- Source code
- Tokenized sequences
- Graph data
- Robotics trajectories
- Multimodal synchronized sensor streams

Each modality must define:

- Input representation
- Tensor layout
- Supported data types
- Metadata
- Normalization
- Transformations
- Collation
- Validation
- Visualization
- Export behavior

### 7.2 Dataset Management Tasks

- Implement dataset manifest schema
- Implement dataset registry
- Implement local dataset registration
- Implement Hugging Face dataset integration
- Implement streaming dataset support
- Implement dataset shard discovery
- Implement dataset checksums
- Implement dataset version tracking
- Implement DVC integration
- Implement dataset lineage
- Implement license tracking
- Implement dataset statistics
- Implement missing-value analysis
- Implement class distribution analysis
- Implement duplicate detection
- Implement near-duplicate detection
- Implement train/validation/test splitting
- Implement stratified splitting
- Implement group-aware splitting
- Implement time-aware splitting
- Implement leakage detection
- Implement class imbalance analysis
- Implement weighted sampling
- Implement oversampling
- Implement undersampling
- Implement modality-specific augmentation
- Implement dataset filtering
- Implement dataset transformation pipelines
- Implement dataset caching
- Implement memory-mapped loading
- Implement sharded dataset loading
- Implement deterministic sampling
- Implement dataset integrity reports
- Implement dataset comparison reports
- Implement dataset visualization
- Implement dataset export

### 7.3 Dataset Formats

Implement format adapters as independent plugins.

Support where appropriate:

- COCO
- YOLO
- Pascal VOC
- ImageNet-style folders
- CSV
- JSON
- JSONL
- Parquet
- Arrow
- HDF5
- Zarr
- NumPy
- WebDataset
- Hugging Face datasets
- WAV
- FLAC
- SigMF
- Raw complex IQ
- ROS bag formats
- Point cloud formats
- Safetensors for appropriate tensor datasets

Generate independent parsing, validation, conversion, and testing tasks for each format.

### 7.4 Dataset Annotation

Integrate existing tools rather than recreating complete annotation platforms.

Evaluate:

- CVAT
- Label Studio
- FiftyOne

Support:

- Image classification labels
- Bounding boxes
- Segmentation masks
- Keypoints
- Tracking identifiers
- Audio annotations
- Time-series event annotations
- RF signal time-frequency annotations
- Human review
- Active learning
- Annotation versioning
- Model-assisted annotation

---

## 8. Phase 4: Reusable Neural Network Block Library

Build a comprehensive, composable neural network component library.

Every block must expose:

- Constructor configuration
- Input contract
- Output contract
- Shape inference where possible
- Parameter count
- Supported precision
- Supported export targets
- Unit tests
- Gradient tests
- Numerical validation
- Documentation

Use PyTorch modules as the primary implementation.

Prefer reliable existing implementations when available. Do not unnecessarily reimplement mature optimized kernels.

### 8.1 Convolution Blocks

- Conv1D
- Conv2D
- Conv3D
- Transposed convolution
- Depthwise convolution
- Pointwise convolution
- Depthwise separable convolution
- Grouped convolution
- Dilated convolution
- Causal convolution
- Residual convolution block
- Bottleneck residual block
- Inverted residual block
- MBConv
- Fused MBConv
- Dense connectivity block
- CSP block
- C2f-style block
- Rep-style convolution block
- Spatial pyramid pooling
- Fast spatial pyramid pooling
- Multi-scale convolution block
- Temporal convolution block
- Complex-valued convolution where supported

### 8.2 Attention Blocks

- Scaled dot-product attention
- Multi-head attention
- Multi-query attention
- Grouped-query attention
- Cross-attention
- Causal attention
- Sliding-window attention
- Local attention
- Windowed vision attention
- Channel attention
- Spatial attention
- Squeeze-and-excitation
- CBAM
- Efficient attention variants
- Attention masking utilities
- KV-cache abstraction

Use optimized attention implementations when supported.

Provide portable reference implementations for numerical testing.

### 8.3 Transformer Components

- Token embedding
- Patch embedding
- Learned positional embedding
- Sinusoidal positional embedding
- Rotary positional embedding
- Relative position bias
- Transformer encoder block
- Transformer decoder block
- Encoder-decoder block
- Feed-forward network
- Gated feed-forward network
- SwiGLU
- GEGLU
- Mixture-of-experts routing
- Expert load-balancing loss
- Sparse expert execution
- Transformer output projection
- KV-cache management

### 8.4 Normalization and Activation

- BatchNorm
- LayerNorm
- GroupNorm
- InstanceNorm
- RMSNorm
- ReLU
- ReLU6
- LeakyReLU
- GELU
- SiLU
- HardSwish
- HardSigmoid
- Softmax
- Configurable activation registry
- Hardware-compatible activation substitution

### 8.5 Sequence and Temporal Blocks

- RNN
- GRU
- LSTM
- Bidirectional recurrent block
- Temporal convolution network
- State-space model integration
- Mamba-family integration
- Sequence pooling
- Temporal attention
- Streaming state management

### 8.6 Feature Fusion Blocks

- Concatenation
- Elementwise addition
- Weighted addition
- Gated fusion
- Feature pyramid network
- PAN-style feature aggregation
- BiFPN
- Multi-scale feature fusion
- Cross-modal attention
- Early fusion
- Late fusion
- Intermediate fusion
- Sensor feature alignment
- Missing-modality masking

### 8.7 Generative Model Blocks

- Encoder
- Decoder
- Latent projection
- Variational latent sampling
- Vector quantization
- Diffusion timestep embedding
- Diffusion residual block
- Conditional normalization
- Generator interface
- Discriminator interface
- Denoising scheduler integration

For every listed block, generate separate implementation, shape-test, gradient-test, export-test, and documentation tasks.

---

## 9. Phase 5: Configurable Model Architecture Builder

Create a model construction engine capable of assembling models from registered blocks.

Support:

- Sequential architectures
- Directed acyclic graphs
- Residual connections
- Skip connections
- Multi-branch networks
- Multiple input tensors
- Multiple output tensors
- Shared weights
- Repeated blocks
- Configurable channel widths
- Configurable network depth
- Backbone/neck/head composition
- Nested architecture definitions
- Custom Python modules

Example architecture definition:

```yaml
architecture:
  name: custom_residual_detector

  inputs:
    image:
      shape: [3, 640, 640]

  nodes:
    - id: stem
      block: ConvBNAct
      inputs: [image]
      params:
        out_channels: 32
        kernel_size: 3
        stride: 2

    - id: stage1
      block: ResidualStage
      inputs: [stem]
      params:
        out_channels: 64
        repeats: 3

    - id: stage2
      block: ResidualStage
      inputs: [stage1]
      params:
        out_channels: 128
        repeats: 4

    - id: detection
      block: DetectionHead
      inputs: [stage1, stage2]
      params:
        num_classes: 20

  outputs:
    - detection
```

### Implementation tasks

- Define architecture graph schema
- Define node schema
- Define edge schema
- Define tensor contract schema
- Implement block lookup
- Implement graph parsing
- Implement cycle detection
- Implement topological sorting
- Implement input validation
- Implement output validation
- Implement static shape propagation
- Implement symbolic shape handling
- Implement channel compatibility validation
- Implement repeated block expansion
- Implement shared parameter references
- Implement model construction
- Implement forward execution
- Implement intermediate activation capture
- Implement parameter counting
- Implement MAC/FLOP estimation
- Implement activation memory estimation
- Implement graph visualization
- Implement architecture serialization
- Implement architecture hashing
- Implement architecture comparison
- Implement hardware operator compatibility analysis
- Implement model construction tests

Do not claim theoretical FLOPs accurately predict hardware latency.

---

## 10. Phase 6: Model Family Library

Implement a broad model library using reusable components and trusted upstream implementations.

Avoid duplicating entire mature libraries when integration is sufficient.

### 10.1 Computer Vision Classification

Support representative architectures:

- LeNet
- VGG
- ResNet
- ResNeXt
- DenseNet
- MobileNet
- EfficientNet
- ShuffleNet
- ConvNeXt
- Vision Transformer
- DeiT
- Swin Transformer
- Hardware-efficient CNNs
- Custom configurable CNNs

### 10.2 Object Detection

Support:

- YOLO-family architectures
- SSD
- RetinaNet
- Faster R-CNN
- FCOS
- CenterNet
- DETR
- RT-DETR
- Custom anchor-based detectors
- Custom anchor-free detectors
- Rotated bounding-box detectors
- 1D signal event detectors
- Time-frequency object detectors

Separate reusable components for:

- Backbones
- Feature pyramids
- Detection necks
- Classification heads
- Regression heads
- Anchor generation
- Target assignment
- Bounding-box losses
- Output decoding
- Non-maximum suppression

Verify licensing requirements for each upstream YOLO implementation.

### 10.3 Segmentation

Support:

- U-Net
- U-Net++
- DeepLab
- FCN
- FPN segmentation
- SegFormer
- Mask R-CNN
- YOLO segmentation variants
- Lightweight segmentation architectures
- Semantic segmentation
- Instance segmentation
- Panoptic segmentation

### 10.4 Pose Estimation

Support:

- Heatmap-based keypoint estimation
- Direct keypoint regression
- Top-down pose estimation
- Bottom-up pose estimation
- Lightweight pose estimators
- YOLO pose variants
- HRNet-style models
- Hand pose estimation
- Facial landmarks
- 3D pose estimation where supported

### 10.5 Depth, Tracking, and Motion

Support:

- Monocular depth estimation
- Stereo depth estimation
- Optical flow
- Object tracking
- Re-identification
- Visual odometry model integration
- Multi-object tracking
- Scene flow where applicable

### 10.6 Generative and Reconstruction Models

Support:

- Dense autoencoders
- Convolutional autoencoders
- Denoising autoencoders
- Variational autoencoders
- VQ-VAE
- GANs
- Conditional GANs
- Diffusion models
- Latent diffusion
- Super-resolution
- Image restoration
- Inpainting
- Signal reconstruction

### 10.7 RFML and DSP Models

Support:

- 1D CNN classifiers
- 1D residual CNNs
- Complex-valued neural networks
- IQ sequence transformers
- RF modulation classifiers
- RF signal detectors
- RF emitter fingerprinting
- Signal denoising autoencoders
- Spectrogram classifiers
- Time-frequency object detectors
- Signal anomaly detectors
- Temporal convolutional networks
- Direction-of-arrival estimation models
- Multi-channel RF feature fusion
- RF signal parameter regression
- Learned signal representations

### 10.8 NLP and Language Models

Support:

- Encoder-only transformers
- Decoder-only transformers
- Encoder-decoder transformers
- BERT-style models
- GPT-style models
- T5-style models
- Llama-compatible models
- Qwen-compatible models
- Mixture-of-experts models
- State-space language models
- Embedding models
- Reranking models
- Sequence classification
- Token classification
- Sequence-to-sequence models

### 10.9 Audio Models

Support:

- Audio classification
- Keyword spotting
- Speech recognition
- Speaker embeddings
- Audio event detection
- Audio denoising
- Spectrogram transformers
- Waveform CNNs
- Audio reconstruction

### 10.10 Robotics and Sensor Fusion

Support:

- PointNet-style models
- Point cloud classification
- Point cloud segmentation
- Voxel-based models
- LiDAR detection
- Radar perception
- Camera-LiDAR fusion
- Camera-radar fusion
- IMU sequence models
- Multimodal perception
- Trajectory prediction
- Imitation learning
- Behavior cloning
- Vision-language models
- Vision-language-action model integration

### 10.11 Classical and Specialized ML

Support:

- Linear regression
- Logistic regression
- Random forests
- Gradient boosting
- XGBoost
- LightGBM
- SVM
- kNN
- PCA
- Clustering
- Isolation forests
- Graph neural networks
- Time-series forecasting
- Hybrid classical/neural pipelines

Classical models do not need to use PyTorch Lightning when that is inappropriate.

### Required tasks for every model family

Generate independent tasks for:

- Architecture specification
- Configuration schema
- Model implementation or upstream integration
- Input validation
- Output validation
- Shape tests
- Forward-pass tests
- Backward-pass tests
- Loss integration
- Metrics integration
- Dataset integration
- Training example
- Tiny-dataset overfitting test
- Checkpoint save/load test
- Evaluation example
- Export compatibility tests
- Performance benchmark
- Documentation

Do not claim every architecture supports every hardware target.

---

## 11. Phase 7: Modality-Specific Processing

Create reusable preprocessing, augmentation, and postprocessing pipelines.

### Image Processing

- Image decoding
- Color conversion
- Resizing
- Letterboxing
- Cropping
- Normalization
- Geometric augmentation
- Photometric augmentation
- Mosaic augmentation
- MixUp
- CutMix
- Bounding-box transformations
- Mask transformations
- Keypoint transformations

### RF and Signal Processing

- IQ decoding
- Complex tensor representation
- Windowing
- FFT
- STFT
- Inverse STFT
- Spectrogram generation
- Power spectral density
- Resampling
- Decimation
- Interpolation
- FIR filtering
- IIR filtering
- Frequency translation
- IQ normalization
- AWGN augmentation
- Frequency offset augmentation
- Phase offset augmentation
- Timing offset augmentation
- IQ imbalance augmentation
- Multipath channel simulation
- Fading channel simulation
- SNR-controlled evaluation

### Text Processing

- Text normalization
- Tokenization
- Vocabulary management
- Sequence packing
- Padding
- Attention mask generation
- Causal label masking
- Conversation formatting
- Chat template validation
- Document chunking
- Long-context dataset construction

### Multimodal Processing

- Timestamp synchronization
- Sensor coordinate transformations
- Calibration metadata
- Missing-modality handling
- Multi-input collation
- Variable-length sequence handling
- Point cloud preprocessing
- Audio-video synchronization
- Camera-IMU alignment
- Sensor fusion visualization

Every transformation must preserve labels and metadata correctly.

---

## 12. Phase 8: Unified Training Engine

Use PyTorch Lightning for standard neural network training workflows.

Integrate Hugging Face Transformers, Accelerate, TRL, and specialized distributed frameworks where they are better suited to large language models.

Do not force every training workload into one trainer implementation.

Provide a unified training-job interface above the specialized engines.

### Core Training Tasks

- Define training engine interface
- Define training job schema
- Implement LightningModule base
- Implement LightningDataModule base
- Implement task-specific training modules
- Implement optimizer registry
- Implement scheduler registry
- Implement loss registry
- Implement metric registry
- Implement gradient accumulation
- Implement gradient clipping
- Implement mixed precision
- Implement BF16 support
- Implement FP16 support
- Implement FP32 support
- Implement gradient checkpointing
- Implement exponential moving average
- Implement early stopping
- Implement checkpoint saving
- Implement checkpoint loading
- Implement interrupted-training recovery
- Implement optimizer-state restoration
- Implement scheduler-state restoration
- Implement RNG-state restoration
- Implement training progress logging
- Implement validation scheduling
- Implement custom callbacks
- Implement learning rate monitoring
- Implement gradient norm monitoring
- Implement activation monitoring
- Implement parameter histogram logging
- Implement NaN detection
- Implement out-of-memory diagnostics
- Implement training throughput metrics
- Implement GPU memory monitoring
- Implement CPU bottleneck monitoring
- Implement training profiler integration
- Implement deterministic training tests
- Implement tiny-dataset overfitting tests

### Training Modes

Support:

- Training from scratch
- Transfer learning
- Full fine-tuning
- Frozen backbone training
- Progressive unfreezing
- Multi-task training
- Multi-stage training
- Curriculum learning
- Semi-supervised learning
- Self-supervised learning
- Contrastive learning
- Metric learning
- Continual learning
- Knowledge distillation
- Quantization-aware training
- Adversarial robustness evaluation

---

## 13. Phase 9: Large Language Model Studio

Build a specialized LLM development subsystem.

Support small custom transformers through large pretrained dense and mixture-of-experts models.

### 13.1 Model Loading and Management

- Implement Hugging Face model discovery
- Implement local checkpoint discovery
- Implement Safetensors loading
- Implement sharded checkpoint loading
- Implement model configuration inspection
- Implement tokenizer discovery
- Implement chat template inspection
- Implement parameter count calculation
- Implement memory requirement estimation
- Implement checkpoint integrity checking
- Implement offline model loading
- Implement model revision tracking
- Implement custom architecture registration

### 13.2 Pretraining and Continued Pretraining

- Implement causal language modeling objective
- Implement masked language modeling objective
- Implement dataset tokenization
- Implement tokenized dataset sharding
- Implement sequence packing
- Implement token-budget configuration
- Implement learning rate warmup
- Implement cosine decay
- Implement document boundary handling
- Implement domain mixture sampling
- Implement data curriculum
- Implement validation perplexity
- Implement tokens-per-second monitoring
- Implement checkpoint resumption
- Implement small-model pretraining example
- Implement continued-pretraining workflow

### 13.3 Fine-tuning and Post-training

- Implement supervised fine-tuning
- Implement instruction dataset formatting
- Implement completion-only loss masking
- Implement LoRA
- Implement QLoRA where supported
- Implement DoRA where supported
- Implement adapter checkpointing
- Implement adapter merging
- Implement adapter evaluation
- Implement preference dataset schema
- Implement DPO
- Implement preference optimization alternatives
- Implement reward model training
- Implement PPO integration where appropriate
- Implement GRPO integration where supported
- Implement verifier-based reward functions
- Implement sandboxed code evaluation
- Implement reasoning-task evaluation
- Implement catastrophic forgetting evaluation
- Implement base-versus-fine-tuned comparison

Use maintained upstream implementations for complex post-training algorithms.

### 13.4 LLM Architecture Research

- Implement configurable transformer depth
- Implement configurable hidden size
- Implement configurable attention heads
- Implement configurable KV heads
- Implement configurable feed-forward width
- Implement configurable vocabulary size
- Implement configurable context length
- Implement configurable positional encoding
- Implement dense/MoE architecture selection
- Implement configurable expert counts
- Implement configurable active expert counts
- Implement attention variant selection
- Implement weight tying
- Implement parameter initialization strategies
- Implement architecture memory estimation
- Implement token-level FLOP estimation
- Implement training feasibility estimation

Do not launch large training jobs without estimating memory, storage, and compute requirements.

### 13.5 LLM Evaluation

Integrate suitable evaluation frameworks such as lm-evaluation-harness and other maintained benchmark tooling.

Support:

- Perplexity
- Multiple-choice evaluation
- Coding evaluation
- Mathematical reasoning
- Instruction following
- Long-context retrieval
- Long-context reasoning
- Domain-specific evaluation
- Structured output
- Tool calling
- Retrieval-augmented generation
- Embedding evaluation
- Quantization degradation
- Prefill throughput
- Decode throughput
- Time to first token
- Inter-token latency
- KV-cache memory

Keep training, validation, and final benchmark data separated.

---

## 14. Phase 10: Distributed Training and Compute Scheduling

Support local workstations, multi-GPU servers, and future compute clusters.

### Tasks

- Implement single-GPU training
- Implement CPU training
- Implement CUDA device selection
- Implement ROCm device selection
- Implement distributed data parallel
- Implement FSDP integration
- Implement DeepSpeed integration where compatible
- Implement ZeRO configuration
- Implement CPU offloading where supported
- Implement optimizer offloading where supported
- Implement activation checkpointing
- Implement multi-node launch configuration
- Implement distributed checkpointing
- Implement distributed failure reporting
- Implement communication profiling
- Implement GPU resource estimation
- Implement RAM resource estimation
- Implement storage requirement estimation
- Implement hardware worker registration
- Implement job queue
- Implement GPU reservation
- Implement job priority
- Implement job cancellation
- Implement job resumption
- Implement Slurm integration
- Implement Ray integration for supported workloads
- Implement independent NVIDIA worker pools
- Implement independent AMD worker pools
- Implement CPU worker pools
- Implement resource-aware job scheduling
- Implement hardware compatibility validation
- Implement distributed training smoke tests

Do not introduce Kubernetes unless justified by actual deployment requirements.

---

## 15. Phase 11: Loss Function Library

Implement a task-aware loss registry.

Support:

- Cross entropy
- Binary cross entropy
- Weighted cross entropy
- Focal loss
- Label smoothing
- MSE
- MAE
- Huber loss
- Smooth L1
- IoU loss
- GIoU
- DIoU
- CIoU
- Distribution focal loss
- Dice loss
- Tversky loss
- Contrastive loss
- Triplet loss
- InfoNCE
- Cosine embedding loss
- KL divergence
- Distillation loss
- Perceptual loss
- Reconstruction loss
- Spectral reconstruction loss
- Complex-domain reconstruction loss
- SI-SDR loss
- CTC loss
- Causal language modeling loss
- Masked language modeling loss
- Expert load-balancing loss
- Multi-task weighted loss
- Custom composite losses

For every loss:

- Implement or integrate a trusted reference
- Test numerical correctness
- Test gradients
- Test edge cases
- Test mixed-precision behavior
- Document expected tensor contracts

---

## 16. Phase 12: Model Evaluation and Explainability

Implement a comprehensive evaluation framework.

### Metrics

Support:

- Accuracy
- Balanced accuracy
- Precision
- Recall
- Macro-F1
- Micro-F1
- Weighted F1
- AUROC
- AUPRC
- Confusion matrices
- Calibration error
- Brier score
- Detection mAP
- Detection precision/recall
- Segmentation IoU
- Dice coefficient
- Pose OKS
- PCK
- Tracking metrics
- Depth RMSE
- Absolute relative depth error
- PSNR
- SSIM
- EVM
- SNR improvement
- Detection probability
- False alarm rate
- Performance by SNR
- Perplexity
- Retrieval recall
- MRR
- NDCG
- Word error rate
- Character error rate

### Analysis Tasks

- Implement dataset-wide evaluation
- Implement per-class evaluation
- Implement subgroup evaluation
- Implement slice-based evaluation
- Implement error analysis
- Implement confidence calibration
- Implement threshold optimization
- Implement uncertainty estimation
- Implement out-of-distribution evaluation
- Implement robustness evaluation
- Implement augmentation robustness tests
- Implement Grad-CAM integration
- Implement integrated gradients
- Implement Captum integration
- Implement SHAP integration where appropriate
- Implement activation visualization
- Implement embedding visualization
- Implement PCA visualization
- Implement UMAP visualization
- Implement model comparison reports
- Implement evaluation regression gates

---

## 17. Phase 13: Model Surgery Studio

Build a dedicated model graph inspection and transformation subsystem.

The system must support modifying pretrained and custom architectures without unnecessarily retraining from scratch.

### Inspection Tasks

- Implement module tree inspection
- Implement parameter inspection
- Implement tensor shape inspection
- Implement activation inspection
- Implement torch.fx graph extraction where supported
- Implement torch.export graph extraction where supported
- Implement ONNX graph inspection
- Implement operator inventory
- Implement unsupported operator detection
- Implement layer-level parameter counting
- Implement layer-level FLOP estimation
- Implement layer-level memory estimation

### Surgery Operations

- Replace activation function
- Replace normalization layer
- Replace convolution layer
- Replace linear layer
- Replace attention implementation
- Replace model head
- Replace model backbone
- Insert neural network block
- Remove neural network block
- Freeze selected layers
- Unfreeze selected layers
- Change input channel count
- Change output class count
- Change embedding dimension where feasible
- Resize positional embeddings
- Resize token embeddings
- Reduce channel width
- Reduce layer count
- Remove attention heads where supported
- Remove experts where supported
- Fuse convolution and batch normalization
- Fold constants
- Reparameterize supported training blocks
- Convert supported graph patterns
- Split model into subgraphs
- Extract backbone
- Extract feature layers
- Add auxiliary training heads
- Remove training-only heads
- Insert quantization observers
- Insert LoRA adapters
- Merge LoRA adapters

### Surgery Safety

- Implement pre-surgery checkpoint creation
- Implement transformation dry run
- Implement shape compatibility validation
- Implement weight transfer
- Implement partial weight transfer reporting
- Implement parameter initialization for new layers
- Implement pre/post numerical comparison
- Implement pre/post accuracy comparison
- Implement surgery operation history
- Implement reversible transformation metadata
- Implement rollback
- Implement fine-tuning after surgery
- Implement surgery regression tests

Never assume architecture-changing surgery preserves model behavior.

Every transformation must produce a new versioned model artifact.

---

## 18. Phase 14: Model Compression and Quantization

Implement a general model optimization framework.

### Pruning

- Implement weight magnitude analysis
- Implement unstructured pruning
- Implement structured channel pruning
- Implement filter pruning
- Implement attention-head pruning where supported
- Implement layer pruning
- Implement expert pruning where supported
- Implement iterative pruning
- Implement sensitivity analysis
- Implement sparsity measurement
- Implement pruning recovery fine-tuning
- Implement hardware-aware pruning validation

Do not assume sparse weights improve hardware latency.

### General Neural Network Quantization

- Implement calibration dataset interface
- Implement representative sample selection
- Implement activation range collection
- Implement min-max calibration
- Implement percentile calibration
- Implement supported entropy calibration
- Implement per-tensor quantization
- Implement per-channel quantization
- Implement symmetric quantization
- Implement asymmetric quantization
- Implement post-training quantization
- Implement quantization-aware training
- Implement mixed-precision quantization
- Implement layer sensitivity analysis
- Implement quantization error measurement
- Implement SQNR evaluation
- Implement quantized model evaluation
- Implement quantization recovery training
- Implement hardware-specific quantization recipes

Use current supported PyTorch quantization tooling and vendor-specific quantization APIs.

### LLM Quantization

Integrate appropriate maintained tooling for:

- GGUF
- GPTQ
- AWQ
- Supported FP8 formats
- Supported FP4 formats
- Supported weight-only quantization
- Mixed-bit quantization
- Importance-matrix calibration
- KV-cache quantization

Implementation tasks:

- Implement quantization capability discovery
- Implement calibration corpus registration
- Implement calibration corpus tokenization
- Implement representative domain sampling
- Implement importance matrix generation
- Implement GGUF conversion
- Implement GGUF quantization
- Implement quantization metadata inspection
- Implement supported GPTQ workflow
- Implement supported AWQ workflow
- Implement supported low-precision workflow
- Implement quantization quality benchmarking
- Implement quantization size comparison
- Implement inference speed comparison
- Implement context-length evaluation
- Implement mixed-precision recipe comparison
- Implement quantized artifact registration

Do not assume every quantization algorithm supports every model architecture or GPU vendor.

---

## 19. Phase 15: Knowledge Distillation

Support transferring knowledge from large teacher models to smaller student models.

### Tasks

- Define teacher/student configuration
- Implement teacher checkpoint loading
- Implement student initialization
- Implement frozen teacher execution
- Implement logit distillation
- Implement temperature scaling
- Implement feature distillation
- Implement intermediate layer matching
- Implement attention distillation
- Implement embedding distillation
- Implement detection distillation
- Implement segmentation distillation
- Implement pose distillation
- Implement RFML distillation
- Implement sequence distillation
- Implement LLM response distillation
- Implement teacher-generated dataset caching
- Implement teacher output versioning
- Implement online distillation
- Implement offline distillation
- Implement multi-teacher distillation
- Implement progressive distillation
- Implement distillation quality evaluation
- Implement teacher/student performance comparison
- Implement hardware-targeted student optimization

Ensure teacher-generated data is evaluated for correctness and quality.

---

## 20. Phase 16: Hyperparameter Optimization

Use Optuna as the default optimization framework.

Integrate Ray Tune for distributed trial scheduling when useful.

### Tasks

- Define search-space schema
- Implement categorical parameters
- Implement integer parameters
- Implement continuous parameters
- Implement logarithmic parameters
- Implement conditional parameters
- Implement grid search
- Implement random search
- Implement TPE optimization
- Implement Bayesian optimization integration
- Implement Hyperband
- Implement successive halving
- Implement ASHA integration
- Implement early trial termination
- Implement multi-objective optimization
- Implement trial checkpointing
- Implement trial persistence
- Implement interrupted-study recovery
- Implement resource-aware trial scheduling
- Implement MLflow trial logging
- Implement best-configuration export
- Implement parameter importance analysis
- Implement optimization history visualization
- Implement Pareto frontier visualization
- Implement independent best-trial retraining

Avoid selecting models based on final test-set performance.

---

## 21. Phase 17: Neural Architecture Search

Build a configurable NAS engine capable of searching custom model architectures.

The system must support conventional NAS and hardware-aware NAS.

### 21.1 Search Space Definition

Support searching:

- Number of stages
- Number of layers
- Number of channels
- Kernel sizes
- Strides
- Expansion ratios
- Residual connections
- Convolution types
- Activation functions
- Normalization types
- Attention types
- Attention head counts
- Transformer depth
- Hidden dimensions
- Feed-forward dimensions
- Feature pyramid structure
- Detection head structure
- Input resolution
- Sequence length
- Quantization precision
- Supported hardware operators

### 21.2 Search Algorithms

- Implement architecture encoding
- Implement architecture decoding
- Implement architecture validity checking
- Implement random architecture generation
- Implement random search
- Implement evolutionary search
- Implement mutation operators
- Implement crossover operators
- Implement population management
- Implement tournament selection
- Implement multi-objective evolutionary optimization
- Implement NSGA-II integration
- Implement architecture duplicate detection
- Implement surrogate model interface
- Implement latency prediction surrogate
- Implement accuracy prediction surrogate
- Implement multi-fidelity evaluation
- Implement weight-sharing research interface
- Implement differentiable NAS integration where justified
- Implement search checkpointing
- Implement interrupted-search recovery

Start with random and evolutionary search before implementing complex differentiable or weight-sharing NAS.

### 21.3 Hardware-Aware NAS

- Implement hardware target specification
- Implement operator compatibility constraints
- Implement parameter count constraints
- Implement activation memory constraints
- Implement model size constraints
- Implement FLOP constraints
- Implement measured latency objective
- Implement measured throughput objective
- Implement measured memory objective
- Implement measured energy objective where available
- Implement compiler success constraint
- Implement accuracy constraint
- Implement P99 latency constraint
- Implement hardware benchmark caching
- Implement compiler result caching
- Implement architecture fingerprinting
- Implement hardware benchmark worker
- Implement hardware reservation
- Implement Pareto frontier generation
- Implement final architecture retraining
- Implement final hardware validation

Example objective:

```yaml
nas:
  algorithm: nsga2
  max_trials: 200

  objectives:
    - metric: validation_map
      direction: maximize
    - metric: measured_p99_latency_ms
      direction: minimize
    - metric: artifact_size_mb
      direction: minimize

  constraints:
    compiler_success: true
    max_p99_latency_ms: 20
    max_device_memory_mb: 512

  hardware:
    target: sima_modalix
```

Values are illustrative and must be configurable.

Use a staged search process:

1. Reject invalid architectures
2. Reject unsupported operators
3. Estimate parameter count and memory
4. Train promising candidates at reduced fidelity
5. Compile promising candidates
6. Benchmark candidates on actual hardware
7. Promote Pareto-optimal candidates
8. Retrain finalists fully
9. Recompile finalists
10. Validate final accuracy and hardware performance

Do not spend full training budgets on every randomly generated architecture.

---

## 22. Phase 18: Unified Model Export System

Implement a target-independent export interface.

Every exporter must define:

- Supported source formats
- Supported architectures
- Supported operators
- Supported precision
- Supported input shapes
- Dynamic shape support
- Required dependencies
- Compiler requirements
- Validation procedure
- Artifact metadata
- Known limitations

### Core Export Tasks

- Define export request schema
- Define export result schema
- Define exporter interface
- Implement exporter registry
- Implement export capability discovery
- Implement model evaluation-mode enforcement
- Implement representative input generation
- Implement input/output name handling
- Implement shape specification
- Implement dynamic shape specification
- Implement export dependency checking
- Implement export logging
- Implement export error classification
- Implement export artifact hashing
- Implement export provenance
- Implement export caching
- Implement numerical equivalence testing
- Implement export compatibility reports

### 22.1 PyTorch Export

- Export state dictionaries
- Export Safetensors
- Export torch.export artifacts
- Support TorchScript for compatible legacy workflows
- Integrate ExecuTorch where appropriate
- Validate exported model execution

### 22.2 ONNX Export

- Implement ONNX export
- Implement configurable opset
- Implement input/output naming
- Implement static shapes
- Implement supported dynamic shapes
- Implement ONNX checker
- Implement shape inference
- Implement graph simplification where safe
- Implement constant folding
- Implement external tensor data
- Implement ONNX Runtime validation
- Implement numerical comparison
- Implement ONNX graph visualization
- Implement operator compatibility reports

### 22.3 TensorFlow Lite / LiteRT

- Discover supported conversion paths
- Implement compatible PyTorch-to-LiteRT workflow
- Implement supported intermediate conversion workflows
- Implement FP32 export
- Implement FP16 export
- Implement INT8 export
- Implement representative calibration data
- Implement interpreter validation
- Implement operator compatibility analysis
- Implement supported delegate validation

Do not assume every ONNX model can be converted to TFLite.

### 22.4 TensorRT and Jetson

- Discover TensorRT versions
- Implement ONNX compatibility validation
- Implement engine build configuration
- Implement FP32 engine building
- Implement supported FP16 engine building
- Implement supported INT8 engine building
- Implement optimization profiles
- Implement engine serialization
- Implement engine compatibility metadata
- Implement runtime validation
- Implement Jetson deployment packaging
- Implement hardware benchmarking integration

### 22.5 Hailo

Discover the exact installed Hailo toolchain and supported hardware targets.

- Discover Dataflow Compiler
- Discover HailoRT
- Discover supported Hailo devices
- Discover supported source model formats
- Discover supported operator constraints
- Implement ONNX preparation
- Implement supported graph parsing
- Implement supported intermediate artifact handling
- Implement calibration dataset preparation
- Implement optimization workflow
- Implement quantization workflow
- Implement model script generation where appropriate
- Implement compiler invocation
- Implement HEF artifact registration
- Implement compiler log analysis
- Implement compilation failure classification
- Implement HailoRT smoke tests
- Implement numerical validation
- Implement hardware benchmark integration
- Implement deployment manifest generation

Do not confuse HailoRT execution with the Hailo model compilation process.

### 22.6 SiMa Modalix

Integrate with the separately developed Modalix runtime platform.

- Discover installed SiMa SDK
- Discover supported source formats
- Discover supported compiler interfaces
- Discover supported target devices
- Implement model preparation
- Implement input/output metadata generation
- Implement calibration data preparation
- Implement supported quantization configuration
- Implement compiler invocation
- Implement compiler log collection
- Implement compilation artifact registration
- Implement artifact compatibility validation
- Implement runtime deployment manifest generation
- Implement hardware smoke-test invocation
- Implement hardware benchmark invocation
- Implement hardware accuracy validation
- Implement NAS feedback integration

Do not invent SiMa SDK APIs or compiler flags.

### 22.7 Additional Targets

Implement optional exporters for:

- OpenVINO
- Core ML
- NCNN
- MNN
- Apache TVM
- IREE
- Qualcomm QNN
- AMD-supported inference runtimes
- CMSIS-NN
- TensorFlow Lite Micro
- ONNX Runtime
- GGUF

Prioritize targets based on available hardware and verified use cases.

---

## 23. Phase 19: Hardware-Aware Optimization

Build a unified interface to external runtime benchmarking platforms.

Model Studio must be able to submit a compiled model for benchmarking and receive structured performance results.

### Tasks

- Define hardware benchmark request schema
- Define hardware benchmark result schema
- Implement runtime platform client
- Implement Modalix platform integration
- Implement Hailo benchmark integration
- Implement TensorRT benchmark integration
- Implement ONNX Runtime benchmark integration
- Implement llama.cpp benchmark integration
- Implement CPU benchmark integration
- Implement hardware inventory
- Implement hardware reservation
- Implement benchmark job queue
- Implement benchmark result caching
- Implement hardware environment fingerprinting
- Implement accuracy/latency tradeoff analysis
- Implement accuracy/power tradeoff analysis
- Implement operator bottleneck reporting where available
- Implement hardware compatibility recommendations
- Implement cross-platform model comparison
- Implement NAS feedback loop

Record whether each metric is measured, estimated, or unavailable.

---

## 24. Phase 20: MLOps Infrastructure

Use a coherent, self-hostable MLOps stack.

### 24.1 MLflow

- Configure MLflow tracking server
- Configure persistent metadata storage
- Configure artifact storage
- Implement experiment creation
- Implement run creation
- Implement parameter logging
- Implement metric logging
- Implement artifact logging
- Implement resolved Hydra configuration logging
- Implement Git commit logging
- Implement dataset version logging
- Implement environment logging
- Implement hardware logging
- Implement checkpoint logging
- Implement evaluation report logging
- Implement export artifact logging
- Implement NAS trial logging
- Implement model registration
- Implement model versioning
- Implement model aliases
- Implement model promotion policies
- Implement model lineage
- Implement model rollback

### 24.2 DVC

- Initialize DVC
- Configure local storage remote
- Configure optional S3-compatible remote
- Implement dataset tracking
- Implement model artifact tracking
- Implement calibration corpus tracking
- Implement dataset preparation stages
- Implement training stages
- Implement evaluation stages
- Implement export stages
- Implement pipeline dependency tracking
- Implement reproducible pipeline execution
- Implement artifact integrity verification
- Implement cache management
- Implement offline artifact restoration

Avoid storing multiple physical copies of the same large checkpoint across DVC, MLflow, and the local model registry.

### 24.3 Artifact Storage

Support:

- Local filesystem
- Network-attached storage
- Content-addressed artifact storage
- Optional S3-compatible storage
- Artifact checksums
- Deduplication
- Retention policies
- Storage quotas
- Artifact backups
- Restore verification
- Immutable promoted artifacts

### 24.4 Experiment Reproducibility

Every experiment must capture:

- Git commit
- Dataset version
- Dataset split
- Architecture definition
- Model initialization
- Training configuration
- Optimizer configuration
- Random seeds
- Software versions
- Hardware configuration
- Checkpoint lineage
- Evaluation configuration
- Export configuration
- Benchmark configuration

---

## 25. Phase 21: Workflow and Pipeline Engine

Build a configuration-driven workflow engine for the ML lifecycle.

Use DVC for reproducible artifact-oriented pipelines.

Evaluate Prefect or Dagster for operational job orchestration. Select one rather than implementing multiple competing orchestrators.

### Required Workflow Templates

#### Standard Supervised Training

```
Register dataset
 -> Validate dataset
 -> Prepare dataset
 -> Build model
 -> Train
 -> Evaluate
 -> Register checkpoint
 -> Export
 -> Validate exported model
```

#### Edge AI Optimization

```
Load pretrained model
 -> Evaluate baseline
 -> Inspect operator compatibility
 -> Perform model surgery
 -> Fine-tune
 -> Quantize
 -> Compile
 -> Benchmark hardware
 -> Compare baseline
 -> Promote artifact
```

#### Neural Architecture Search

```
Define search space
 -> Generate candidates
 -> Validate candidates
 -> Train candidates
 -> Compile promising candidates
 -> Benchmark hardware
 -> Select Pareto frontier
 -> Retrain finalists
 -> Evaluate
 -> Register
```

#### LLM Fine-tuning

```
Register base model
 -> Prepare instruction corpus
 -> Tokenize
 -> Fine-tune
 -> Evaluate
 -> Merge adapter if required
 -> Quantize
 -> Export GGUF
 -> Benchmark inference
 -> Register
```

#### Knowledge Distillation

```
Register teacher
 -> Register student
 -> Prepare distillation dataset
 -> Generate teacher outputs
 -> Train student
 -> Evaluate student
 -> Export
 -> Benchmark hardware
```

### Workflow Tasks

- Define workflow schema
- Define workflow stage schema
- Implement dependency validation
- Implement DAG execution
- Implement artifact passing
- Implement stage caching
- Implement stage retry
- Implement workflow cancellation
- Implement workflow resumption
- Implement parallel stage execution
- Implement hardware resource allocation
- Implement workflow progress reporting
- Implement workflow logs
- Implement workflow visualization
- Implement scheduled workflows
- Implement conditional execution
- Implement approval gates
- Implement workflow templates
- Implement workflow versioning
- Implement workflow integration tests

---

## 26. Phase 22: Model Studio Graphical Interface

Build a professional local web application.

Use React and TypeScript for the frontend and FastAPI for the backend, unless an existing repository dictates a different stack.

Use a graph editing library such as React Flow for architecture and workflow visualization.

Do not execute training directly inside the API request process.

Use persistent background workers.

### 26.1 Main Navigation

Provide:

- Dashboard
- Projects
- Datasets
- Architecture Studio
- Model Library
- Training
- Experiments
- Model Surgery
- Quantization
- Distillation
- Hyperparameter Optimization
- Neural Architecture Search
- Evaluation
- Export and Compilation
- Hardware Benchmarks
- Model Registry
- Workflow Studio
- Compute Resources
- Logs
- Settings

### 26.2 Architecture Studio

Build a visual neural network editor.

Support:

- Drag-and-drop blocks
- Searchable block palette
- Architecture graph
- Configurable block parameters
- Tensor shape display
- Input/output ports
- Skip connections
- Residual connections
- Multiple inputs
- Multiple outputs
- Nested modules
- Repeated stages
- Parameter count
- FLOP estimates
- Activation memory estimates
- Hardware compatibility warnings
- Architecture validation
- YAML editing
- YAML import/export
- Python model generation where feasible
- Architecture comparison
- Architecture version history

Generate independent frontend, backend, validation, and testing tasks for every feature.

### 26.3 Dataset Studio

Provide:

- Dataset browser
- Sample viewer
- Class distribution
- Dataset statistics
- Annotation visualization
- Bounding-box visualization
- Segmentation visualization
- Keypoint visualization
- Waveform visualization
- Spectrogram visualization
- Text sample viewer
- Point cloud visualization
- Dataset split inspection
- Duplicate inspection
- Data leakage reports
- Dataset version comparison

### 26.4 Training Dashboard

Provide:

- Active training jobs
- Queued jobs
- Completed jobs
- Failed jobs
- Loss curves
- Validation metrics
- Learning rate
- Gradient norms
- GPU utilization
- GPU memory
- CPU utilization
- Training throughput
- Estimated completion time
- Checkpoint browser
- Pause/cancel controls where supported
- Resume controls
- Experiment comparison

### 26.5 Model Surgery Interface

Provide:

- Module tree
- Model graph
- Layer selection
- Parameter inspection
- Layer replacement
- Layer removal
- Block insertion
- Layer freezing
- Weight transfer preview
- Shape compatibility warnings
- Transformation dry run
- Pre/post comparison
- Transformation history
- Rollback

### 26.6 Optimization Interface

Provide:

- Quantization configuration
- Calibration dataset selection
- Pruning configuration
- Distillation configuration
- Hyperparameter search-space editor
- NAS search-space editor
- Trial table
- Trial status
- Pareto frontier
- Parameter importance
- Architecture comparison
- Hardware benchmark comparison
- Optimized model export

### 26.7 Workflow Studio

Provide:

- Drag-and-drop workflow nodes
- Dataset nodes
- Model construction nodes
- Training nodes
- Evaluation nodes
- Surgery nodes
- Quantization nodes
- Distillation nodes
- Export nodes
- Compilation nodes
- Hardware benchmark nodes
- Model registration nodes
- Conditional branches
- Approval gates
- Workflow validation
- Execution progress
- Retry and resume controls
- YAML import/export

All GUI operations must map to the same validated backend APIs and configuration system used by the CLI.

Do not create a separate, incompatible implementation for GUI workflows.

---

## 27. Phase 23: Unified CLI

Implement a consistent command-line interface.

Desired commands:

```
studio doctor

studio dataset register
studio dataset inspect
studio dataset validate
studio dataset prepare
studio dataset split
studio dataset version

studio block list
studio block inspect

studio model build
studio model inspect
studio model validate
studio model compare
studio model register

studio train
studio train resume
studio train status
studio train cancel

studio evaluate
studio evaluate compare

studio llm pretrain
studio llm finetune
studio llm posttrain
studio llm merge-adapter
studio llm evaluate

studio surgery inspect
studio surgery plan
studio surgery apply
studio surgery rollback

studio prune
studio quantize
studio distill

studio tune start
studio tune resume
studio tune report

studio nas start
studio nas resume
studio nas report
studio nas export-best

studio export
studio export validate
studio compile

studio benchmark
studio benchmark compare

studio workflow validate
studio workflow run
studio workflow resume
studio workflow status

studio hardware list
studio hardware inspect

studio registry list
studio registry promote
studio registry rollback

studio server start
studio worker start
```

Generate independent tasks for every command.

Every command must have:

- Help documentation
- Validated arguments
- Meaningful exit codes
- Human-readable output
- Machine-readable output where appropriate
- Automated tests

---

## 28. Phase 24: API and Job Management

Implement a versioned API.

### Tasks

- Define API schemas
- Implement project endpoints
- Implement dataset endpoints
- Implement architecture endpoints
- Implement block registry endpoints
- Implement model registry endpoints
- Implement training job endpoints
- Implement evaluation job endpoints
- Implement surgery job endpoints
- Implement optimization job endpoints
- Implement NAS job endpoints
- Implement export job endpoints
- Implement compilation job endpoints
- Implement hardware benchmark endpoints
- Implement workflow endpoints
- Implement job cancellation
- Implement job resumption
- Implement job progress events
- Implement live log streaming
- Implement authentication
- Implement project access controls
- Implement request validation
- Implement API versioning
- Implement API documentation
- Implement API integration tests

Use persistent job state.

A frontend restart must not terminate an active training job.

A worker failure must not silently lose the job record.

---

## 29. Phase 25: Monitoring and Observability

Integrate:

- Prometheus
- Grafana
- MLflow
- Structured logs
- PyTorch Profiler
- TensorBoard where useful
- Perfetto-compatible traces

### Tasks

- Implement host resource monitoring
- Implement NVIDIA GPU monitoring
- Implement AMD GPU monitoring
- Implement CPU monitoring
- Implement RAM monitoring
- Implement disk monitoring
- Implement network monitoring
- Implement worker health monitoring
- Implement job queue metrics
- Implement training metrics
- Implement export metrics
- Implement compilation metrics
- Implement benchmark metrics
- Implement failed-job metrics
- Implement storage usage metrics
- Implement Prometheus exporters
- Implement Grafana provisioning
- Implement training infrastructure dashboard
- Implement hardware utilization dashboard
- Implement experiment dashboard
- Implement alert configuration
- Implement log rotation
- Implement telemetry retention
- Implement observability overhead testing

---

## 30. Phase 26: DevOps and CI/CD

Build production-quality, self-hostable infrastructure.

### Tasks

- Configure Git repository conventions
- Configure branch protection
- Configure code review requirements
- Configure Python linting
- Configure static type checking
- Configure frontend linting
- Configure frontend type checking
- Configure unit tests
- Configure integration tests
- Configure numerical tests
- Configure tiny-model training tests
- Configure export smoke tests
- Configure hardware-in-the-loop tests
- Configure dependency scanning
- Configure secret scanning
- Configure container image scanning
- Configure software bill of materials
- Configure reproducible package builds
- Configure CPU development containers
- Configure NVIDIA training containers
- Configure AMD training containers
- Configure isolated vendor SDK environments
- Configure Docker Compose infrastructure
- Configure self-hosted Git runners
- Configure hardware runner reservation
- Configure nightly regression tests
- Configure nightly export tests
- Configure scheduled benchmark tests
- Configure release packaging
- Configure semantic versioning
- Configure changelog generation
- Configure backup procedures
- Configure restore testing
- Configure offline installation bundles

Keep proprietary vendor SDKs isolated and respect their redistribution restrictions.

---

## 31. Phase 27: Testing Strategy

Every subsystem must have independently verifiable tests.

### Model Tests

- Forward-pass correctness
- Backward-pass correctness
- Shape compatibility
- Gradient propagation
- Numerical stability
- Mixed-precision compatibility
- Checkpoint save/load equivalence
- Tiny-dataset overfitting
- Deterministic execution where requested
- Export equivalence

### Data Tests

- Dataset integrity
- Annotation integrity
- Split reproducibility
- Leakage prevention
- Transformation correctness
- Label preservation
- Missing-data handling
- Corrupt sample handling

### Training Tests

- Training smoke tests
- Validation execution
- Checkpoint recovery
- Interrupted-training recovery
- Gradient accumulation
- Distributed training
- Out-of-memory error reporting
- Failed-job recovery

### Optimization Tests

- Surgery correctness
- Pruning behavior
- Quantization degradation
- Distillation correctness
- NAS candidate validity
- Search resumption
- Trial isolation
- Reproducibility

### Export Tests

- Graph validity
- Input/output compatibility
- Numerical equivalence
- Dynamic shape behavior
- Unsupported operator detection
- Artifact integrity
- Compiler compatibility
- Actual hardware execution

### Infrastructure Tests

- API contracts
- Job scheduling
- Resource reservation
- Worker failure recovery
- Database persistence
- Artifact restoration
- Authentication
- Access controls
- Backup recovery

### Frontend Tests

- Component tests
- Form validation
- Architecture graph editing
- Workflow graph editing
- Job submission
- Job cancellation
- Progress updates
- Dataset visualization
- Error reporting
- End-to-end browser tests

Use Playwright for browser-level verification.

Do not claim a frontend feature is complete without testing its interaction with the actual backend.

---

## 32. Phase 28: Reference Projects

Build fully functioning reference projects.

Each reference project must include configuration, dataset preparation, training, evaluation, export, documentation, and automated tests.

### Required Reference Projects

1. Image classification with a custom CNN
2. ResNet image classification
3. Lightweight MobileNet classification
4. YOLO-style object detection
5. Custom anchor-free object detection
6. Semantic segmentation
7. Instance segmentation
8. Human pose estimation
9. Monocular depth estimation
10. Object tracking and re-identification
11. Image denoising autoencoder
12. Image super-resolution
13. RF modulation classification
14. RF signal detection
15. RF denoising autoencoder
16. RF emitter fingerprinting
17. Spectrogram object detection
18. Audio classification
19. Time-series forecasting
20. LiDAR point cloud classification
21. Camera-LiDAR sensor fusion
22. Small transformer pretraining
23. LLM continued pretraining
24. LLM LoRA fine-tuning
25. LLM preference optimization
26. LLM GGUF quantization
27. Teacher/student distillation
28. Hardware-aware CNN architecture search
29. Hardware-aware object detector search
30. End-to-end Hailo deployment
31. End-to-end Modalix deployment
32. End-to-end Jetson TensorRT deployment
33. TFLite/LiteRT deployment
34. Multimodal embedding model
35. Model surgery followed by recovery fine-tuning

Use appropriately sized public datasets or deterministic fixtures for automated tests.

Do not require enormous downloads merely to run the test suite.

---

## 33. Phase 29: Security and Offline Operation

- Implement local authentication
- Implement role-based access controls
- Implement project isolation
- Implement secure artifact path handling
- Implement trusted checkpoint loading
- Prefer Safetensors for untrusted model weights
- Disable arbitrary remote model code by default
- Implement explicit approval for custom code
- Implement isolated evaluation workers
- Implement sandboxed code benchmark execution
- Implement network restrictions
- Implement resource quotas
- Implement disk quotas
- Implement secret management
- Implement audit logging
- Implement dependency verification
- Implement artifact integrity verification
- Implement offline dependency bundles
- Implement offline model registration
- Implement offline dataset registration
- Implement offline training
- Implement offline compilation where licensing permits
- Implement offline documentation
- Implement backup and restore
- Document threat model

No external telemetry or cloud connectivity may be required by default.

---

## 34. Production Acceptance Criteria

### Gate A: Core Functionality

- Configuration composition works
- Component registration works
- Dataset registration works
- Model construction works
- Training jobs execute
- Experiment tracking works
- Artifacts are versioned
- Checkpoints can be restored

### Gate B: Model Correctness

- Model input/output contracts pass
- Forward and backward passes pass
- Tiny-dataset overfitting tests pass
- Task metrics are validated
- Model architecture serialization works
- Exported models meet numerical tolerances

### Gate C: Optimization Correctness

- Baseline metrics are recorded
- Surgery operations are versioned
- Quantization degradation is measured
- Pruning effects are measured
- Distillation quality is measured
- NAS finalists are independently retrained
- Hardware performance is measured where required

### Gate D: Deployment

- Export artifacts are reproducible
- Compiler compatibility is verified
- Actual hardware execution is verified
- Deployment manifests are complete
- Numerical correctness is verified
- Runtime performance is recorded

### Gate E: Infrastructure

- Job state survives frontend restart
- Checkpoints survive worker failure
- Hardware reservations work
- CI/CD passes
- Backup restoration works
- Offline workflows work

### Gate F: User Interface

- Architecture editing works
- Workflow editing works
- Dataset inspection works
- Training submission works
- Progress monitoring works
- Experiment comparison works
- Model export works
- Hardware benchmarking works
- Browser end-to-end tests pass

---

## 35. Implementation Waves

### Wave 1: Foundation

Complete environment discovery, repository infrastructure, configuration, registries, logging, and testing.

### Wave 2: First Complete Vertical Slice

Implement:

- One image dataset
- One reusable CNN
- One Lightning training module
- One evaluation workflow
- MLflow tracking
- DVC versioning
- ONNX export
- ONNX Runtime validation

Prove the complete lifecycle works before expanding architecture coverage.

### Wave 3: Architecture and Modality Library

Implement reusable blocks, model graph construction, computer vision architectures, RFML architectures, and modality-specific data processing.

### Wave 4: Specialized Training

Implement LLM training, transformer architectures, fine-tuning, distributed training, and additional training engines.

### Wave 5: Model Optimization

Implement model surgery, pruning, quantization, distillation, and evaluation.

### Wave 6: Hardware Export

Implement TensorRT, Hailo, Modalix, TFLite/LiteRT, GGUF, and verified additional targets.

### Wave 7: Search and Tuning

Implement hyperparameter optimization, NAS, hardware-aware optimization, and Pareto frontier analysis.

### Wave 8: Workflow Infrastructure

Implement persistent jobs, scheduling, resource allocation, and complete workflow templates.

### Wave 9: Model Studio GUI

Implement the frontend incrementally against verified backend APIs.

### Wave 10: Production Hardening

Complete CI/CD, hardware validation, security, offline operation, reliability, documentation, and reference projects.

---

## 36. Non-Negotiable Engineering Rules

1. Never fabricate SDK APIs
2. Never fabricate training results
3. Never fabricate benchmark results
4. Never report mock hardware execution as real hardware execution
5. Never silently fall back to another hardware target
6. Never introduce placeholder production implementations
7. Never mark incomplete tasks as verified
8. Never claim every model supports every export target
9. Never confuse successful export with numerical correctness
10. Never confuse reduced FLOPs with reduced hardware latency
11. Never assume quantization preserves accuracy
12. Never overwrite original checkpoints during model surgery
13. Never duplicate large artifacts unnecessarily
14. Never train against the final test dataset
15. Never allow untracked configuration changes
16. Never introduce hidden cloud dependencies
17. Never force specialized workloads into unsuitable abstractions
18. Never launch expensive jobs without resource estimation
19. Never bypass applicable model or dataset licenses
20. Never reimplement mature libraries without justification
21. Never create an entire subsystem in one agent task
22. Never create a graphical feature that lacks a functioning backend
23. Never claim production readiness without verification

---

## 37. Immediate Execution Instructions

Begin by inspecting the existing repository and environment.

Then:

1. Create the master architecture document
2. Create the complete task checklist
3. Expand all model-family tasks
4. Expand all reusable-block tasks
5. Expand all modality tasks
6. Expand all export-target tasks
7. Expand all reference-project tasks
8. Expand all CLI tasks
9. Expand all frontend tasks
10. Generate the dependency graph
11. Identify available hardware
12. Identify missing dependencies
13. Identify vendor SDK limitations
14. Establish the first implementation wave
15. Assign independent tasks to available agents
16. Implement and test the first wave
17. Continue through subsequent waves

Expect the fully expanded implementation plan to contain thousands of atomic tasks.

Do not create thousands of meaningless tasks merely to satisfy a numerical target.

Every task must produce a meaningful, testable engineering result.

Do not stop after generating documentation, architecture diagrams, scaffolding, or placeholder files.

The final deliverable must be a working Model Studio capable of developing, training, optimizing, evaluating, exporting, compiling, and benchmarking real machine learning models.

Maintain persistent project state so a fresh coding agent can resume development without access to the original conversation.