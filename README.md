# Model Studio

Model Studio contains native, trainable starter models and reusable Lightning data,
training, evaluation, tracking, and export components. Its local architecture
references are provenance and implementation guidance. The native YOLO-style
starter is independently implemented; it does not vendor Ultralytics code.

## Quick start

    uv sync --extra dev
    uv run model-studio-train

Training uses Hydra configuration groups. For example:

    uv run model-studio-train model=vit data=synthetic_classification
    uv run model-studio-train model=yolo data=synthetic_detection
    uv run model-studio-train model=unet data=synthetic_segmentation
    uv run model-studio-train model=denoising_autoencoder data=synthetic_reconstruction
    uv run model-studio-train model=attention_autoencoder data=synthetic_reconstruction
    uv run model-studio-train model=llm data=synthetic_language_modeling

Runs write checkpoints, resolved configuration, metrics, and diagnostics beneath
outputs/. The default tracking URI uses the local SQLite database at
`~/Mlflow/mlflow-local.db`, so starter training works without a server. To track
into the PostgreSQL-backed server:

    ./scripts/mlflow-start.sh
    export MLFLOW_TRACKING_URI=http://127.0.0.1:5000
    uv run model-studio-train model=cnn data=synthetic_classification

See docs/implementation/MODEL_STUDIO_TRAINING_AND_DEPLOYMENT.md for dataset
schemas, MLOps decisions, evaluation semantics, DVC, tuning, and SiMa export.
The SiMa compiler documentation in sima/ is a local documentation snapshot;
compile jobs require the licensed vendor SDK environment.

