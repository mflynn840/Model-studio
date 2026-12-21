# Model Studio training and deployment guide

This guide describes the code that currently exists in this repository. Model
Studio owns dataset preparation, model construction, training, experiment
tracking, evaluation, portable export, and compiler input preparation. The
separate Sima-runtime repository owns Model Browser retrieval, runtime packaging,
device execution, runtime profiling, and device evidence. The handoff is an
ONNX file plus its manifest, preprocessing contract, and compiler output.

The included networks are reproducible starter implementations. Passing a
synthetic-data smoke test means the module can train and its optimizer reduces
the selected training loss on that fixture. It does not mean that a model is
accurate on a production dataset, is equivalent to every upstream architecture,
fits a target's memory budget, or has passed SiMa hardware qualification.

## 1. Install and run

Requirements: Linux or macOS, Python 3.11–3.13, uv, and enough disk for PyTorch,
Ray, DVC, MLflow, and ONNX dependencies. The project currently locks the core
MLOps stack and development tools in pyproject.toml and uv.lock.

    uv sync --extra dev
    uv run pytest

Run the default CNN job:

    uv run model-studio-train

Hydra composes model and data groups. Starter jobs:

    uv run model-studio-train model=cnn data=synthetic_classification
    uv run model-studio-train model=signal_cnn data=sigmf
    uv run model-studio-train model=yolo data=synthetic_detection
    uv run model-studio-train model=yolo data=coco
    uv run model-studio-train model=unet data=synthetic_segmentation
    uv run model-studio-train model=unet data=segmentation
    uv run model-studio-train model=vit data=synthetic_classification
    uv run model-studio-train model=denoising_autoencoder data=synthetic_reconstruction
    uv run model-studio-train model=attention_autoencoder data=synthetic_reconstruction
    uv run model-studio-train model=llm data=synthetic_language_modeling
    uv run model-studio-train model=llm data=text

Override normal Hydra values as needed:

    uv run model-studio-train model=vit training.max_epochs=30 data.batch_size=16
    uv run model-studio-train model=cnn training.accelerator=gpu training.devices=1
    uv run model-studio-train model=cnn training.learning_rate=0.0003 seed=123

Data-loader workers and pinned host memory are explicit data settings. Start
with `data.num_workers=0 data.pin_memory=false`; increase worker count for
storage-bound datasets and enable pinned memory for CUDA runs only after
measuring transfer time and host-memory use.

Each run writes its resolved-config.yaml, metrics.json, checkpoints, and local
diagnostic files beneath outputs/<model>/<date>/<time>. The resolved config,
parameters, training metrics, checkpoint artifacts, confusion matrix, and
prediction examples are also sent to the configured MLflow logger.

## 2. Component map and model contracts

| Model name | Input | Output | Task module | Starter config |
| --- | --- | --- | --- | --- |
| cnn | NCHW image | class logits | ClassificationModule | model/cnn.yaml |
| signal_cnn | B, 2, samples (I/Q) | class logits | ClassificationModule | model/signal_cnn.yaml |
| yolo | NCHW image | B, grid H, grid W, 5 + classes | DetectionModule | model/yolo.yaml |
| unet | NCHW image | B, classes, H, W logits | SegmentationModule | model/unet.yaml |
| vit | fixed-size NCHW image | class logits | ClassificationModule | model/vit.yaml |
| denoising_autoencoder | image tensor in [0,1] | reconstructed image | ReconstructionModule | model/denoising_autoencoder.yaml |
| attention_autoencoder | image tensor in [0,1] | reconstructed image | ReconstructionModule | model/attention_autoencoder.yaml |
| llm | integer token IDs | next-token logits | CausalLanguageModelModule | model/llm.yaml |

The ViT requires the configured square image size and divisibility by patch size.
The denoising autoencoder expects height and width divisible by eight; the
attention autoencoder expects dimensions divisible by four. The ONNX CLI uses
static shapes, so use the exact training/deployment geometry.

