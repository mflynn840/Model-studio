# Detection, segmentation, pose, and dense prediction contracts

These task contracts make model outputs, labels, and postprocessing explicit. A family-specific architecture specification must still bind exact heads, strides, anchor assignment, losses, decoder, and upstream revision. The catalog currently does not imply any detection or segmentation implementation is supported.

## Object detection

### Input/data

Inputs use the image contract in [Embedded Vision Backbones](EMBEDDED_VISION_BACKBONES.md). Each sample records original dimensions, resize/letterbox scale and offset, source coordinate frame, image ID, and labeled boxes. Box formats are named (`xyxy`, `cxcywh`) and units are pixels in original/resized coordinates or normalized `[0,1]`; mixing is rejected. Class IDs map through a versioned label table. Empty-target images are valid and distinct from missing labels.

### Model outputs and decode

The raw graph outputs named feature tensors/logits/regression values with declared strides, level ordering, anchors or anchor-free points, box parameterization, class/objectness semantics, and dynamic axes. Decode and NMS are separate versioned transforms unless proven fused. The decoded contract is per image: boxes `[K,4]`, scores `[K]`, class IDs `[K]`, plus optional masks/embeddings, with coordinate frame and score semantics. Cap `K` explicitly and define deterministic tie ordering.

Preprocessing inversion maps boxes to original coordinates and clips only according to an explicit policy. NMS specifies class-aware/agnostic mode, IoU metric, threshold comparison, pre/post top-k, maximum detections, and tie behavior. A runtime may not infer NMS from output shape.

### Training/evaluation

Dataset validation checks box bounds, class range, degenerate boxes, duplicate objects, crowd/ignore fields, and label/image association. Augmentations transform boxes/masks together with pixels. Loss records classification/objectness/regression terms, assignment algorithm, reduction, positive/negative normalization, and ignored labels. Evaluation binds a metric implementation/version and confidence/NMS settings; reports AP by IoU threshold, class, size/slice and sample count when the selected metric defines those outputs.

## Semantic, instance, and panoptic segmentation

Semantic segmentation output is logits `[N,K,H',W']` with class map and ignore index. Resolution alignment, interpolation mode, `align_corners`, crop/tiling, and argmax/probability interpretation are explicit. Masks use documented integer or one-hot representation and class order. Metrics state background/ignore handling and empty-class policy.

Instance segmentation exposes detections plus mask logits/probabilities or encoded masks, with mapping from mask to original box/image coordinates. Panoptic output defines segment IDs, category IDs, instance IDs, void label, and conflict-resolution. Large images can use tiling only as a declared pipeline stage with overlap and merge policy.

U-Net/FCN/encoder-decoder configs specify feature-level widths/strides, skip connections, interpolation/transposed convolution, normalization, and output-head dimensions. 3D volumetric models use `[N,C,D,H,W]`, voxel spacing, physical unit, patch size, overlap/aggregation, and memory budget; 2D and 3D weights are not interchangeable.

## Pose estimation

Pose task config records keypoint names/order, skeleton edges, coordinate units/frame, visibility and occlusion labels, heatmap resolution/sigma or direct coordinate representation, person matching, and flip mapping. Outputs identify joint confidence and optional depth/temporal coordinates. Metrics specify keypoint matching/OKS/PCK threshold, visibility policy, and person assignment. For temporal pose, timestamps, frame sampling, track identity, and causal/noncausal context are explicit.

## Depth, stereo, and optical flow

Depth contract specifies metric depth versus inverse depth/disparity, units, camera intrinsics, invalid mask, scale/shift alignment policy, and output range. Stereo declares left/right synchronization, calibration, baseline and disparity sign/range. Optical flow declares vector units, direction (frame t to t+1), coordinate convention, occlusion/confidence, and resize scaling. Evaluation masks invalid pixels and defines scale alignment/endpoint error precisely.

## Shared export and edge constraints

Raw model heads are compared before decode, then full task outputs are compared after the exact postprocessor. NMS, dynamic top-k, variable-length outputs, interpolation, deformable attention, ROI align, mask assembly and custom ops require per-target evidence. Compilation alone is insufficient; host and physical target tests include known images with reference detections/masks/keypoints and compare both tensor outputs and task metrics.

## Acceptance checks

- Invalid label schema, malformed boxes, class mismatch, coordinate ambiguity and input transform mismatch fail preflight.
- Model output contract matches the postprocessor's required levels/names/shapes.
- Empty-target and no-detection cases are tested.
- Image-space inversion and original-size outputs are tested across portrait, landscape, letterboxed and tiled inputs.
- Metrics are versioned and produce deterministic results on fixed fixtures.
- Export and target reports cover raw tensors and decoded task output; all target qualification stages remain separate.
