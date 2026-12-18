# Model Studio local reference checkout audit

Audit date: 2026-12-18 (workspace date). Scope: local Git metadata, license files, dependency declarations, and model source paths in the six existing `Model-studio/external/` checkouts. No files were changed and no upstream fetch was performed. This is an inventory audit, not a security review, clean-build test, or certification that an architecture reproduces its paper.

## Important workspace preservation note

All six directories are currently untracked by the Model Studio parent repository. Each nested repository also has modified tracked files. In particular, `external/ultralytics` reports 560 modified paths, predominantly documentation; the other five have one to four modified files, including READMEs. These changes must not be reset, staged, moved, or overwritten as part of reference ingestion. Pinning below means the current nested Git `HEAD`; modifications are outside that revision and therefore are not covered by the pin.

| Checkout | `HEAD` | `origin` | Current nested modifications |
|---|---|---|---|
| `external/DinoV3LightningTraining` | `1d6ab55798fcde020578fc89509f98a8d1add7c9` | `https://github.com/marjanstoimchev/DinoV3LightningTraining.git` | 4 (`README.md`, `INSTALL.md`, and two docs) |
| `external/imagen-pytorch` | `192f8b924ba8ebd7b5d2b02422d6b2755e123b1d` | `https://github.com/lucidrains/imagen-pytorch.git` | 1 (`README.md`) |
| `external/pl3dunet` | `ed6163ecdbef03faba41ccdbf79c982e073d95f8` | `https://github.com/brambozz/pl3dunet.git` | 1 (`README.md`) |
| `external/ultralytics` | `9ab16402a18deda4795b7f575cb05d103fe43b03` | `https://github.com/ultralytics/ultralytics.git` | 560 (mainly `docs/`, plus root guidance/readmes and examples) |
| `external/vit-pytorch` | `8fcb2e4d428a2eab369b2e27a064f4411624aa15` | `https://github.com/lucidrains/vit-pytorch.git` | 1 (`README.md`) |
| `external/x-transformers` | `627e5f78acafa5722181535ee268735cf77663cc` | `https://github.com/lucidrains/x-transformers.git` | 2 (`README.md`, `data/README.md`) |

## Per-repository findings

### DINOv3 Lightning training wrapper

- Revision: `1d6ab55798fcde020578fc89509f98a8d1add7c9`; commit subject `Clean up proxy settings in run_sweep_slurm.sh` (2026-02-12).
- Source license: root `LICENSE` is MIT for this wrapper repository. This does **not** establish the license for Meta's upstream DINOv3 implementation, official pretrained weights, or datasets.
- Dependency declarations: `environment.yml` requests Python 3.11 and installs `requirements.txt`; that requirements file is an unusually broad, mostly pinned environment. Notable entries include Lightning/PyTorch Lightning 2.5.5, `timm==1.0.22`, `transformers==4.49.0`, Hydra 1.3.2, torchmetrics 1.6.1, FAISS CPU and CUDA variants, and many unrelated imaging, cloud, notebook, and analysis packages. The README instead describes a PyTorch 2.8.0/CUDA 12.8 base container and a separately supplied FlashAttention wheel. `torch` itself was not found as a requirement in the inspected requirements file, so that container is part of the implicit dependency contract.
- Relevant wrapper files: `src/ssl/models/ssl_learner.py`, `src/classification/models/linear_classifier.py`, `src/classification/learners/classification_learner.py`, `src/training/ssl/train.py`, `src/training/classification/train.py`, `configs/**/config_ssl_*.yaml`.
- Critical provenance gap: `.gitmodules` points to `https://github.com/marjanstoimchev/dinov3.git`, gitlink `0a513d4876aa2dbbb15947dcf5cbfed910a7b7bc`; `git submodule status` begins with `-`, meaning it is not initialized. The README describes the Meta implementation, but this checkout does not contain that source. The wrapper imports `dinov3` modules from the submodule, so it is not self-contained.
- Critical weight-reference mismatch: the README describes a DINOv3 checkpoint but its shown URL points into the `dinov2/dinov2_vits14/` path and uses a DINOv2 filename. Treat that instruction as suspect; do not use it as a verified DINOv3 checkpoint source.
- Pretrained weights: none were found as part of this audit. Their license and redistribution terms remain unverified.
- Use decision: optional Lightning workflow reference only after separately pinning and auditing the actual official DINOv3 source and exact weight artifact. Do not treat this wrapper repository as the architecture's upstream implementation.