Factories live in src/model_studio/models.py. Model constructors return ordinary
torch.nn.Module objects; Lightning is kept in modules.py, so inference and
portable export do not depend on Trainer state. The native detector is a small
single-scale, anchor-free YOLO-style baseline with one object assignment per
grid cell. It is not upstream YOLOv5/8/11 parity. The local Ultralytics source
snapshot is AGPL-licensed and is not copied into the permissively implemented
native detector. Use the upstream adapter only after a separate license review.

Model modules and metrics live in modules.py and metrics.py. Data formats and
LightningDataModules live in data.py. Hydra groups are under configs/model and
configs/data. MLflow visualization artifacts are rendered by callbacks.py.
ONNX export and SiMa compiler calls are isolated in export.py and
sima_compile.py.

## 3. Dataset contracts

### Synthetic fixtures

SyntheticDataModule can produce classification, detection, segmentation,
reconstruction, and language-modeling batches. It exists for gradient checks,
examples, and CI; it is not a replacement for application data. It produces
repeatable learnable shapes using deterministic seeds.

### SigMF radio data

sigmf config expects separate training and validation metadata files plus their
matching data files:

    data/sigmf/train.sigmf-meta
    data/sigmf/train.sigmf-data
    data/sigmf/val.sigmf-meta
    data/sigmf/val.sigmf-data

The reader handles cf32_le, ci16_le, ci8, and cu8. Integer complex captures are
interleaved I/Q and normalized to an approximately unit range. Annotations must
contain core:sample_start, core:sample_count, and core:label (or label). A window
is emitted only when the complete window lies inside its labeled annotation.
Labels are mapped from the sorted training-label vocabulary; a validation label
not present in training fails closed. Batches have shape B, 2, window_samples
and integer labels. Set signal_cnn.kwargs.num_classes to cover every training
label. For production use, audit capture-level and time-aware splits for leakage;
randomly splitting windows from one capture can overstate generalization.

### COCO detection

coco config expects image directories and COCO instances JSON files for train
and validation. Category IDs are mapped to a contiguous zero-based label set in
sorted category-ID order. Boxes are returned as normalized xyxy coordinates,
with one list of boxes and labels per image so empty and variable-length targets
are supported. The YOLO-style starter uses one scale and center-cell assignment.
Adjust image size and class count in both the data and model configs. Preserve
the original category mapping in a dataset manifest for downstream consumers.

### Segmentation

segmentation config expects paired image and mask folders. Each image basename
must exist in the corresponding mask folder. Images are resized bilinearly;
masks are resized with nearest-neighbor interpolation and interpreted as
integer class IDs. Masks must be single-channel or have class IDs in channel
zero. Masks encoded as RGB palettes need an explicit palette-to-index transform
before training; the reader does not infer color semantics.

### Text

text config reads UTF-8 train and validation files. The starter tokenizer maps
UTF-8 bytes to integer IDs with a BOS token and padding ID zero. The tiny native
causal transformer is for pipeline validation and small experiments, not a
production pretrained LLM. For pretrained fine-tuning, add a versioned
Transformers/PEFT adapter and tokenizer assets; the optional llm dependency
group provides those libraries but does not silently download weights.

## 4. Training, fine-tuning, transfer, and distillation

All jobs call build_model, build_datamodule, and build_task_module from train.py,
then run a Lightning Trainer. Checkpoint selection monitors validation loss and
stores the best and last checkpoints. Validation is separate from the test
split; never select models or quantization settings using final test examples.

Fine-tune an existing model checkpoint while freezing its backbone:

    uv run model-studio-train model=cnn data=synthetic_classification \
      training.mode=fine_tune training.checkpoint=/path/to/checkpoint.ckpt \
      training.freeze_backbone=true training.unfreeze_last_n=1

Training modes:

- train: optimize every trainable parameter.
- fine_tune: load the optional checkpoint, freeze the feature network when
  requested, and leave the task head trainable. `unfreeze_last_n` selectively
  enables the final weighted blocks while keeping earlier blocks frozen. Use
  `freeze_backbone=false` to fine-tune all parameters. The helper supports named
  backbone/encoder/transformer stacks.
