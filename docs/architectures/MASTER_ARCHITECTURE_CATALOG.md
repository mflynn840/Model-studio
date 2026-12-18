# Master Architecture Catalog

The supplied inventory seeds **568 entries** across 24 families. It is a scope inventory, not an implementation or compatibility claim. Registry records are the canonical machine-readable index.

## Status semantics

`not-reviewed` means the source has not been inspected at the pinned revision. `not-verified` means no valid execution evidence is recorded. Compilation, host execution, physical hardware execution, performance, and production qualification are independent gates.

## Foundational neural network architectures

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.01.linear-network` | Linear network | PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.01.multilayer-perceptron-mlp` | Multilayer perceptron (MLP) | PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.01.residual-mlp` | Residual MLP | timm | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.01.fully-convolutional-network` | Fully convolutional network | TorchVision | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.01.1d-cnn` | 1D CNN | PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.01.2d-cnn` | 2D CNN | PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.01.3d-cnn` | 3D CNN | TorchVision | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.01.recurrent-neural-network` | Recurrent neural network | PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.01.lstm` | LSTM | PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.01.bidirectional-lstm` | Bidirectional LSTM | PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.01.gru` | GRU | PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.01.temporal-convolutional-network` | Temporal convolutional network | TCN | P0 | native-pytorch | not-reviewed |
| `ms.arch.01.complex-valued-neural-network` | Complex-valued neural network | complexPyTorch | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.01.kolmogorov-arnold-network` | Kolmogorov-Arnold network | pykan | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.01.neural-ordinary-differential-equation` | Neural ordinary differential equation | torchdiffeq | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.01.spiking-neural-network` | Spiking neural network | snnTorch | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.01.liquid-neural-network` | Liquid neural network | ncps | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.01.mixture-of-experts` | Mixture of experts | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.01.capsule-network` | Capsule network | CapsNet-PyTorch | P3 | research-isolation-until-reviewed | not-reviewed |

## CNN backbones and image classification

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.02.lenet-5` | LeNet-5 | PyTorch Examples | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.02.alexnet` | AlexNet | TorchVision | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.vgg-11-13-16-19` | VGG 11/13/16/19 | TorchVision | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.resnet-18-34-50-101-152` | ResNet 18/34/50/101/152 | TorchVision | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.wide-resnet` | Wide ResNet | timm | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.resnext` | ResNeXt | timm | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.res2net` | Res2Net | timm | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.resnest` | ResNeSt | timm | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.se-resnet` | SE-ResNet | timm | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.densenet` | DenseNet | TorchVision | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.googlenet` | GoogLeNet | TorchVision | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.inception-v3-v4` | Inception V3/V4 | timm | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.inception-resnet` | Inception-ResNet | timm | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.xception` | Xception | timm | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.squeezenet` | SqueezeNet | TorchVision | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.shufflenet-v1-v2` | ShuffleNet V1/V2 | TorchVision (V2) | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.mobilenet-v1-v2-v3-v4` | MobileNet V1/V2/V3/V4 | timm | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.efficientnet-b0-b7` | EfficientNet B0–B7 | timm | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.efficientnet-v2` | EfficientNet V2 | timm | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.efficientnet-lite` | EfficientNet-Lite | timm | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.efficientnet-edgetpu` | EfficientNet-EdgeTPU | timm | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.mixnet` | MixNet | timm | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.mnasnet` | MnasNet | TorchVision | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.regnetx-regnety` | RegNetX/RegNetY | timm | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.convnext-v1-v2` | ConvNeXt V1/V2 | timm | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.cspnet` | CSPNet | timm | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.darknet-19-53` | Darknet-19/53 | timm | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.hrnet` | HRNet | timm | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.dpn` | DPN | timm | P2 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.nfnet` | NFNet | timm | P2 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.repvgg` | RepVGG | Official RepVGG | P0 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.02.repvit` | RepViT | Official RepViT | P0 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.02.mobileone` | MobileOne | Apple MobileOne | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.02.fastvit` | FastViT | Apple FastViT | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.02.ghostnet` | GhostNet | Huawei Efficient AI | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.02.ghostnet-v2` | GhostNet V2 | Huawei Efficient AI | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.02.pp-lcnet` | PP-LCNet | timm | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.02.efficientformer` | EfficientFormer | Official EfficientFormer | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.02.edgenext` | EdgeNeXt | Official EdgeNeXt | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.02.starnet` | StarNet | Rewrite the Stars | P1 | research-isolation-until-reviewed | not-reviewed |