### Imagen PyTorch

- Revision: `192f8b924ba8ebd7b5d2b02422d6b2755e123b1d`; commit subject `fix a few autocast warnings, add new technique for cfg` (2024-10-07).
- Source license: root `LICENSE` is MIT. No model weights were included or evaluated; the software license does not settle text encoder, dataset, or checkpoint terms.
- Dependency declaration: `setup.py` `install_requires` lists `accelerate>=0.23.0`, `beartype`, `click`, `datasets`, `einops>=0.7.0`, `ema-pytorch>=0.0.3`, `fsspec`, `kornia`, `numpy`, `packaging`, `pillow`, `pydantic>=2`, `pytorch-warmup`, `sentencepiece`, `torch>=1.6`, `torchvision`, `transformers`, and `tqdm`. This is broad and not a locked runtime.
- Relevant source: `imagen_pytorch/imagen_pytorch.py` (diffusion process, attention/residual blocks, U-Net, cascaded `Imagen`), `imagen_pytorch/elucidated_imagen.py`, `imagen_pytorch/imagen_video.py`, `imagen_pytorch/trainer.py`, `imagen_pytorch/configs.py`.
- Use decision: adapter/reference for a text-conditioned cascaded diffusion model and configurable U-Net building blocks. Isolate dependencies; do not imply that this is Google's production implementation or that its weights are included.

### `pl3dunet`

- Revision: `ed6163ecdbef03faba41ccdbf79c982e073d95f8`; commit subject `Implement training_step()` (2020-03-06).
- Source license: root `LICENSE` is MIT.
- Dependency declaration: no `pyproject.toml`, `setup.py`, or requirements manifest is tracked. README lists `imgaug`, but `unet.py` also imports `torch` and `pytorch_lightning`; source-level imports therefore exceed its documented dependency declaration.
- Relevant source: `unet.py`; synthetic toy-data examples under `experiments/geometric_objects/`.
- Implementation observations: fixed channel schedule, valid (unpadded) 3D convolutions, fixed BCE-with-logits criterion, SGD constants, and a narrow two-argument constructor. The source uses legacy Lightning hook names (`validation_end`, `test_end`) and the example contains no broad compatibility or export layer. Do not infer production readiness or exact paper fidelity from its README claim.
- Use decision: a small 3D U-Net shape/skip-connection reference only; prefer MONAI or nnU-Net for a maintained training adapter after separate upstream/license review.

### Ultralytics

- Revision: `9ab16402a18deda4795b7f575cb05d103fe43b03`; commit subject `Use the benchmark chart placeholder on 11 model and benchmark pages (#27827)` (2026-12-17).
- Source license: root `LICENSE` is GNU AGPL version 3; `pyproject.toml` declares `AGPL-3.0`. Ultralytics advertises a separate commercial license path. This is a material distribution and service-deployment decision: do not copy/import this code into a proprietary Model Studio core unless legal review chooses and documents a compatible path. The source license does not automatically determine model-weight license terms.
- Dependency declaration: `pyproject.toml` has core dependencies on NumPy, OpenCV, Pillow, Requests, PyTorch, TorchVision, psutil, NVIDIA telemetry, THOP, and Ultralytics platform packages. Numerous export, logging, solutions, and backend dependencies are optional extras. Preserve this split rather than installing the `export` aggregate in the core environment.
- Relevant model/source paths: `ultralytics/cfg/models/v5/`, `v8/`, `v9/`, `v10/`, `11/`, `12/`, `ultralytics/nn/tasks.py`, `ultralytics/nn/modules/{conv.py,block.py,head.py}`, `ultralytics/models/yolo/{detect,segment,pose,obb}/`.
- Version-scope caveat: this checkout includes configs for YOLOv5, YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO12, and newer families, but a catalog entry must be matched to an exact config, parser, module implementation, and checkpoint source at the pinned revision. A repo-level existence check does not prove each model's fidelity, exportability, or compatibility.
- Pretrained weights: no weight artifact or weight-specific license was inspected. Every checkpoint needs a separate provenance/license record.
- Use decision: source reading may inform an isolated adapter only after the licensing strategy is resolved. Prefer a clean pinned commit or carefully selected source views, not the locally modified docs tree.