- distill: load training.teacher_checkpoint into a teacher with the same
  configured architecture, freeze the teacher, and train the configured student
  with task cross-entropy plus temperature-scaled KL divergence. Control the
  balance with training.distillation_alpha and
  training.distillation_temperature.

The current distillation starter expects teacher and student to have matching
input and output dimensions. A teacher from a different architecture needs an
explicit teacher model config and adapter before it can be used.

Ray Tune runs CPU Lightning trials and reports validation loss to ASHA:

    uv run model-studio-tune model=cnn data=synthetic_classification \
      tuning.num_samples=12 training.max_epochs=10

The current tuning entry point explores learning rate and weight decay. Expand
the search space only after establishing a deterministic baseline and recording
the dataset and code revisions.

## 5. Evaluation and diagnostics

All tasks log train/loss and val/loss. Additional task metrics:

- Classification and distillation: accuracy, per-class precision, recall, F1,
  support, and a class-by-class confusion matrix.
- Detection: dense objectness and box losses, AP for each class at IoU 0.5, and
  mean AP@0.5. The confusion matrix includes a background row and column so
  unmatched predictions and missed targets are visible. The current evaluator
  uses greedy IoU matching at threshold 0.5 and 101-point interpolated AP. It
  does not yet compute COCO AP@[.50:.95], class-agnostic NMS, or size buckets.
- Segmentation: pixel accuracy, class IoU, mean IoU, per-class F1, and a
  pixel-level confusion matrix.
- Reconstruction: MSE loss, MAE, peak signal-to-noise ratio, and noisy/output/
  reference image grids.
- Language modeling: next-token cross-entropy, perplexity, token accuracy, and
  a text artifact containing input, target, and predicted tokens.

The MLflow callback logs confusion-matrix images, class metric JSON, and
prediction examples on validation epochs. The class matrix is computed on the
whole validation epoch; image examples are capped at six for image tasks and
one sequence for language modeling. Metrics are unweighted micro totals except
the reported per-class values and mean IoU/mAP, which average supported classes.
Store dataset version, class names, preprocessing, split identity, and metric
thresholds with each run when adapting the templates.

## 6. MLflow and PostgreSQL service

Start scripts keep mutable state outside Git under ~/Mlflow:

    ./scripts/mlflow-start.sh
    ./scripts/mlflow-status.sh
    ./scripts/mlflow-stop.sh

The launcher copies infrastructure/mlflow/compose.yaml to ~/Mlflow, creates a
random PostgreSQL password in a mode-600 .env, stores Docker database state in
~/Mlflow/postgres or user-local database state in ~/Mlflow/pgdata, artifacts in
~/Mlflow/artifacts, logs in ~/Mlflow/mlflow.log,
and a PID in ~/Mlflow/mlflow.pid. PostgreSQL is bound to 127.0.0.1:54329 and
MLflow to 127.0.0.1:5000. The MLflow backend uses PostgreSQL through psycopg;
artifact uploads are proxied through the tracking server into the local
artifact directory. Do not check the generated .env, MLflow artifacts, or
database directory into Git. Set
MLFLOW_TRACKING_URI=http://127.0.0.1:5000 in the training shell to use it.
When Docker is unavailable, install the user-local PostgreSQL binaries once:

    ./scripts/install-local-postgres.sh
    ./scripts/mlflow-start.sh

The installer extracts Ubuntu packages under ~/Mlflow/runtime and does not
modify system packages. The start script prefers an already-running user-local
cluster, otherwise it uses Docker when available or initializes the extracted
local PostgreSQL 16 cluster. Local data is stored in ~/Mlflow/pgdata.

Local training without the service uses a SQLite MLflow tracking URI at
~/Mlflow/mlflow-local.db. PostgreSQL is the recommended shared tracking backend; do not
expose this unauthenticated development server on a public network. Back up the
database and artifact directory together and test a restore before treating it
as durable experiment storage.

## 7. DVC datasets and reproducible stages

Initialize the local DVC remote:

    ./scripts/dvc-init.sh