## Vision transformers and hybrid backbones

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.03.vision-transformer-vit` | Vision Transformer (ViT) | timm | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.03.deit` | DeiT | Official DeiT | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.03.swin-transformer-v1-v2` | Swin Transformer V1/V2 | Official Swin | P0 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.03.pyramid-vision-transformer-v1-v2` | Pyramid Vision Transformer V1/V2 | Official PVT | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.03.mobilevit-v1-v2` | MobileViT V1/V2 | Apple CVNets | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.03.levit` | LeViT | Official LeViT | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.03.maxvit` | MaxViT | timm | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.03.coatnet` | CoAtNet | timm | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.03.crossvit` | CrossViT | timm | P2 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.03.twins-transformer` | Twins Transformer | timm | P2 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.03.cait` | CaiT | timm | P2 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.03.beit` | BEiT | Microsoft UniLM | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.03.masked-autoencoder-mae` | Masked Autoencoder (MAE) | Official MAE | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.03.dino` | DINO | Official DINO | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.03.dinov2` | DINOv2 | Official DINOv2 | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.03.dinov3` | DINOv3 | Official DINOv3 | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.03.poolformer` | PoolFormer | Official PoolFormer | P2 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.03.metaformer` | MetaFormer | timm | P2 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.03.mlp-mixer` | MLP-Mixer | timm | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.03.gmlp` | gMLP | timm | P2 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.03.vision-mamba` | Vision Mamba | Official Vim | P2 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.03.vmamba` | VMamba | Official VMamba | P2 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.03.mambavision` | MambaVision | NVIDIA MambaVision | P2 | upstream-adapter-candidate | not-reviewed |

## Object detection

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.04.yolov1` | YOLOv1 | MMYOLO as a framework for native implementation | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.04.yolov2` | YOLOv2 | PyTorch-YOLOv2 | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.04.yolov3` | YOLOv3 | PyTorch-YOLOv3 | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.04.yolov4` | YOLOv4 | PyTorch-YOLOv4 | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.04.yolov5` | YOLOv5 | Ultralytics YOLOv5 | P0 | isolated-upstream-adapter-license-review-required | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.04.yolov6` | YOLOv6 | Meituan YOLOv6 | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.04.yolov7` | YOLOv7 | Official YOLOv7 | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.04.yolov8` | YOLOv8 | Ultralytics | P0 | isolated-upstream-adapter-license-review-required | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.04.yolov9` | YOLOv9 | Official YOLOv9 | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.04.yolov10` | YOLOv10 | Official YOLOv10 | P0 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.04.yolo11` | YOLO11 | Ultralytics | P0 | isolated-upstream-adapter-license-review-required | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.04.yolov12` | YOLOv12 | Official YOLOv12 | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.04.yolox` | YOLOX | Megvii YOLOX | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.04.yolo-nas` | YOLO-NAS | SuperGradients | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.04.yolo-world` | YOLO-World | Official YOLO-World | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.04.custom-1d-yolo` | Custom 1D YOLO | Native implementation using PyTorch and YOLO head references | P0 | native-pytorch | not-reviewed |
| `ms.arch.04.spectrogram-yolo` | Spectrogram YOLO | TorchSig with detection backends | P0 | specialized-framework | not-reviewed |
| `ms.arch.04.ssd` | SSD | TorchVision | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.04.ssdlite` | SSDLite | TorchVision | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.04.faster-r-cnn` | Faster R-CNN | MMDetection | P1 | specialized-framework | not-reviewed |
| `ms.arch.04.mask-r-cnn` | Mask R-CNN | Detectron2 | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.04.cascade-r-cnn` | Cascade R-CNN | MMDetection | P1 | specialized-framework | not-reviewed |
| `ms.arch.04.retinanet` | RetinaNet | TorchVision | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.04.fcos` | FCOS | MMDetection | P0 | specialized-framework | not-reviewed |
| `ms.arch.04.centernet` | CenterNet | Official CenterNet | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.04.cornernet` | CornerNet | Official CornerNet | P2 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.04.efficientdet` | EfficientDet | EfficientDet PyTorch | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.04.nanodet` | NanoDet | Official NanoDet | P0 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.04.rtmdet` | RTMDet | MMDetection | P0 | specialized-framework | not-reviewed |
| `ms.arch.04.detr` | DETR | Official DETR | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.04.deformable-detr` | Deformable DETR | Official Deformable DETR | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.04.dab-detr` | DAB-DETR | Official DAB-DETR | P2 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.04.dino-detector` | DINO Detector | Official DINO | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.04.rt-detr` | RT-DETR | Official RT-DETR | P0 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.04.rt-detrv2` | RT-DETRv2 | Official RT-DETR | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.04.grounding-dino` | Grounding DINO | Official Grounding DINO | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.04.owl-vit` | OWL-ViT | Transformers | P2 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.04.rotated-object-detectors` | Rotated object detectors | MMRotate | P1 | specialized-framework | not-reviewed |

## Image segmentation

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.05.fcn` | FCN | TorchVision | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.05.u-net` | U-Net | Segmentation Models PyTorch | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.05.u-net-plus-plus` | U-Net++ | Segmentation Models PyTorch | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.05.attention-u-net` | Attention U-Net | MONAI | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.05.3d-u-net` | 3D U-Net | MONAI | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.05.nnu-net` | nnU-Net | Official nnU-Net | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.05.deeplabv3` | DeepLabV3 | TorchVision | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.05.deeplabv3-plus` | DeepLabV3+ | MMSegmentation | P0 | specialized-framework | not-reviewed |
| `ms.arch.05.pspnet` | PSPNet | MMSegmentation | P1 | specialized-framework | not-reviewed |
| `ms.arch.05.fpn-segmentation` | FPN segmentation | Segmentation Models PyTorch | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.05.segformer` | SegFormer | MMSegmentation | P0 | specialized-framework | not-reviewed |
| `ms.arch.05.segnext` | SegNeXt | MMSegmentation | P1 | specialized-framework | not-reviewed |
| `ms.arch.05.bisenet-v1-v2` | BiSeNet V1/V2 | MMSegmentation | P0 | specialized-framework | not-reviewed |
| `ms.arch.05.fast-scnn` | Fast-SCNN | MMSegmentation | P0 | specialized-framework | not-reviewed |
| `ms.arch.05.ddrnet` | DDRNet | MMSegmentation | P0 | specialized-framework | not-reviewed |
| `ms.arch.05.pidnet` | PIDNet | Official PIDNet | P0 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.05.maskformer` | MaskFormer | Official MaskFormer | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.05.mask2former` | Mask2Former | Official Mask2Former | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.05.mask-dino` | Mask DINO | Official Mask DINO | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.05.segment-anything` | Segment Anything | Official SAM | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.05.sam-2` | SAM 2 | Official SAM 2 | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.05.mobilesam` | MobileSAM | Official MobileSAM | P0 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.05.efficientsam` | EfficientSAM | Official EfficientSAM | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.05.fastsam` | FastSAM | Official FastSAM | P1 | research-isolation-until-reviewed | not-reviewed |