### `vit-pytorch`

- Revision: `8fcb2e4d428a2eab369b2e27a064f4411624aa15`; commit subject `add a TTT wrapper, following the e2e-ttt method (Tandon et al.) - make sure compatible with vggt for robotics, but also for all the rest of the vit variants` (2026-12-15).
- Source license: root `LICENSE` is MIT.
- Dependency declaration: `pyproject.toml` names package version `1.27.1`, requires Python `>=3.8`, and declares `einops>=0.8.2`, `torch>=2.5`, and `torchvision`; optional test deps include pytest and pinned torch/torchvision.
- Relevant sources: `vit_pytorch/vit.py` (patch embedding, token, transformer, classifier), `simple_vit.py`, `mobile_vit.py`, `mae.py`, plus many family-specific modules (`swin.py`, `levit.py`, `max_vit.py`, `cross_vit.py`, etc.). This is a community collection of implementations, not a single canonical official implementation. Each selected module needs its own paper/revision/config/export review.
- Pretrained weights: no weights or weight license checked.
- Use decision: candidate MIT-licensed source reference for selected transformer variants; do not map the entire package to a single “ViT upstream” record.

### `x-transformers`

- Revision: `627e5f78acafa5722181535ee268735cf77663cc`; commit subject `2.35.3` (2026-12-17).
- Source license: root `LICENSE` is MIT.
- Dependency declaration: `pyproject.toml` names version `2.35.3`, requires Python `>=3.9`, and core dependencies `assoc-scan>=0.1.0`, `einx>=0.3.0`, `einops>=0.8.0`, `loguru`, `packaging>=21.0`, `torch>=2.5`, `torch-einops-utils>=0.2.6`. Optional `flash-pack-seq` adds `flash-attn>=2.0`; examples and tests are separately optional.
- Relevant sources: `x_transformers/x_transformers.py` (`Attention`, `FeedForward`, `AttentionLayers`, `Encoder`, `Decoder`, wrappers), `x_transformers/attend.py`, `autoregressive_wrapper.py`, and specialized wrapper modules. It is a configurable/community transformer implementation, not a registry of canonical upstream implementations for BERT, Llama, Qwen, etc.
- Pretrained weights: none included or audited.
- Use decision: optional reusable transformer-block reference, with exact attention modes and export path reviewed per configuration. Avoid taking its full feature surface as the Model Studio core API.

## Registry ingestion conclusions

1. These are six useful local reference checkouts, not the complete architecture inventory. They reside under `external/`, not the requested `references/code/` layout, and no move/copy was performed because the checkouts contain user modifications.
2. Only the repository-level software license was read. Model/checkpoint, dataset, tokenizer, and optional binary licenses are separate review items and remain unverified unless explicitly stated above.
3. Pin repository commits and record clean source provenance before using individual implementation files. The current nested dirty worktrees must be treated as local user changes, not as the pinned reference state.
4. Record architecture-specific source files and configs, rather than mapping every architecture in a multi-model repository to the repo root.
5. These references are not evidence of successful training, ONNX/LiteRT/TensorRT export, Modalix compilation, hardware execution, numerical equivalence, or production qualification.