It creates ~/Mlflow/dvcstore and registers it as the default local remote.
Track private or large dataset folders as DVC data, leaving pointer files in
Git:

    uv run dvc add data/coco
    uv run dvc push
    uv run dvc pull
    uv run dvc repro

dvc.yaml includes a smoke-train stage driven from params.yaml. The DVC remote
is local and machine-specific; configure a shared S3, SSH, or other supported
remote before multiple developers rely on the same dataset identities. Never
commit credentials in .dvc/config or params.yaml.

## 8. ONNX export and SiMa compiler handoff

Export uses a static input shape and checks the ONNX graph and ONNX Runtime
numeric parity:

    uv run model-studio-export --model cnn --checkpoint outputs/.../checkpoints/last.ckpt \
      --output artifacts/cnn.onnx --input-shape 1,3,64,64 \
      --model-kwargs '{"num_classes":3,"in_channels":3,"width":16}'

Every registered model has a static-shape ONNX export and ONNX Runtime parity
test. This proves export fidelity for the tested graph and input shape; it does
not establish support in the SiMa compiler. The compiler wrapper currently
accepts single-input, rank-four image tensors targeting Modalix. Use this
readiness table to keep the verification claims specific:

| Model | ONNX export/parity | Modalix compiler wrapper | Additional path |
| --- | --- | --- | --- |
| cnn | automated test | Model SDK 3.0.0 software execution and MPK compile passed on 32x32 smoke fixture | synthetic untrained weights; production calibration/accuracy still required |
| yolo | automated test | Model SDK 3.0.0 software execution and MPK compile passed on 32x32 smoke fixture | synthetic untrained weights; detector decode/NMS remains application-side |
| unet | automated test | Model SDK 3.0.0 software execution and MPK compile passed on 32x32 smoke fixture | synthetic untrained weights; segmentation postprocessing remains application-side |
| vit | automated test | Model SDK 3.0.0 software execution and MPK compile passed on 32x32 smoke fixture | synthetic untrained weights; production calibration/accuracy still required |
| denoising_autoencoder | automated test | Model SDK 3.0.0 software execution and MPK compile passed on 32x32 smoke fixture | synthetic untrained weights; production calibration/accuracy still required |
| attention_autoencoder | automated test | Model SDK 3.0.0 software execution and MPK compile passed on 32x32 smoke fixture | synthetic untrained weights; production calibration/accuracy still required |
| signal_cnn | automated test | unsupported by current rank-four wrapper | requires a separately qualified 1D signal compiler contract |
| llm | automated test | unsupported by current wrapper | use SiMa's separate LLiMa GenAI toolchain |

The smoke results are tied to the static 32x32 starter exports and compiler
version in their manifests. They establish that these six graph shapes imported,
quantized, executed in SiMa's software path, and produced MPKs. They do not show
that arbitrary checkpoints or data distributions preserve task accuracy, fit
production latency/power budgets, or run on physical hardware. Do not mark a
model ready for Modalix until representative quantized accuracy and the matching
C++ runtime/device path have passed their own gates.

For a reliable handoff, store beside the ONNX file the parity JSON, resolved
model config, checkpoint digest, preprocessing contract, input tensor name,
static input shape, and sample calibration data identity. Calibration samples
must be representative and disjoint from the final evaluation set. The generic
CLI uses random input only when the caller has not provided data; random data is
not suitable for quantization or accuracy qualification.

The optional compiler smoke fixtures use fixed-shape starter exports and
synthetic calibration data. After activating the compiler inside the SDK, run
the smoke script from this repository:

    scripts/sima-compiler-smoke.sh

It attempts each supported rank-four starter and writes MPK archives and
manifests under `/sdk-extensions/model-studio-validation`, which maps to the
user-local `~/Mlflow/sima-model-compiler/extensions/model-studio-validation`
directory. This checks compiler compatibility and software execution only; it
does not qualify quantized accuracy or physical-device performance.