## Pose estimation

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.06.simplebaseline` | SimpleBaseline | MMPose | P0 | specialized-framework | not-reviewed |
| `ms.arch.06.hrnet-pose` | HRNet Pose | MMPose | P0 | specialized-framework | not-reviewed |
| `ms.arch.06.higherhrnet` | HigherHRNet | MMPose | P1 | specialized-framework | not-reviewed |
| `ms.arch.06.openpose` | OpenPose | PyTorch OpenPose | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.06.lightweight-openpose` | Lightweight OpenPose | Lightweight Human Pose | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.06.rtmpose` | RTMPose | MMPose | P0 | specialized-framework | not-reviewed |
| `ms.arch.06.rtmo` | RTMO | MMPose | P0 | specialized-framework | not-reviewed |
| `ms.arch.06.vitpose` | ViTPose | Official ViTPose | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.06.yolo-pose` | YOLO Pose | Ultralytics | P0 | isolated-upstream-adapter-license-review-required | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.06.associative-embedding` | Associative Embedding | MMPose | P1 | specialized-framework | not-reviewed |
| `ms.arch.06.integral-pose-regression` | Integral Pose Regression | MMPose | P1 | specialized-framework | not-reviewed |
| `ms.arch.06.poseformer` | PoseFormer | Official PoseFormer | P2 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.06.motionbert` | MotionBERT | Official MotionBERT | P2 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.06.videopose3d` | VideoPose3D | Official VideoPose3D | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.06.foundationpose` | FoundationPose | NVIDIA FoundationPose | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.06.densefusion` | DenseFusion | Official DenseFusion | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.06.megapose` | MegaPose | Official MegaPose | P2 | research-isolation-until-reviewed | not-reviewed |

## Depth estimation, stereo vision and optical flow

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.07.monodepth2` | Monodepth2 | Official Monodepth2 | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.07.midas` | MiDaS | Official MiDaS | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.07.dense-prediction-transformer` | Dense Prediction Transformer | Official DPT | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.07.depth-anything` | Depth Anything | Official Depth Anything | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.07.depth-anything-v2` | Depth Anything V2 | Official V2 | P0 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.07.metric3d` | Metric3D | Official Metric3D | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.07.zoedepth` | ZoeDepth | Official ZoeDepth | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.07.psmnet` | PSMNet | Official PSMNet | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.07.stereonet` | StereoNet | TorchVision stereo references for a native adapter | P2 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.07.raft-stereo` | RAFT-Stereo | Official RAFT-Stereo | P0 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.07.igev-stereo` | IGEV-Stereo | Official IGEV | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.07.foundationstereo` | FoundationStereo | NVIDIA FoundationStereo | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.07.flownet2` | FlowNet2 | NVIDIA FlowNet2 | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.07.pwc-net` | PWC-Net | MMFlow | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.07.raft` | RAFT | Official RAFT | P0 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.07.gmflow` | GMFlow | Official GMFlow | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.07.flowformer` | FlowFormer | Official FlowFormer | P2 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.07.unimatch` | UniMatch | Official UniMatch | P1 | research-isolation-until-reviewed | not-reviewed |

## Object tracking and re-identification

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.08.sort` | SORT | Official SORT | P0 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.08.deepsort` | DeepSORT | DeepSORT PyTorch | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.08.bytetrack` | ByteTrack | Official ByteTrack | P0 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.08.bot-sort` | BoT-SORT | Official BoT-SORT | P0 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.08.oc-sort` | OC-SORT | Official OC-SORT | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.08.strongsort` | StrongSORT | Official StrongSORT | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.08.fairmot` | FairMOT | Official FairMOT | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.08.siamrpn-plus-plus` | SiamRPN++ | PySOT | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.08.stark` | STARK | Official STARK | P2 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.08.ostrack` | OSTrack | Official OSTrack | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.08.trackformer` | TrackFormer | Official TrackFormer | P2 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.08.motr` | MOTR | Official MOTR | P2 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.08.osnet` | OSNet | Torchreid | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.08.fastreid` | FastReID | Official FastReID | P1 | research-isolation-until-reviewed | not-reviewed |

