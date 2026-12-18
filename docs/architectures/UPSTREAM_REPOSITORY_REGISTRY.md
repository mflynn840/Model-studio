# Upstream repository registry and ingestion policy

## Audit snapshot

The first six rows below are pre-existing checkouts audited at their local Git `HEAD` revisions. Their worktrees are dirty and `external/` is untracked by the parent repository. Curated source snapshots were extracted from clean commit objects; local working-tree edits were not copied. Five additional shared upstreams were pinned and curated independently. The original checkouts remain untouched.

| Local checkout | Pinned commit | Repository license | Role and caveat |
|---|---|---|---|
| `external/DinoV3LightningTraining` | `1d6ab55798fcde020578fc89509f98a8d1add7c9` | MIT for this wrapper | Lightning training workflow reference only. Its DINOv3 submodule is uninitialized, points to a non-Meta fork URL, and README checkpoint URL appears to reference DINOv2. Not canonical DINOv3 source; weights unverified. |
| `external/imagen-pytorch` | `192f8b924ba8ebd7b5d2b02422d6b2755e123b1d` | MIT | Community PyTorch Imagen implementation; broad optional dependency surface; no model weights inspected. |
| `external/pl3dunet` | `ed6163ecdbef03faba41ccdbf79c982e073d95f8` | MIT | Small 3D U-Net shape/skip reference; no dependency manifest; source imports torch and Lightning; legacy hook names and fixed training choices. |
| `external/ultralytics` | `9ab16402a18deda4795b7f575cb05d103fe43b03` | AGPL-3.0 | YOLO family source reading only until licensing is reviewed. Separate commercial path is offered upstream. Worktree has 560 modified paths; curated snapshot comes from clean commit object. Weights are not covered by this code license finding. |
| `external/vit-pytorch` | `8fcb2e4d428a2eab369b2e27a064f4411624aa15` | MIT | Community collection; every selected module needs its own architecture, paper, config, and export review. |
| `external/x-transformers` | `627e5f78acafa5722181535ee268735cf77663cc` | MIT | Reusable configurable transformer blocks, not canonical implementations of every named LLM family. |
| `references/code/timm` | `70962d05fb5ad43aeadf73364f8fd53aae7fad0c` | Apache-2.0 | `pyproject.toml` declares Python >=3.10 and core `torch`, `torchvision`, PyYAML, Hugging Face Hub, and safetensors. Selected model/layer packages cover many image backbones; checkpoint terms are per-model. |
| `references/code/torchvision` | `4174d08e42fb04453a373a1208bb086913347adf` | BSD-3-Clause | Selected `torchvision.models` source. Build metadata requires PyTorch and may build native C++/CUDA/ROCm extensions; custom operators and the wider package are omitted. |
| `references/code/transformers` | `6368664fd8ed7853c222ca878bb3210842a905a2` | Apache-2.0 | Selected BERT, ViT, Llama, Qwen2, Mistral, Gemma, Phi, CLIP, Whisper, and Wav2Vec2 model directories. Upstream setup supports Python 3.11–3.14 at this revision and has extensive optional dependencies; weight/tokenizer terms vary by model. |
| `references/code/torchsig` | `3470b31aca10d32e3344305081b4b1f2461f1eed` | MIT | `pyproject.toml` requires Python >=3.12 and PyTorch, TorchAudio, Lightning, NumPy >=2, SciPy, h5py, OpenCV, Numba and related packages. It is a signal/data/DSP toolkit. |
| `references/code/torchsig-models` | `0c30fc6579e58c01428cb11f724c7412cb9b207e` | MIT | Selected 1-D EfficientNet/XCiT and workflow source; the selected package does not establish an RF foundation encoder. Its dependency list includes `ultralytics>=8.4` (AGPL-3.0); isolate it and review transitive licensing before use. Weights/data rights remain unverified. |

All checkpoint, tokenizer, dataset, and pretrained-weight terms remain separately unverified for these repositories. The repository audit does not constitute a clean build, security review, or paper-fidelity validation. Exact dependency observations and relevant source paths are in the audit summary above and in the committed source snapshots' manifests.

## Pin and inspect process

For every inventory row:

1. Resolve an exact repository and architecture-specific source paths; “official” or a package name is not a URL.
2. Verify the repository exists and fetch the full commit/release ref. Store repository URL, revision, retrieval date, source paths, and hashes.
3. Read root license and relevant file headers. Record SPDX expression, exceptions, attribution, obligations, and whether code can be redistributed. Legal review decides ambiguous commercial compatibility.
4. Follow the exact checkpoint URL/model card. Record checkpoint digest and terms separately from source code, dataset rights, tokenizer vocabulary, and trademarks. Do not redistribute weights merely because code is MIT/Apache.
5. Inspect model builder, block definitions, config parser, forward path, training code, exporter, postprocessing, and dependencies at the pinned revision. Identify optional/native requirements and Python/CUDA/ABI limits.
6. Curate only the files needed to understand or reproduce the selected implementation. Include full applicable license notices and upstream citations. Do not copy a complete repository into the core package.
7. Add a compatibility report and task evidence. Keep `source review`, training, export, compilation, numerical, device, performance, and production statuses independent.

## Dependency isolation

The core environment must not import every library in the inventory. Each adapter declares an optional dependency group or isolated OCI/venv worker with a lock, Python and platform constraints, native compiler/runtime requirements, and license inventory. Model Studio launches workers by capability metadata and exchanges content-addressed artifacts and versioned manifests.

Recommended groups include `vision`, `detection`, `segmentation`, `rfml`, `audio`, `llm`, `graph`, `pointcloud`, `timeseries`, `generative`, `robotics`, `medical`, `nas`, `onnx`, `litert`, `tensorrt`, `hailo`, and `sima`. Names remain proposals until lock and build evidence exists.

## Reference code tree

`references/code/` contains selected clean-commit snapshots and their licenses. It is a reading corpus, not a runtime dependency. AGPL code is physically isolated under `references/code/agpl/`; it must not enter a proprietary package without an approved licensing path. The six full dirty checkouts under `external/` are preserved as workspace data and should not be staged wholesale.