SiMa's supported compiler environment is vendor-managed and is not a pip
dependency of this repository. The install script downloads the pinned compiler
bundle under `~/Mlflow/sima-model-compiler`, installs the matching Palette SDK
3.0.0.1, and offers the local bundle during SDK setup. It requires the vendor CLI,
Docker, and an authenticated SiMa account:

    ./scripts/install-sima-model-compiler.sh

When setup asks, decline DevKit pairing if no board is attached, set the workspace
to this Model Studio repository, set the extension directory to
`~/Mlflow/sima-model-compiler/extensions`, and select the local Model Compiler
bundle. Enter the SDK and activate it:

    sima-cli sdk neat
    activate-model-compiler

For a direct host install, use SiMa's standalone compiler instructions only on a
supported host with all required operating-system packages and administrator
access. Confirm SDK and compiler versions against SiMa's [current compatibility table](https://developer.sima.ai/software/getting-started/compatibility)
before compiling. Inside the activated SDK environment, provide a representative NPZ
array (key defaults to the ONNX input name) and run with the compiler
environment's Python so its AFE packages are imported:

    PYTHONPATH="$PWD/src${PYTHONPATH:+:$PYTHONPATH}" python -m model_studio.sima_compile \
      --onnx artifacts/cnn.onnx \
      --calibration-npz artifacts/calibration.npz --output-dir artifacts/sima/cnn \
      --input-name input --input-shape 1,3,64,64 --target modalix

The wrapper imports ONNX with the Modalix gen2 target, calibrates asymmetric
per-tensor INT8 activations and symmetric per-channel INT8 weights using MSE,
executes the quantized model in the SDK software path, compiles, and writes a
manifest and any MPK archives it finds. The calibration array may be NCHW or
NHWC; compiler calibration is passed as NHWC. Validate preprocessing and
quantized accuracy with representative labeled validation inputs before
promotion. Current wrapper does not automatically normalize/resize images,
choose a tessellation strategy, support multiple ONNX inputs, or certify
device performance. The vendor's ModelSDK flow likewise separates ONNX import,
calibration/quantization, software inference evaluation, and compilation; see
[SiMa's current Model Compiler workflow](https://developer.sima.ai/software/compile-a-model/compile-your-first-model).

Installation of the licensed compiler is machine-local and is not part of
`uv sync`. The SDK image is stored in Docker's local image store; the compiler
extension and compiled artifacts stay outside Git under
`~/Mlflow/sima-model-compiler`. The compiler archive is multi-gigabyte.
Keep the SDK/compiler release, ONNX digest, calibration sample provenance,
quantization parameters, compile manifest, and MPK digest in the experiment or
deployment record.

For board execution and profiling, hand the compiled MPK plus its manifest,
preprocessing contract, model/dataset digests, and compiler release to
Sima-runtime. Follow that repository's runtime-specific setup and evidence
workflow; do not import its private Python modules into Model Studio. Generic
vision ONNX compile is not the LLM path: SiMa GenAI models must use the
vendor's LLiMa toolchain and a dedicated handoff.

## 9. Verification gates and current limitations

Run:

    uv run pytest
    uv run ruff check src/model_studio tests scripts/dvc_train.py
    docker compose -f infrastructure/mlflow/compose.yaml config

Before accepting a training implementation, verify finite forward output,
backpropagation, loss reduction on deterministic synthetic batches, metrics and
diagnostic files, config capture, and checkpoint restore. Before a production
release, additionally test real-data splits, held-out accuracy, calibration
quality, ONNX parity on representative samples, compiler support, quantized
accuracy, end-to-end preprocessing, MPK execution in the simulator, and
performance/power/memory on the exact SiMa device revision.

Known scope boundaries: the native YOLO-style model is a baseline; the tiny LLM
is not a pretrained foundation model; the detector does not implement the full
COCO evaluation suite; segmentation expects integer masks; SigMF annotations
are mapped as categorical labels; generic export uses static shapes; the
PostgreSQL service needs Docker or user-local PostgreSQL binaries; SiMa
compilation requires the licensed toolchain; device validation requires an
available SiMa board.