## RFML and signal processing architectures

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.09.raw-iq-1d-cnn` | Raw IQ 1D CNN | PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.09.residual-1d-cnn` | Residual 1D CNN | Native using PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.09.complex-valued-cnn` | Complex-valued CNN | complexPyTorch | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.09.complex-valued-resnet` | Complex-valued ResNet | Native using complexPyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.09.complex-valued-autoencoder` | Complex-valued autoencoder | Native using complexPyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.09.1d-convolutional-autoencoder` | 1D convolutional autoencoder | Native PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.09.1d-denoising-autoencoder` | 1D denoising autoencoder | Native PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.09.1d-u-net` | 1D U-Net | Native PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.09.rf-variational-autoencoder` | RF variational autoencoder | Native PyTorch | P1 | native-pytorch | not-reviewed |
| `ms.arch.09.iq-lstm` | IQ LSTM | Native PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.09.iq-gru` | IQ GRU | Native PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.09.cldnn` | CLDNN | Native PyTorch CNN/LSTM/MLP composition | P0 | native-pytorch | not-reviewed |
| `ms.arch.09.cnn-gru` | CNN-GRU | Native PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.09.cnn-lstm` | CNN-LSTM | Native PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.09.cnn-transformer` | CNN-Transformer | Native PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.09.temporal-convolutional-network` | Temporal convolutional network | TCN | P0 | native-pytorch | not-reviewed |
| `ms.arch.09.inceptiontime` | InceptionTime | tsai | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.09.xresnet1d` | XResNet1D | tsai | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.09.xceptiontime` | XceptionTime | tsai | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.09.omniscalecnn` | OmniScaleCNN | tsai | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.09.iq-transformer` | IQ transformer | TorchSig and native attention blocks | P0 | specialized-framework | not-reviewed |
| `ms.arch.09.rf-foundation-encoder` | RF foundation encoder | TorchSig Models | P1 | specialized-framework | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.09.rf-state-space-model` | RF state-space model | Mamba adaptation | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.09.spectrogram-resnet` | Spectrogram ResNet | timm adaptation | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.09.spectrogram-efficientnet` | Spectrogram EfficientNet | timm adaptation | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.09.spectrogram-mobilenet` | Spectrogram MobileNet | timm adaptation | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.09.spectrogram-yolo` | Spectrogram YOLO | MMYOLO adaptation | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.09.spectrogram-segmentation` | Spectrogram segmentation | MMSegmentation adaptation | P0 | specialized-framework | not-reviewed |
| `ms.arch.09.siamese-emitter-fingerprinting` | Siamese emitter fingerprinting | PyTorch Metric Learning | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.09.contrastive-rf-encoder` | Contrastive RF encoder | Lightly adaptation | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.09.multi-antenna-fusion-network` | Multi-antenna fusion network | Native PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.09.neural-direction-of-arrival-estimator` | Neural direction-of-arrival estimator | Native PyTorch | P1 | native-pytorch | not-reviewed |
| `ms.arch.09.neural-channel-estimator` | Neural channel estimator | Native PyTorch | P1 | native-pytorch | not-reviewed |
| `ms.arch.09.neural-beamforming-network` | Neural beamforming network | Native PyTorch | P1 | native-pytorch | not-reviewed |
| `ms.arch.09.rf-source-separation-network` | RF source separation network | Asteroid adaptation | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.09.rf-diffusion-denoiser` | RF diffusion denoiser | Diffusers adaptation | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.09.deep-unfolding-network` | Deep unfolding network | DeepInv adaptation | P1 | upstream-adapter-candidate | not-reviewed |

## Autoencoders and representation learning

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.10.dense-autoencoder` | Dense autoencoder | PyTorch Examples | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.10.convolutional-autoencoder` | Convolutional autoencoder | Native PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.10.residual-autoencoder` | Residual autoencoder | Native PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.10.denoising-autoencoder` | Denoising autoencoder | Native PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.10.sparse-autoencoder` | Sparse autoencoder | SAELens | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.10.variational-autoencoder` | Variational autoencoder | PyTorch-VAE | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.10.beta-vae` | Beta-VAE | PyTorch-VAE | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.10.conditional-vae` | Conditional VAE | PyTorch-VAE | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.10.vq-vae` | VQ-VAE | Vector Quantize PyTorch | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.10.vq-vae-2` | VQ-VAE-2 | Vector Quantize PyTorch foundation | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.10.vqgan` | VQGAN | Taming Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.10.masked-autoencoder` | Masked autoencoder | Official MAE | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.10.siamese-network` | Siamese network | PyTorch Metric Learning | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.10.triplet-network` | Triplet network | PyTorch Metric Learning | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.10.simclr` | SimCLR | Lightly | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.10.moco` | MoCo | Official MoCo | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.10.byol` | BYOL | Lightly | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.10.simsiam` | SimSiam | Official SimSiam | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.10.barlow-twins` | Barlow Twins | Lightly | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.10.vicreg` | VICReg | Lightly | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.10.jepa` | JEPA | I-JEPA | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.10.video-jepa` | Video JEPA | V-JEPA 2 | P2 | upstream-adapter-candidate | not-reviewed |

## Language models and transformer architectures

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.11.original-transformer` | Original Transformer | PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.11.bert` | BERT | Transformers | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.roberta` | RoBERTa | Transformers | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.distilbert` | DistilBERT | Transformers | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.albert` | ALBERT | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.deberta-v1-v2-v3` | DeBERTa V1/V2/V3 | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.electra` | ELECTRA | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.modernbert` | ModernBERT | Transformers | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.longformer` | Longformer | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.bigbird` | BigBird | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.t5` | T5 | Transformers | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.flan-t5` | FLAN-T5 | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.bart` | BART | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.mt5` | mT5 | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.pegasus` | Pegasus | Transformers | P2 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.gpt-2` | GPT-2 | nanoGPT | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.11.gpt-neo` | GPT-Neo | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.gpt-neox` | GPT-NeoX | EleutherAI GPT-NeoX | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.11.gpt-j` | GPT-J | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.opt` | OPT | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.bloom` | BLOOM | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.pythia` | Pythia | EleutherAI Pythia | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.11.llama-family` | Llama family | Transformers | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.mistral-family` | Mistral family | Transformers | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.mixtral-moe` | Mixtral MoE | Transformers | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.qwen-dense` | Qwen dense | Transformers | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.qwen-moe` | Qwen MoE | Transformers | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.gemma` | Gemma | Transformers | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.phi` | Phi | Transformers | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.falcon` | Falcon | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.deepseek-dense` | DeepSeek dense | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.deepseek-moe-mla` | DeepSeek MoE/MLA | DeepSeek-V3 | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.11.olmo` | OLMo | AllenAI OLMo | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.11.olmoe` | OLMoE | AllenAI OLMoE | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.11.granite` | Granite | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.smollm` | SmolLM | Hugging Face SmolLM | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.11.glm-family` | GLM family | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.kimi-moe` | Kimi MoE | Kimi-K2 reference | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.11.gpt-oss` | GPT-OSS | OpenAI GPT-OSS | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.11.mamba` | Mamba | Official Mamba | P0 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.11.mamba-2` | Mamba-2 | Official Mamba | P0 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.11.s4` | S4 | State Spaces | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.11.s5` | S5 | S5 PyTorch | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.11.hyena` | Hyena | Safari | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.11.rwkv` | RWKV | RWKV-LM | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.11.retnet` | RetNet | TorchScale | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.11.xlstm` | xLSTM | Official xLSTM | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.11.jamba` | Jamba | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.griffin` | Griffin | Google RecurrentGemma | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.11.reformer` | Reformer | Transformers | P2 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.11.linear-attention` | Linear attention | Flash Linear Attention | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.11.gated-deltanet` | Gated DeltaNet | Flash Linear Attention | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.11.kimi-linear` | Kimi Linear | Flash Linear Attention | P2 | upstream-adapter-candidate | not-reviewed |

