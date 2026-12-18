# Technology stack and dependency policy

| Concern | Default decision | Boundary |
|---|---|---|
| Model API | PyTorch `nn.Module` | Architecture modules must not require Lightning at inference |
| Training orchestration | PyTorch Lightning by default | Specialized backends implement shared run/artifact event contract |
| Configuration | Hydra composition + strict typed schema | Resolve/freeze/hash before scheduling |
| Dataset/artifact versioning | DVC content addressing with local/offline option | Git stores manifests/small metadata only |
| Experiment tracking | MLflow | Tracking is not sole artifact authority |
| Portable graph | ONNX baseline | Exporter and independent execution are separate evidence |
| Optional edge formats/toolchains | LiteRT, TensorRT, Hailo SDK, SiMa SDK | Optional workers; discovered capabilities and license access required |
| UI/API | Existing directories are empty; framework choice deferred | Select only after package/API and user requirements are established |

Pin Python, OS, framework, CUDA/ROCm, compiler, and native library compatibility per worker. Lock optional extras independently. Produce an SBOM and license inventory per worker image. Avoid dependency groups with unbounded transitive extras; split optional exporters from training and model-specific integration.
