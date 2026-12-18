# Research paper cache

The local cache currently contains 17 foundational PDFs downloaded from arXiv's public PDF endpoints. The [manifest](manifest.json) records titles, arXiv IDs, source URLs, local paths, and SHA-256 hashes. These papers cover selected foundational architectures and representative P0/P1 methods; they do **not** cover the 568-entry architecture inventory.

Not all research papers are hosted by arXiv, and a catalog entry may have multiple papers or no single defining paper. Complete paper acquisition depends on first verifying each architecture's source and primary citation. arXiv hosting does not mean every paper has the same redistribution license; review each paper's rights metadata before republishing these files.

| Local PDF | Paper | Architectural scope |
|---|---|---|
| [unet-biomedical-segmentation-1505.04597](unet-biomedical-segmentation-1505.04597.pdf) · [arXiv record](https://arxiv.org/abs/1505.04597) | U-Net: Convolutional Networks for Biomedical Image Segmentation | U-Net |
| [3d-unet-volumetric-segmentation-1606.06650](3d-unet-volumetric-segmentation-1606.06650.pdf) · [arXiv record](https://arxiv.org/abs/1606.06650) | 3D U-Net: Learning Dense Volumetric Segmentation from Sparse Annotation | 3D U-Net |
| [resnet-deep-residual-learning-1512.03385](resnet-deep-residual-learning-1512.03385.pdf) · [arXiv record](https://arxiv.org/abs/1512.03385) | Deep Residual Learning for Image Recognition | ResNet |
| [mobilenetv2-inverted-residuals-1801.04381](mobilenetv2-inverted-residuals-1801.04381.pdf) · [arXiv record](https://arxiv.org/abs/1801.04381) | MobileNetV2: Inverted Residuals and Linear Bottlenecks | MobileNetV2, SSDLite |
| [rf-signal-classification-torchsig-2207.09918](rf-signal-classification-torchsig-2207.09918.pdf) · [arXiv record](https://arxiv.org/abs/2207.09918) | Large Scale Radio Frequency Signal Classification | RFML/TorchSig data and evaluation context; not a universal architecture definition |
| [efficientnet-compound-scaling-1905.11946](efficientnet-compound-scaling-1905.11946.pdf) · [arXiv record](https://arxiv.org/abs/1905.11946) | EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks | EfficientNet and compound scaling |
| [vision-transformer-image-recognition-2010.11929](vision-transformer-image-recognition-2010.11929.pdf) · [arXiv record](https://arxiv.org/abs/2010.11929) | An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale | ViT |
| [swin-transformer-shifted-windows-2103.14030](swin-transformer-shifted-windows-2103.14030.pdf) · [arXiv record](https://arxiv.org/abs/2103.14030) | Swin Transformer: Hierarchical Vision Transformer using Shifted Windows | Swin Transformer V1 |
| [swin-transformer-v2-scaling-resolution-2111.09883](swin-transformer-v2-scaling-resolution-2111.09883.pdf) · [arXiv record](https://arxiv.org/abs/2111.09883) | Swin Transformer V2: Scaling Up Capacity and Resolution | Swin Transformer V2 |
| [detr-end-to-end-object-detection-2005.12872](detr-end-to-end-object-detection-2005.12872.pdf) · [arXiv record](https://arxiv.org/abs/2005.12872) | End-to-End Object Detection with Transformers | DETR |
| [yolox-object-detection-2107.08430](yolox-object-detection-2107.08430.pdf) · [arXiv record](https://arxiv.org/abs/2107.08430) | YOLOX: Exceeding YOLO Series in 2021 | YOLOX |
| [dino-self-supervised-vision-transformers-2104.14294](dino-self-supervised-vision-transformers-2104.14294.pdf) · [arXiv record](https://arxiv.org/abs/2104.14294) | Emerging Properties in Self-Supervised Vision Transformers | DINO self-supervised method |
| [imagen-text-to-image-diffusion-2205.11487](imagen-text-to-image-diffusion-2205.11487.pdf) · [arXiv record](https://arxiv.org/abs/2205.11487) | Photorealistic Text-to-Image Diffusion Models with Deep Language Understanding | Imagen |
| [dinov2-visual-features-2304.07193](dinov2-visual-features-2304.07193.pdf) · [arXiv record](https://arxiv.org/abs/2304.07193) | DINOv2: Learning Robust Visual Features without Supervision | DINOv2 |
| [mamba-selective-state-spaces-2312.00752](mamba-selective-state-spaces-2312.00752.pdf) · [arXiv record](https://arxiv.org/abs/2312.00752) | Mamba: Linear-Time Sequence Modeling with Selective State Spaces | Mamba |
| [mamba-2-structured-state-space-duality-2405.21060](mamba-2-structured-state-space-duality-2405.21060.pdf) · [arXiv record](https://arxiv.org/abs/2405.21060) | Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality | Mamba-2 / SSD |
| [dinov3-visual-features-2508.10104](dinov3-visual-features-2508.10104.pdf) · [arXiv record](https://arxiv.org/abs/2508.10104) | DINOv3 | DINOv3 |

SHA-256 integrity values are in `manifest.json` and `SHA256SUMS`; run `sha256sum -c SHA256SUMS` from this directory. Do not use paper content as a substitute for inspecting the pinned implementation or checkpoint terms.