## Vision-language and multimodal architectures

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.12.clip` | CLIP | OpenCLIP | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.12.siglip` | SigLIP | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.12.blip` | BLIP | Salesforce LAVIS | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.12.blip-2` | BLIP-2 | Salesforce LAVIS | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.12.instructblip` | InstructBLIP | Salesforce LAVIS | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.12.llava` | LLaVA | Official LLaVA | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.12.qwen-vl-family` | Qwen-VL family | Transformers | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.12.internvl` | InternVL | Official InternVL | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.12.idefics` | Idefics | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.12.paligemma` | PaliGemma | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.12.florence-2` | Florence-2 | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.12.smolvlm` | SmolVLM | Transformers | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.12.minicpm-v` | MiniCPM-V | Official MiniCPM-V | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.12.imagebind` | ImageBind | Official ImageBind | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.12.perceiver` | Perceiver | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.12.perceiver-io` | Perceiver IO | Perceiver PyTorch | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.12.flamingo-style-architectures` | Flamingo-style architectures | OpenFlamingo | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.12.beit-3` | BEiT-3 | Microsoft UniLM | P2 | upstream-adapter-candidate | not-reviewed |

## Audio and speech architectures

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.13.audio-cnn` | Audio CNN | PANNs | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.13.crnn` | CRNN | SpeechBrain | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.13.sincnet` | SincNet | Official SincNet | P0 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.13.wavenet` | WaveNet | WaveNet Vocoder | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.13.wavernn` | WaveRNN | TorchAudio | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.13.audio-spectrogram-transformer` | Audio Spectrogram Transformer | Official AST | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.13.beats` | BEATs | Microsoft UniLM | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.13.wav2vec-2-0` | wav2vec 2.0 | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.13.hubert` | HuBERT | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.13.wavlm` | WavLM | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.13.whisper` | Whisper | OpenAI Whisper | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.13.conformer` | Conformer | NVIDIA NeMo | P0 | specialized-framework | not-reviewed |
| `ms.arch.13.rnn-transducer` | RNN Transducer | NVIDIA NeMo | P1 | specialized-framework | not-reviewed |
| `ms.arch.13.deepspeech2` | DeepSpeech2 | SpeechBrain foundation | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.13.ecapa-tdnn` | ECAPA-TDNN | SpeechBrain | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.13.conv-tasnet` | Conv-TasNet | Asteroid | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.13.dprnn` | DPRNN | Asteroid | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.13.sepformer` | SepFormer | SpeechBrain | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.13.demucs` | Demucs | Official Demucs | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.13.deepfilternet` | DeepFilterNet | Official DeepFilterNet | P0 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.13.dccrn` | DCCRN | SpeechBrain and native complex blocks | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.13.hifi-gan` | HiFi-GAN | Official HiFi-GAN | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.13.tacotron-2` | Tacotron 2 | NVIDIA DeepLearningExamples | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.13.fastspeech-2` | FastSpeech 2 | FastSpeech2 | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.13.vits` | VITS | Official VITS | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.13.encodec` | EnCodec | Meta AudioCraft | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.13.musicgen` | MusicGen | Meta AudioCraft | P2 | upstream-adapter-candidate | not-reviewed |

## Time-series architectures

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.14.fcn1d` | FCN1D | tsai | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.14.resnet1d` | ResNet1D | tsai | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.14.inceptiontime` | InceptionTime | tsai | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.14.lstm-fcn` | LSTM-FCN | tsai | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.14.gru-fcn` | GRU-FCN | tsai | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.14.tcn` | TCN | TCN | P0 | native-pytorch | not-reviewed |
| `ms.arch.14.deepar` | DeepAR | GluonTS | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.14.n-beats` | N-BEATS | NeuralForecast | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.14.n-hits` | N-HiTS | NeuralForecast | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.14.temporal-fusion-transformer` | Temporal Fusion Transformer | PyTorch Forecasting | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.14.informer` | Informer | Time Series Library | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.14.autoformer` | Autoformer | Time Series Library | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.14.fedformer` | FEDformer | Time Series Library | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.14.patchtst` | PatchTST | Time Series Library | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.14.timesnet` | TimesNet | Time Series Library | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.14.itransformer` | iTransformer | Time Series Library | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.14.dlinear` | DLinear | Time Series Library | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.14.nlinear` | NLinear | Time Series Library | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.14.tsmixer` | TSMixer | NeuralForecast | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.14.timemixer` | TimeMixer | Time Series Library | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.14.chronos` | Chronos | Amazon Chronos | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.14.timesfm` | TimesFM | Google TimesFM | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.14.moment` | MOMENT | Official MOMENT | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.14.moirai` | Moirai | Salesforce Uni2TS | P1 | upstream-adapter-candidate | not-reviewed |

## LiDAR, radar and point-cloud architectures

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.15.pointnet` | PointNet | PointNet PyTorch | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.15.pointnet-plus-plus` | PointNet++ | PointNet++ PyTorch | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.15.dgcnn` | DGCNN | PyTorch Geometric | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.15.point-transformer` | Point Transformer | Pointcept | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.15.point-transformer-v2-v3` | Point Transformer V2/V3 | Pointcept | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.15.pointnext` | PointNeXt | Official PointNeXt | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.15.kpconv` | KPConv | KPConv PyTorch | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.15.randla-net` | RandLA-Net | Open3D-ML | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.15.sparse-3d-cnn` | Sparse 3D CNN | MinkowskiEngine | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.15.voxelnet` | VoxelNet | MMDetection3D | P1 | specialized-framework | not-reviewed |
| `ms.arch.15.second` | SECOND | OpenPCDet | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.15.pointpillars` | PointPillars | OpenPCDet | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.15.centerpoint` | CenterPoint | OpenPCDet | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.15.pv-rcnn` | PV-RCNN | OpenPCDet | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.15.pv-rcnn-plus-plus` | PV-RCNN++ | OpenPCDet | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.15.pointrcnn` | PointRCNN | OpenPCDet | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.15.voxel-r-cnn` | Voxel R-CNN | OpenPCDet | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.15.transfusion` | TransFusion | MMDetection3D | P1 | specialized-framework | not-reviewed |
| `ms.arch.15.rangenet-plus-plus` | RangeNet++ | LiDAR-Bonnetal | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.15.salsanext` | SalsaNext | Official SalsaNext | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.15.radar-object-detection` | Radar object detection | RODNet | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.15.radar-camera-fusion` | Radar-camera fusion | CenterFusion | P1 | upstream-adapter-candidate | not-reviewed |

## Sensor fusion and autonomous vehicle architectures

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.16.early-fusion-network` | Early fusion network | Native PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.16.late-fusion-network` | Late fusion network | Native PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.16.intermediate-feature-fusion` | Intermediate feature fusion | Native PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.16.gated-multimodal-fusion` | Gated multimodal fusion | Native PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.16.cross-attention-fusion` | Cross-attention fusion | Native PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.16.temporal-sensor-fusion` | Temporal sensor fusion | Native PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.16.learned-kalman-filter` | Learned Kalman filter | KalmanNet | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.16.bevfusion` | BEVFusion | MIT BEVFusion | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.16.bevformer` | BEVFormer | Official BEVFormer | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.16.lift-splat-shoot` | Lift-Splat-Shoot | Official LSS | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.16.bevdet` | BEVDet | Official BEVDet | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.16.bevdepth` | BEVDepth | Official BEVDepth | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.16.petr` | PETR | Official PETR | P2 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.16.detr3d` | DETR3D | Official DETR3D | P2 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.16.surroundocc` | SurroundOcc | Official SurroundOcc | P2 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.16.tpvformer` | TPVFormer | Official TPVFormer | P2 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.16.uniad` | UniAD | Official UniAD | P2 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.16.vad` | VAD | Official VAD | P2 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.16.transfuser` | TransFuser | Official TransFuser | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.16.motion-forecasting` | Motion forecasting | MTR | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.16.vectorized-trajectory-forecasting` | Vectorized trajectory forecasting | LaneGCN | P2 | upstream-adapter-candidate | not-reviewed |

## Graph neural networks

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.17.gcn` | GCN | PyTorch Geometric | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.17.gat` | GAT | PyTorch Geometric | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.17.gatv2` | GATv2 | PyTorch Geometric | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.17.graphsage` | GraphSAGE | PyTorch Geometric | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.17.gin` | GIN | PyTorch Geometric | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.17.graph-isomorphism-network-with-edges` | Graph Isomorphism Network with edges | PyTorch Geometric | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.17.chebnet` | ChebNet | PyTorch Geometric | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.17.graph-u-net` | Graph U-Net | PyTorch Geometric | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.17.graph-autoencoder` | Graph autoencoder | PyTorch Geometric | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.17.variational-graph-autoencoder` | Variational graph autoencoder | PyTorch Geometric | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.17.graph-transformer` | Graph Transformer | PyTorch Geometric | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.17.graph-gps` | Graph GPS | PyTorch Geometric | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.17.relational-gcn` | Relational GCN | PyTorch Geometric | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.17.heterogeneous-graph-transformer` | Heterogeneous graph transformer | PyTorch Geometric | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.17.temporal-graph-network` | Temporal graph network | PyTorch Geometric | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.17.message-passing-neural-network` | Message-passing neural network | PyTorch Geometric | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.17.schnet` | SchNet | PyTorch Geometric | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.17.dimenet-plus-plus` | DimeNet++ | PyTorch Geometric | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.17.e-n-equivariant-gnn` | E(n)-equivariant GNN | EGNN PyTorch | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.17.se-3-transformer` | SE(3) Transformer | SE3 Transformer PyTorch | P2 | upstream-adapter-candidate | not-reviewed |

## Generative models

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.18.vanilla-gan` | Vanilla GAN | PyTorch-GAN | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.dcgan` | DCGAN | PyTorch Examples | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.conditional-gan` | Conditional GAN | PyTorch-GAN | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.wgan` | WGAN | PyTorch-GAN | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.wgan-gp` | WGAN-GP | PyTorch-GAN | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.lsgan` | LSGAN | PyTorch-GAN | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.pix2pix` | Pix2Pix | CycleGAN and Pix2Pix | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.cyclegan` | CycleGAN | CycleGAN and Pix2Pix | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.stylegan2` | StyleGAN2 | NVIDIA StyleGAN2-ADA | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.stylegan3` | StyleGAN3 | NVIDIA StyleGAN3 | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.srgan` | SRGAN | BasicSR | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.esrgan` | ESRGAN | BasicSR | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.ddpm` | DDPM | Diffusers | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.ddim` | DDIM | Diffusers | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.score-based-diffusion` | Score-based diffusion | Score SDE PyTorch | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.edm` | EDM | NVIDIA EDM | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.latent-diffusion` | Latent diffusion | CompVis Latent Diffusion | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.stable-diffusion` | Stable Diffusion | Diffusers | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.sdxl` | SDXL | Diffusers | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.stable-diffusion-3` | Stable Diffusion 3 | Diffusers | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.diffusion-transformer-dit` | Diffusion Transformer (DiT) | Official DiT | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.18.controlnet` | ControlNet | Official ControlNet | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.18.flux` | FLUX | Black Forest Labs FLUX | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.flow-matching` | Flow matching | Meta Flow Matching | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.rectified-flow` | Rectified flow | Rectified Flow | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.video-diffusion` | Video diffusion | Diffusers | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.realnvp` | RealNVP | nflows | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.glow-style-normalizing-flows` | Glow-style normalizing flows | nflows foundation | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.18.neural-spline-flows` | Neural spline flows | nflows | P1 | upstream-adapter-candidate | not-reviewed |

## Image restoration, denoising and super-resolution

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.19.srcnn` | SRCNN | SRCNN PyTorch | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.19.fsrcnn` | FSRCNN | FSRCNN PyTorch | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.19.espcn` | ESPCN | ESPCN PyTorch | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.19.edsr` | EDSR | BasicSR | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.19.rcan` | RCAN | BasicSR | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.19.real-esrgan` | Real-ESRGAN | Official Real-ESRGAN | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.19.dncnn` | DnCNN | KAIR | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.19.ffdnet` | FFDNet | KAIR | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.19.drunet` | DRUNet | KAIR | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.19.nafnet` | NAFNet | Official NAFNet | P0 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.19.restormer` | Restormer | Official Restormer | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.19.swinir` | SwinIR | Official SwinIR | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.19.hat` | HAT | Official HAT | P2 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.19.mprnet` | MPRNet | Official MPRNet | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.19.mirnet` | MIRNet | Official MIRNet | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.19.noise2noise` | Noise2Noise | DeepInv | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.19.noise2void` | Noise2Void | CAREamics | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.19.basicvsr-plus-plus` | BasicVSR++ | MMagic | P1 | upstream-adapter-candidate | not-reviewed |

## Video understanding architectures

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.20.c3d` | C3D | MMAction2 | P1 | specialized-framework | not-reviewed |
| `ms.arch.20.r-2-plus-1-d` | R(2+1)D | TorchVision | P0 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.20.i3d` | I3D | MMAction2 | P1 | specialized-framework | not-reviewed |
| `ms.arch.20.slowfast` | SlowFast | PySlowFast | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.20.x3d` | X3D | PyTorchVideo | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.20.tsm` | TSM | MMAction2 | P0 | specialized-framework | not-reviewed |
| `ms.arch.20.tsn` | TSN | MMAction2 | P1 | specialized-framework | not-reviewed |
| `ms.arch.20.timesformer` | TimeSformer | Official TimeSformer | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.20.video-swin-transformer` | Video Swin Transformer | MMAction2 | P1 | specialized-framework | not-reviewed |
| `ms.arch.20.mvit` | MViT | PyTorchVideo | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.20.videomae` | VideoMAE | Official VideoMAE | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.20.videomae-v2` | VideoMAE V2 | Official VideoMAE V2 | P2 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.20.movinet` | MoViNet | Native PyTorch port, verify upstream references | P1 | native-pytorch | not-reviewed |

## Reinforcement learning and robotics policies

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.21.dqn` | DQN | Stable Baselines3 | P0 | specialized-framework | not-reviewed |
| `ms.arch.21.double-dqn` | Double DQN | CleanRL | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.21.dueling-dqn` | Dueling DQN | TorchRL | P1 | specialized-framework | not-reviewed |
| `ms.arch.21.rainbow-dqn` | Rainbow DQN | Dopamine PyTorch alternatives via TorchRL | P1 | specialized-framework | not-reviewed |
| `ms.arch.21.reinforce` | REINFORCE | PyTorch Examples | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.21.a2c` | A2C | Stable Baselines3 | P0 | specialized-framework | not-reviewed |
| `ms.arch.21.ppo` | PPO | Stable Baselines3 | P0 | specialized-framework | not-reviewed |
| `ms.arch.21.sac` | SAC | Stable Baselines3 | P0 | specialized-framework | not-reviewed |
| `ms.arch.21.td3` | TD3 | Stable Baselines3 | P0 | specialized-framework | not-reviewed |
| `ms.arch.21.ddpg` | DDPG | Stable Baselines3 | P1 | specialized-framework | not-reviewed |
| `ms.arch.21.trpo` | TRPO | SB3 Contrib | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.21.recurrent-ppo` | Recurrent PPO | SB3 Contrib | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.21.decision-transformer` | Decision Transformer | Transformers | P1 | upstream-adapter-candidate | repository-revision-license-audited-architecture-path-pending |
| `ms.arch.21.dreamer-v3` | Dreamer V3 | DreamerV3 PyTorch | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.21.muzero` | MuZero | MuZero General | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.21.behavioral-cloning` | Behavioral cloning | Imitation | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.21.gail` | GAIL | Imitation | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.21.cql` | CQL | d3rlpy | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.21.iql` | IQL | d3rlpy | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.21.diffusion-policy` | Diffusion Policy | Official Diffusion Policy | P0 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.21.action-chunking-transformer` | Action Chunking Transformer | LeRobot | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.21.vq-bet` | VQ-BeT | Official VQ-BeT | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.21.openvla` | OpenVLA | Official OpenVLA | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.21.pi0-pi0-5` | Pi0/Pi0.5 | LeRobot | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.21.smolvla` | SmolVLA | LeRobot | P0 | upstream-adapter-candidate | not-reviewed |

## Scientific machine learning and engineering

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.22.physics-informed-neural-networks` | Physics-informed neural networks | DeepXDE | P1 | specialized-framework | not-reviewed |
| `ms.arch.22.fourier-neural-operator` | Fourier Neural Operator | NeuralOperator | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.22.tensorized-fno` | Tensorized FNO | NeuralOperator | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.22.deeponet` | DeepONet | DeepXDE | P1 | specialized-framework | not-reviewed |
| `ms.arch.22.physics-informed-neural-operator` | Physics-informed neural operator | NeuralOperator | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.22.graph-neural-operator` | Graph neural operator | NeuralOperator | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.22.meshgraphnet` | MeshGraphNet | NVIDIA PhysicsNeMo | P1 | specialized-framework | not-reviewed |
| `ms.arch.22.neural-ode` | Neural ODE | torchdiffeq | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.22.neural-sde` | Neural SDE | torchsde | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.22.neural-controlled-differential-equation` | Neural controlled differential equation | torchcde | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.22.deep-equilibrium-model` | Deep equilibrium model | TorchDEQ | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.22.learned-inverse-problems` | Learned inverse problems | DeepInv | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.22.gaussian-processes` | Gaussian processes | GPyTorch | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.22.deep-gaussian-processes` | Deep Gaussian processes | GPyTorch | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.22.bayesian-neural-networks` | Bayesian neural networks | Bayesian-Torch | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.22.probabilistic-neural-networks` | Probabilistic neural networks | Pyro | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.22.neural-radiance-fields` | Neural radiance fields | Nerfstudio | P2 | specialized-framework | not-reviewed |
| `ms.arch.22.3d-gaussian-splatting` | 3D Gaussian splatting | gsplat | P2 | specialized-framework | not-reviewed |

## Anomaly detection architectures

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.23.autoencoder-anomaly-detection` | Autoencoder anomaly detection | Native PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.23.variational-autoencoder-anomaly-detection` | Variational autoencoder anomaly detection | Native PyTorch | P0 | native-pytorch | not-reviewed |
| `ms.arch.23.deep-svdd` | Deep SVDD | Deep SVDD PyTorch | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.23.padim` | PaDiM | Anomalib | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.23.patchcore` | PatchCore | Anomalib | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.23.fastflow` | FastFlow | Anomalib | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.23.stfpm` | STFPM | Anomalib | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.23.reverse-distillation` | Reverse Distillation | Anomalib | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.23.efficientad` | EfficientAD | Anomalib | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.23.draem` | DRAEM | Anomalib | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.23.cflow-ad` | CFLOW-AD | Anomalib | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.23.dfkde` | DFKDE | Anomalib | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.23.dfm` | DFM | Anomalib | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.23.ganomaly` | GANomaly | Anomalib | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.23.anomaly-transformer` | Anomaly Transformer | Time Series Library | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.23.tranad` | TranAD | Official TranAD | P1 | research-isolation-until-reviewed | not-reviewed |

## Tabular neural network architectures

| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |
|---|---|---|---|---|---|
| `ms.arch.24.tabular-mlp` | Tabular MLP | PyTorch Tabular | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.24.tabnet` | TabNet | PyTorch TabNet | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.24.tabtransformer` | TabTransformer | PyTorch Tabular | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.24.ft-transformer` | FT-Transformer | RTDL | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.24.tabular-resnet` | Tabular ResNet | RTDL | P0 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.24.node` | NODE | PyTorch Tabular | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.24.saint` | SAINT | Official SAINT | P1 | research-isolation-until-reviewed | not-reviewed |
| `ms.arch.24.tabpfn` | TabPFN | Prior Labs TabPFN | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.24.deepfm` | DeepFM | DeepCTR-Torch | P2 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.24.wide-and-deep` | Wide & Deep | DeepCTR-Torch | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.24.deep-and-cross-network` | Deep & Cross Network | DeepCTR-Torch | P1 | upstream-adapter-candidate | not-reviewed |
| `ms.arch.24.dlrm` | DLRM | Official DLRM | P2 | research-isolation-until-reviewed | not-reviewed |
