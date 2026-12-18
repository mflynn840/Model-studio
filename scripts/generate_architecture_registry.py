#!/usr/bin/env python3
"""Generate the architecture seed registry and verification task queue.

The input is the architecture inventory supplied with the documentation request.
Generated records deliberately distinguish an inventory suggestion from a
verified upstream implementation. This generator must never upgrade evidence
status based only on a name match.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SEED = ROOT / "docs/architectures/registry/SUPPLIED_ARCHITECTURE_INVENTORY.txt"
REGISTRY = ROOT / "docs/architectures/registry/architectures.json"
TASKS = ROOT / "docs/tasks/domains/architecture_registry.jsonl"
CATALOG = ROOT / "docs/architectures/MASTER_ARCHITECTURE_CATALOG.md"
CHECKLISTS = ROOT / "docs/tasks/generated"
FAMILY_SPECS = ROOT / "docs/architectures/specifications/families"
TARGETS = ("LiteRT", "TensorRT", "Hailo", "Modalix")
TARGET_STAGES = [
    ("analyze", "Analyze architecture compatibility", False, False, "Compare exact graph operators, shapes, dtypes, preprocessing placement, memory constraints, and target capabilities for {name} on {target}.", "A per-model/per-target row cites exact capability evidence and lists supported, unsupported, and unknown operators and constraints."),
    ("quantization", "Verify target quantization", False, False, "Verify the {target} quantization path for {name}, including calibration/QAT method, required data contract, precision/granularity, accuracy budget, and calibration report.", "Target quantization status is verified or explicitly not applicable/blocked with reason; task and tensor error results are linked."),
    ("compile", "Verify target compilation or delegate preparation", False, True, "Run the target-specific conversion, compilation, or delegate preparation required for {name} on {target}; record exact toolchain inputs, config, logs, warnings, and output hashes. If the target path does not compile, document that fact and verify the required packaging path.", "The target preparation result is tied to graph digest, toolchain/runtime versions, target identity, and immutable outputs; a non-compiling target has an explicit, evidenced not-applicable state."),
    ("host", "Verify host functional execution", False, True, "Execute the {name} compiled artifact through the {target} runtime path on host fixtures and compare raw outputs and task metrics against the reference.", "Host functional status has deterministic fixtures, tolerances, error statistics, runtime version, and output digest; it does not claim physical execution."),
    ("physical", "Verify physical hardware execution", True, True, "Execute {name} on the physical {target} device using the exact compiled artifact, declared inputs, and supported recovery/cleanup path.", "Report identifies physical device/product/firmware/runtime, bundle and payload digests, golden-input hashes, outputs, and pass/fail/blocked reason."),
    ("performance", "Verify hardware performance", True, True, "Benchmark {name} on {target} with fixed workload and declared warmup/sample policy; separate preprocessing, transfer, inference, postprocessing, throughput, memory, and available power/thermal signals.", "Raw samples, measurement boundaries, latency percentiles, throughput, resource context, hardware/software identity, and comparison baseline are preserved."),
    ("production", "Complete production qualification", True, True, "Evaluate the {name} {target} deployment bundle against release policy, quality/performance thresholds, failure recovery, security/license status, monitoring, and rollback requirements.", "Production qualification is scoped to exact artifact/target/software policy, names approver and evidence digests, or records a blocking requirement."),
]
BLOCK_COMPONENTS = [
    "linear", "embedding", "conv1d", "conv2d", "conv3d", "transposed_convolution",
    "depthwise_convolution", "separable_convolution", "grouped_dilated_convolution",
    "residual_block", "bottleneck_block", "inverted_residual_block", "dense_connectivity",
    "feature_pyramid_network", "pooling_and_adaptive_pooling", "batch_layer_group_normalization",
    "activation_functions", "dropout_and_stochastic_depth", "multi_head_attention",
    "grouped_query_and_multi_query_attention", "cross_attention", "positional_encoding_and_rope",
    "feed_forward_and_gated_feed_forward", "transformer_encoder_block", "transformer_decoder_block",
    "mixture_of_experts", "rnn_lstm_gru", "temporal_convolution", "state_space_block",
    "graph_message_passing", "upsampling_and_downsampling", "skip_and_feature_fusion",
    "fft_stft_and_inverse_transforms", "fir_iir_and_resampling", "complex_convolution",
    "quantization_compatible_block_patterns",
]
PAPER_MAP = {
    "3D U-Net": (["1606.06650"], "Primary 3D U-Net paper; inspect any specific MONAI/upstream variant separately."),
    "U-Net": (["1505.04597"], "Original U-Net paper; U-Net++ and other variants require their own citations."),
    "ResNet 18/34/50/101/152": (["1512.03385"], "ResNet family paper; exact TorchVision variant source/config still requires review."),
    "MobileNet V1/V2/V3/V4": (["1801.04381"], "Local paper covers MobileNetV2 only; other versions require their defining papers."),
    "EfficientNet B0–B7": (["1905.11946"], "Paper covers EfficientNet compound scaling and original family; V2/Lite/EdgeTPU are separate entries."),
    "Vision Transformer (ViT)": (["2010.11929"], "Original ViT paper; self-supervised DINO is a separate method."),
    "Swin Transformer V1/V2": (["2103.14030", "2111.09883"], "References cover Swin V1 and V2 separately; exact variant source remains to be pinned."),
    "DETR": (["2005.12872"], "Original DETR paper; Deformable/DAB/DINO/RT-DETR variants are separate entries."),
    "YOLOX": (["2107.08430"], "YOLOX report; upstream implementation and license still require review."),
    "DINO": (["2104.14294"], "DINO self-supervised vision paper; not the DINO object detector."),
    "DINOv2": (["2304.07193"], "DINOv2 technical paper; pretrained-weight terms require separate review."),
    "DINOv3": (["2508.10104"], "DINOv3 technical report; pretrained-weight terms require separate review."),
    "Mamba": (["2312.00752"], "Original Mamba paper; exact CUDA/scan dependency and target behavior require review."),
    "Mamba-2": (["2405.21060"], "Structured State Space Duality paper introduces Mamba-2; exact implementation revision requires review."),
}
LOCAL_UPSTREAMS = [
    {"needle": "torchsig models", "url": "https://github.com/TorchDSP/torchsig-models", "revision": "0c30fc6579e58c01428cb11f724c7412cb9b207e", "license": "MIT", "snapshot": "references/code/torchsig-models", "caveat": "Selected RF model source is present; dependency metadata includes AGPL-3.0 Ultralytics, while checkpoint and dataset rights remain unverified."},
    {"needle": "ultralytics", "url": "https://github.com/ultralytics/ultralytics", "revision": "9ab16402a18deda4795b7f575cb05d103fe43b03", "license": "AGPL-3.0", "snapshot": "references/code/agpl/ultralytics", "caveat": "AGPL license compatibility review is required; checkpoint terms remain independent and unverified."},
    {"needle": "timm", "url": "https://github.com/huggingface/pytorch-image-models", "revision": "70962d05fb5ad43aeadf73364f8fd53aae7fad0c", "license": "Apache-2.0", "snapshot": "references/code/timm", "caveat": "Selected shared model/layer source is present; exact model definition, dependencies, and weights still require per-entry review."},
    {"needle": "torchvision", "url": "https://github.com/pytorch/vision", "revision": "4174d08e42fb04453a373a1208bb086913347adf", "license": "BSD-3-Clause", "snapshot": "references/code/torchvision", "caveat": "Selected models package is present; exact model definition and compiled operator requirements still need per-entry review."},
    {"needle": "transformers", "url": "https://github.com/huggingface/transformers", "revision": "6368664fd8ed7853c222ca878bb3210842a905a2", "license": "Apache-2.0", "snapshot": "references/code/transformers", "caveat": "Selected model directories are present; exact model path, optional dependencies, checkpoint and tokenizer terms require per-entry review."},
]


def slug(value: str) -> str:
    value = value.lower().replace("&", " and ").replace("+", " plus ")
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return value or "unnamed"


def strategy(source: str, priority: str) -> str:
    value = source.casefold()
    if "ultralytics" in value:
        return "isolated-upstream-adapter-license-review-required"
    if value.startswith("native") or value in {"pytorch", "tc n", "tcn"}:
        return "native-pytorch"
    if any(token in value for token in ("sionna", "mmdetection", "mmrotate", "mmpose", "mmsegmentation", "mmdetection3d", "mmaction2", "neMo".casefold(), "torchsig", "torchrl", "stable baselines", "deepxde", "physicsnemo", "nerfstudio", "gsplat")):
        return "specialized-framework"
    if priority == "P3" or any(token in value for token in ("research", "rewrite", "custom cuda", "official")):
        return "research-isolation-until-reviewed"
    if source:
        return "upstream-adapter-candidate"
    return "deferred-until-source-identified"


def parse_inventory() -> list[dict]:
    family_number = 1
    family_title = "Foundational neural network architectures"
    entries: list[dict] = []
    seen: Counter[str] = Counter()
    for line in SEED.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^\s*(\d+)\.\s+(.+?)\s*$", line)
        if match:
            family_number = int(match.group(1))
            family_title = match.group(2).strip()
        cols = [part.strip() for part in line.split("\t")]
        if len(cols) < 3 or not re.fullmatch(r"P[0-3]", cols[-1]):
            continue
        name, source, priority = cols[0], cols[1], cols[2]
        if name.casefold() in {"architecture", "architecture family", "algorithm or architecture"}:
            continue
        family_slug = slug(family_title)
        name_slug = slug(name)
        base = f"ms.arch.{family_number:02d}.{name_slug}"
        seen[base] += 1
        stable_id = base if seen[base] == 1 else f"{base}.{seen[base]}"
        entries.append({
            "id": stable_id,
            "name": name,
            "family_id": f"ms.arch.family.{family_number:02d}",
            "family": family_title,
            "inventory_source_label": source,
            "priority_seed": priority,
            "implementation_strategy_candidate": strategy(source, priority),
            "source_repository_url": None,
            "source_repository_commit": None,
            "source_license": "not-verified",
            "upstream_repository_license": "not-verified",
            "pretrained_weight_license": "not-verified",
            "research_paper_refs": [],
            "research_paper_coverage_note": "Primary paper not yet resolved.",
            "reference_code_snapshot_status": "not-curated",
            "source_review_status": "not-reviewed",
            "model_studio_status": "not-implemented",
            "training_status": "not-verified",
            "portable_export_status": "not-verified",
            "target_compatibility_status": "not-analyzed",
            "quantization_status": "not-verified",
            "native_compilation_status": "not-verified",
            "host_functional_validation_status": "not-verified",
            "physical_hardware_execution_status": "not-verified",
            "hardware_performance_status": "not-verified",
            "production_qualification_status": "not-qualified",
            "target_evidence": {
                target: {
                    "compatibility": "not-analyzed",
                    "quantization": "not-verified",
                    "native_compilation": "not-verified",
                    "target_preparation": "not-verified",
                    "host_functional_validation": "not-verified",
                    "physical_hardware_execution": "not-verified",
                    "hardware_performance": "not-verified",
                    "production_qualification": "not-qualified",
                }
                for target in TARGETS
            },
            "specification": f"docs/architectures/specifications/families/{family_number:02d}-{family_slug}.md",
            "evidence_note": "Seed inventory only. No upstream source, license, weights, or target capability is implied by this row.",
        })
        if name in PAPER_MAP:
            entries[-1]["research_paper_refs"] = PAPER_MAP[name][0]
            entries[-1]["research_paper_coverage_note"] = PAPER_MAP[name][1]
        elif "torchsig" in source.casefold():
            entries[-1]["research_paper_refs"] = ["2207.09918"]
            entries[-1]["research_paper_coverage_note"] = "RFML/TorchSig paper provides toolkit/data/evaluation context; it does not define the named architecture."
        for upstream in LOCAL_UPSTREAMS:
            if upstream["needle"] in source.casefold():
                entries[-1].update({
                    "source_repository_url": upstream["url"],
                    "source_repository_commit": upstream["revision"],
                    "upstream_repository_license": upstream["license"],
                    "source_review_status": "repository-revision-license-audited-architecture-path-pending",
                    "reference_code_snapshot_status": "shared-source-curated-architecture-file-review-pending",
                    "evidence_note": f"Repository revision and code license audited; selected reference snapshot: {upstream['snapshot']}. {upstream['caveat']}",
                })
    return entries


TASK_TEMPLATES = [
    ("source", "Resolve and pin the upstream implementation", False,
     "Identify the canonical upstream repository for {name} (inventory suggestion: {source}), inspect the implementation entry points, and record a full immutable commit or release tag with a retrieval date.",
     "A canonical URL and immutable revision are recorded; the inspected source contains the named architecture or the registry explicitly records that it does not."),
    ("license", "Verify implementation code license", False,
     "Read the repository license and relevant file headers for {name}; record SPDX identifier, license file path, copyright holder, and any file-level exceptions.",
     "A source license is recorded with evidence and a legal-review state; unknown or mixed licensing remains blocked from redistribution."),
    ("snapshot", "Curate a license-compliant reference source snapshot", False,
     "Select only the files required to understand {name} from its pinned source; preserve full notices, record every path and checksum, and isolate code with obligations incompatible with the core package.",
     "The curated source snapshot is commit-derived, license-noticed, hashed, and intentionally excludes unrelated upstream repository content; blocked licensing is represented without copying code."),
    ("weights", "Verify pretrained-weight terms separately", False,
     "Inspect the actual checkpoint download source and its model-card or weight terms for {name}; distinguish code licensing from checkpoint, dataset, and trademark conditions.",
     "Weight provenance and terms are recorded independently from source code; no checkpoint is labeled redistributable without evidence."),
    ("paper", "Resolve the research paper and rights record", False,
     "Identify the primary paper(s) that define {name}, confirm title/authors/arXiv or publisher identifier from an authoritative record, and record the paper URL, local digest if downloaded, and redistribution/license status.",
     "A verified citation is linked to the architecture, or the record explicitly states that no single arXiv paper applies; any locally stored PDF has an integrity hash and per-paper rights review."),
    ("implementation", "Inspect implementation, dependencies, and mathematical operations", False,
     "Trace the upstream module graph for {name}; record exact operations, parameterization, tensor layouts, optional kernels, dependency versions, and training entry points.",
     "The spec points to revision-pinned source files and documents operations, shapes, dependency extras, and known behavior differences."),
    ("environment", "Lock isolated architecture dependencies", False,
     "Resolve direct and transitive dependencies for {name} from its pinned implementation; define a worker or optional-extra lock with supported Python/platform/accelerator ABI and license inventory.",
     "A clean isolated environment installs from a hash-pinned lock and imports the adapter; the core Model Studio environment does not import or require the optional stack."),
    ("contract", "Specify input, output, and shape contracts", False,
     "Define the supported input/output structures for {name}, including rank, axes, dtype, layout, value range, dynamic dimensions, masks, and batch semantics.",
     "Valid and invalid tensor examples are specified, with deterministic validation errors and shape propagation rules."),
    ("variants", "Define supported variants and configuration schema", False,
     "Select an explicit subset of {name} variants for Model Studio and define typed parameters, defaults, ranges, cross-field constraints, and serialization version.",
     "Every exposed variant round-trips through a versioned config; unsupported variants fail clearly."),
    ("construction", "Verify config validation and model construction", False,
     "Implement construction tests for {name} covering valid minimum/typical/maximum configs, invalid ranges and incompatible fields, deterministic initialization policy, and missing optional dependencies.",
     "Valid configs instantiate the selected variant; invalid configs fail before expensive allocation with field-specific errors; absent optional dependencies produce a typed, actionable failure."),
    ("cost", "Validate shape, parameter, compute, and memory estimates", False,
     "Derive shape propagation, parameter count, operator/MAC estimate, and peak activation-memory estimate for supported {name} variants and declared input profiles.",
     "Analytical estimates match constructed parameter counts exactly and match profiler/allocator observations within a documented tolerance on representative fixed profiles; dynamic or data-dependent costs remain explicitly unknown."),
    ("data", "Specify modality, dataset, preprocessing, and postprocessing", False,
     "Map {name} to task and modality contracts; document dataset format, splits, leakage checks, preprocessing, augmentation, normalization, and output decoding.",
     "A reference workflow specifies input preparation through task-level output and catches malformed metadata and labels."),
    ("data-smoke", "Build a deterministic architecture data fixture", False,
     "Create a tiny synthetic or license-cleared fixture for {name} that exercises the declared dataset schema, label mapping, masks/metadata, split policy, and preprocessing path.",
     "The fixture is deterministic and hashable; malformed samples are rejected; train/validation/test identities are explicit and no fitted transform uses validation or test data."),
    ("training", "Specify training, losses, metrics, and reproducibility", False,
     "Document the supported training backend for {name}, initialization, losses, optimizer assumptions, schedules, batch constraints, metrics, seeding, and checkpoint cadence.",
     "A minimal train/evaluate recipe defines required data and produces a reproducible checkpoint manifest and task metrics."),
    ("training-smoke", "Run a minimal training and evaluation workflow", False,
     "Execute a small deterministic {name} training/evaluation workflow using the architecture fixture, selected loss and metric, declared seed policy, and resolved config.",
     "The run terminates cleanly, emits finite loss/metrics and a lineage-complete checkpoint, uses only the training split for optimization, and reports the validation-selection rule without reading the final test split."),
    ("checkpoint", "Specify pretrained loading and checkpoint conversion", False,
     "Map upstream checkpoint keys to the selected Model Studio variant for {name}; define strictness, missing/unexpected key policy, dtype conversion, and provenance.",
     "A conversion report is deterministic and records source revision, weight terms, key mapping, and tensor checksums."),
    ("resume", "Verify checkpoint round-trip and training resume", False,
     "Save, reload, and resume {name} from a checkpoint with model, optimizer, scheduler, scaler, RNG, sampler, epoch/step, dataset, and resolved-config state as applicable.",
     "Reloaded parameters and inference outputs match; resumed state restores every declared component, and deterministic continuation matches an uninterrupted run where the selected backend supports deterministic kernels."),
    ("surgery", "Specify surgery and pruning support", False,
     "Identify safe graph transformations and structured/unstructured pruning options for {name}; document invariants and unsupported graph patterns.",
     "Each supported transformation has before/after graph and output-equivalence criteria; unsupported transformations are rejected."),
    ("compression", "Specify quantization and distillation support", False,
     "Define PTQ/QAT eligibility, calibration inputs, observer/granularity requirements, teacher/student contracts, and accuracy budgets for {name}.",
     "Quantization and distillation modes are marked supported only after numerical and task-metric gates pass."),
    ("nas", "Specify architecture search dimensions and constraints", False,
     "Define legal search dimensions for {name}, including shape/channel divisibility, parameter and memory budgets, deterministic encoding, and target constraints.",
     "Search proposals validate before construction and have a fixed serialization plus reproducible cost estimates."),
    ("portable-export", "Verify portable export and runtime parity", False,
     "Export {name} through the selected opset and dynamic/static shape policy; test ONNX checker/runtime parity and separately assess LiteRT and TensorRT paths.",
     "Export evidence records source artifact hashes, exporter/runtime versions, tolerated output error, unsupported operators, and test inputs."),
    ("deployment-metadata", "Package architecture-specific deployment metadata", False,
     "Emit the Model Studio bundle metadata for {name}, including model/config/checkpoint/export digests, tensor names and axes, preprocessing/postprocessing identifiers, task labels/units, quantization fields, provenance, and separate license references.",
     "The versioned bundle validates offline, contains no unresolved mutable model/data URL, preserves output semantics and label order, and its content digest changes when any declared payload or contract field changes."),
    ("targets", "Analyze accelerator target compatibility", True,
     "Map {name} operators, tensor shapes, precision, and preprocessing against the documented capabilities of Hailo, TensorRT, LiteRT, and SiMa Modalix.",
     "Every target row is supported, unsupported, or unverified with cited capability evidence; no successful portable export is treated as native compilation evidence."),
    ("numerical", "Verify numerical and gradient behavior", False,
     "Compare {name} against its pinned reference on fixed inputs; test finite outputs, expected shape, tolerances, and gradients for trainable paths.",
     "Forward and gradient checks pass on representative boundary shapes, or a documented issue blocks promotion."),
    ("qualification-policy", "Specify model-family qualification policy", False,
     "Define the model-specific accuracy, numerical tolerance, latency, throughput, memory, reliability, license, dataset, and release thresholds for {name}, including which target profiles require evidence.",
     "A versioned policy names metrics, datasets/workloads, thresholds, measurement boundaries, evidence owners, and release scope; it records no pass status before target-specific evidence exists."),
]


def make_tasks(entries: list[dict]) -> list[dict]:
    tasks: list[dict] = []
    sequence = 1
    target_sequence = 1
    for entry in entries:
        prior = None
        entry["task_ids"] = []
        base_ids: dict[str, str] = {}
        for suffix, label, hardware, objective, acceptance in TASK_TEMPLATES:
            task_id = f"MS-ARCH-REG-{sequence:06d}"
            sequence += 1
            task = {
                "id": task_id,
                "title": f"{label}: {entry['name']}",
                "repository": "model-studio",
                "domain": "architecture_registry",
                "subsystem": entry["family_id"],
                "feature": suffix,
                "status": "planned",
                "priority": entry["priority_seed"],
                "complexity": "small" if suffix in {"source", "license", "weights", "contract", "targets"} else "medium",
                "dependencies": [prior] if prior else [],
                "requirement_refs": [entry["id"]],
                "specification_refs": [entry["specification"]],
                "objective": objective.format(name=entry["name"], source=entry["inventory_source_label"]),
                "implementation": {
                    "expected_behavior": [
                        f"Use the revision identified for {entry['name']}.",
                        "Preserve separate evidence for source code, model weights, portable export, target compilation, and hardware execution.",
                        "Record uncertainty explicitly and block promotion when required evidence is absent.",
                    ],
                    "constraints": [
                        "Do not infer a license, weight license, supported operator, or target capability from an architecture name.",
                        "Do not add optional framework dependencies to the Model Studio core environment.",
                    ],
                    "expected_files": [entry["specification"], "docs/architectures/registry/architectures.json"],
                },
                "interfaces": {"inputs": ["Pinned upstream source", "Architecture-specific evidence"], "outputs": ["Updated architecture spec", "Evidence-backed registry state"]},
                "failure_modes": ["upstream_missing", "license_unknown", "weight_terms_unknown", "contract_ambiguous", "export_unsupported", "target_capability_unknown"],
                "acceptance_criteria": [acceptance],
                "verification": {"unit_tests": [], "integration_tests": [], "hardware_required": hardware, "sdk_required": hardware and "Modalix" in entry["inventory_source_label"]},
                "estimated_scope": {"implementation_files": 0, "test_files": 0, "documentation_files": 1},
                "evidence_required": True,
            }
            tasks.append(task)
            entry["task_ids"].append(task_id)
            base_ids[suffix] = task_id
            prior = task_id
        for target in TARGETS:
            target_prior = prior
            for stage, label, hardware, sdk, objective, acceptance in TARGET_STAGES:
                task_id = f"MS-ARCH-TGT-{target_sequence:06d}"
                target_sequence += 1
                task = {
                    "id": task_id,
                    "title": f"{label}: {entry['name']} on {target}",
                    "repository": "model-studio",
                    "domain": "architecture_registry",
                    "subsystem": entry["family_id"],
                    "feature": f"target_{target.casefold()}_{stage}",
                    "target": target,
                    "status": "planned",
                    "priority": entry["priority_seed"],
                    "complexity": "medium" if stage in {"analyze", "quantization", "compile", "host"} else "large",
                    "dependencies": [target_prior] if target_prior else [],
                    "requirement_refs": [entry["id"]],
                    "specification_refs": [entry["specification"]],
                    "objective": objective.format(name=entry["name"], target=target),
                    "implementation": {
                        "expected_behavior": [
                            f"Use the exact {target} capability snapshot and toolchain relevant to this attempt.",
                            "Bind all outputs to the architecture revision, model/export digest, config, and target version.",
                            "Keep blocked, failed, and not-applicable distinct from passed.",
                        ],
                        "constraints": [
                            "Do not infer this target's support from ONNX or another accelerator.",
                            "Do not claim hardware execution from mock or host execution.",
                            "Do not silently fall back to a CPU or different target.",
                        ],
                        "expected_files": [entry["specification"], "docs/architectures/registry/architectures.json"],
                    },
                    "interfaces": {"inputs": ["Architecture artifact and digest", f"{target} capability/toolchain evidence", "Golden workload"], "outputs": [f"{target} stage report", "Updated per-target registry status"]},
                    "failure_modes": ["sdk_unavailable", "target_unsupported", "toolchain_mismatch", "operator_unsupported", "quantization_accuracy_failure", "host_numerical_mismatch", "device_unavailable", "performance_target_miss", "qualification_policy_failure"],
                    "acceptance_criteria": [acceptance],
                    "verification": {"unit_tests": [], "integration_tests": [], "hardware_required": hardware, "sdk_required": sdk},
                    "estimated_scope": {"implementation_files": 0, "test_files": 0, "documentation_files": 1},
                    "evidence_required": True,
                }
                tasks.append(task)
                entry["task_ids"].append(task_id)
                target_prior = task_id
    return tasks


def make_block_tasks() -> list[dict]:
    stages = [
        ("contract", "Specify mathematical and tensor contract", "Define constructor fields, operation order/equations, axis semantics, shape formula, defaults, legal ranges, and invalid inputs.", "The versioned block spec includes explicit inputs/outputs, shape calculation, edge cases, parameter count, and rejected configs."),
        ("implementation", "Implement the reusable PyTorch block", "Implement `{block}` as a reusable module under the proposed `src/model_studio/blocks/` boundary with stable config and serialization behavior.", "The block builds from strict config, has no optional framework import, and matches its declared forward contract."),
        ("numerical", "Verify shape, numerical, and gradient behavior", "Add boundary-shape, fixed-reference, finite-value, and gradient checks for `{block}` including masks/state behavior where applicable.", "Tests cover legal/illegal dimensions and compare outputs/gradients to the pinned reference or mathematical reference within declared tolerances."),
        ("serialization", "Verify config and checkpoint round-trip", "Verify versioned config round-trip, deterministic state-dict save/load, migration behavior, and informative missing/unexpected key reporting for `{block}`.", "Round-tripped parameters and outputs match; incompatible schema/checkpoint inputs fail with actionable errors."),
        ("portable", "Verify portable export and quantization behavior", "Export `{block}` in its declared fixed/dynamic shape profile, inspect graph ops, compare independent runtime outputs, and assess supported quantization patterns.", "Export/parity evidence records opset/runtime, input/output contracts, numeric error, unsupported ops, and quantization constraints."),
        ("target", "Record target operator compatibility", "Map `{block}` operations, shapes, layout, dtype, precision, and fusion assumptions against LiteRT, TensorRT, Hailo, and Modalix evidence.", "Each target is marked supported/unsupported/unverified with cited toolchain evidence; no block inherits architecture or accelerator support."),
    ]
    tasks: list[dict] = []
    sequence = 1
    for block in BLOCK_COMPONENTS:
        prior = None
        block_id = f"ms.block.{block}"
        for feature, label, objective, acceptance in stages:
            task_id = f"MS-ARCH-BLOCK-{sequence:06d}"
            sequence += 1
            tasks.append({
                "id": task_id,
                "title": f"{label}: {block.replace('_', ' ')}",
                "repository": "model-studio",
                "domain": "reusable_blocks",
                "subsystem": block_id,
                "feature": feature,
                "status": "planned",
                "priority": "P0" if block in {"linear", "conv1d", "conv2d", "residual_block", "batch_layer_group_normalization", "activation_functions"} else "P1",
                "complexity": "small" if feature in {"contract", "serialization"} else "medium",
                "dependencies": [prior] if prior else [],
                "requirement_refs": [block_id],
                "specification_refs": ["docs/architectures/REUSABLE_BLOCK_CATALOG.md", "docs/architectures/specifications/FOUNDATIONAL_NATIVE_MODELS.md"],
                "objective": objective.format(block=block.replace("_", " ")),
                "implementation": {
                    "expected_behavior": ["Use declared dimensions and reject invalid construction inputs early.", "Keep shape inference and forward semantics consistent.", "Record optional backend and target constraints without importing SDKs into the core."],
                    "constraints": ["Do not silently reshape, cast, transpose, or broadcast outside the declared contract.", "Do not mark export or target support from successful eager execution alone."],
                    "expected_files": ["src/model_studio/blocks/", "tests/unit/blocks/", "docs/architectures/REUSABLE_BLOCK_CATALOG.md"],
                },
                "interfaces": {"inputs": ["Validated block config", "Tensor contract"], "outputs": ["PyTorch module", "Shape/cost metadata", "Evidence report"]},
                "failure_modes": ["invalid_shape", "unsupported_dtype", "numerical_instability", "gradient_mismatch", "serialization_mismatch", "export_unsupported", "target_unknown"],
                "acceptance_criteria": [acceptance],
                "verification": {"unit_tests": [], "integration_tests": [], "hardware_required": feature == "target", "sdk_required": feature == "target"},
                "estimated_scope": {"implementation_files": 1 if feature == "implementation" else 0, "test_files": 1 if feature in {"numerical", "serialization", "portable"} else 0, "documentation_files": 1},
                "evidence_required": True,
            })
            prior = task_id
    return tasks


def main() -> None:
    entries = parse_inventory()
    tasks = make_tasks(entries)
    block_tasks = make_block_tasks()
    REGISTRY.parent.mkdir(parents=True, exist_ok=True)
    TASKS.parent.mkdir(parents=True, exist_ok=True)
    REGISTRY.write_text(json.dumps({"schema_version": 1, "inventory_entries": len(entries), "architectures": entries}, indent=2) + "\n", encoding="utf-8")
    TASKS.write_text("".join(json.dumps(task, ensure_ascii=False) + "\n" for task in tasks), encoding="utf-8")
    (ROOT / "docs/tasks/domains/reusable_blocks.jsonl").write_text("".join(json.dumps(task, ensure_ascii=False) + "\n" for task in block_tasks), encoding="utf-8")
    task_lookup = {task["id"]: task for task in tasks}

    groups: dict[int, list[dict]] = {}
    for entry in entries:
        number = int(entry["family_id"].rsplit(".", 1)[1])
        groups.setdefault(number, []).append(entry)
    CHECKLISTS.mkdir(parents=True, exist_ok=True)
    FAMILY_SPECS.mkdir(parents=True, exist_ok=True)
    family_index = []
    for number, models in groups.items():
        family = models[0]["family"]
        family_slug = slug(family)
        spec_path = Path("docs/architectures/specifications/families") / f"{number:02d}-{family_slug}.md"
        models[0]["specification"] = spec_path.as_posix()
        # Keep every row in the family linked to this one family-level specification.
        for item in models:
            item["specification"] = spec_path.as_posix()
        checklist = CHECKLISTS / f"architecture-{number:02d}-{family_slug}.md"
        checklist_lines = [f"# {family} architecture evidence checklist", "", "Generated from `registry/architectures.json` source inventory and canonical task records. Check a task only after attaching evidence.", ""]
        for item in models:
            checklist_lines.extend([f"## {item['name']} (`{item['id']}`)", "", f"Suggested source: {item['inventory_source_label']} · seed priority: {item['priority_seed']} · status: not verified", ""])
            for task_id in item["task_ids"]:
                record = task_lookup[task_id]
                checklist_lines.append(f"- [ ] `{task_id}` {record['title']}")
            checklist_lines.append("")
        checklist.write_text("\n".join(checklist_lines).rstrip() + "\n", encoding="utf-8")
        family_lines = [
            f"# {family}", "", f"Family ID: `{models[0]['family_id']}`. This document defines the specification gate for {len(models)} inventory rows; it does not assert that any row is implemented or supported.", "",
            "## Required architecture-specific specification", "",
            "For each row, record the pinned source path/revision and exact module operations; constructor/config fields and constraints; parameter and shape formulas; input/output tensor names, axes, dtype, layout and dynamic dimensions; task/modality and data-loader rules; preprocessing/augmentation/postprocessing; initialization, losses, optimizer and training recipe; evaluation metrics; checkpoint mapping; surgery/pruning; quantization/calibration/distillation; NAS search bounds; ONNX/LiteRT/TensorRT/Hailo/Modalix export and operator analysis; numerical/gradient/performance tests; failure behavior; and acceptance criteria.", "",
            "Do not fill values from memory when the pinned implementation or paper is available for inspection. Unknown is a valid state and blocks promotion.", "",
            "## Inventory rows", "", "| ID | Name | Suggested implementation | Priority seed | Current evidence state |", "|---|---|---|---|---|"]
        for item in models:
            family_lines.append(f"| `{item['id']}` | {item['name']} | {item['inventory_source_label']} | {item['priority_seed']} | {item['source_review_status']} |")
        family_lines.extend(["", "## Task queue", "", f"See [{checklist.name}](../../../tasks/generated/{checklist.name}) for the human checklist and [canonical task records](../../../tasks/domains/architecture_registry.jsonl).", ""])
        family_doc = ROOT / spec_path
        existing = family_doc.read_text(encoding="utf-8") if family_doc.exists() else ""
        if not family_doc.exists() or "<!-- GENERATED_ARCH_FAMILY_SPEC -->" in existing:
            family_doc.write_text("<!-- GENERATED_ARCH_FAMILY_SPEC -->\n" + "\n".join(family_lines), encoding="utf-8")
        family_index.append({"family_id": models[0]["family_id"], "family": family, "entries": len(models), "checklist": checklist.relative_to(ROOT).as_posix(), "specification": spec_path.as_posix()})

    # Re-write the registry after adding task IDs and family specification paths.
    REGISTRY.write_text(json.dumps({"schema_version": 1, "inventory_entries": len(entries), "architectures": entries}, indent=2) + "\n", encoding="utf-8")
    block_checklist = CHECKLISTS / "reusable-blocks.md"
    block_lines = ["# Reusable block implementation checklist", "", "Generated from canonical `docs/tasks/domains/reusable_blocks.jsonl` records. Check only after attaching evidence.", ""]
    for block in BLOCK_COMPONENTS:
        block_id = f"ms.block.{block}"
        records = [task for task in block_tasks if task["subsystem"] == block_id]
        block_lines.extend([f"## {block.replace('_', ' ')} (`{block_id}`)", ""])
        block_lines.extend(f"- [ ] `{task['id']}` {task['title']}" for task in records)
        block_lines.append("")
    block_checklist.write_text("\n".join(block_lines).rstrip() + "\n", encoding="utf-8")
    (CHECKLISTS / "README.md").write_text("# Generated architecture checklists\n\nThese family shards mirror canonical task records; edit the JSONL task records, not generated Markdown. Each checkbox remains open until evidence is recorded.\n\n" + "\n".join(f"- [{item['family']}]({Path(item['checklist']).name}) — {item['entries']} architectures" for item in family_index) + f"\n- [Reusable blocks](reusable-blocks.md) — {len(BLOCK_COMPONENTS)} components\n", encoding="utf-8")
    index_domains = [
        {"id": "architecture_registry", "repository": "model-studio", "canonical_records": "docs/tasks/domains/architecture_registry.jsonl", "generated_checklists": [item["checklist"] for item in family_index], "families": family_index},
        {"id": "reusable_blocks", "repository": "model-studio", "canonical_records": "docs/tasks/domains/reusable_blocks.jsonl", "generated_checklists": [block_checklist.relative_to(ROOT).as_posix()], "component_count": len(BLOCK_COMPONENTS)},
    ]
    (ROOT / "docs/tasks/index.json").write_text(json.dumps({"schema_version": 1, "task_count": len(tasks) + len(block_tasks), "architecture_task_count": len(tasks), "architecture_count": len(entries), "reusable_block_task_count": len(block_tasks), "reusable_component_count": len(BLOCK_COMPONENTS), "domains": index_domains}, indent=2) + "\n", encoding="utf-8")
    graph = {task["id"]: task["dependencies"] for task in tasks + block_tasks}
    (ROOT / "docs/tasks/dependency_graph.json").write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")
    (ROOT / "docs/tasks/coverage_matrix.json").write_text(json.dumps({"inventory_architectures": len(entries), "architecture_tasks": len(tasks), "tasks_per_architecture": len(entries[0]["task_ids"]), "targets": list(TARGETS), "target_stages_per_target": len(TARGET_STAGES), "reusable_components": len(BLOCK_COMPONENTS), "reusable_block_tasks": len(block_tasks), "canonical_task_count": len(tasks) + len(block_tasks), "by_priority": dict(Counter(item["priority_seed"] for item in entries)), "by_family": {item["family_id"]: {"name": item["family"], "architectures": sum(1 for row in entries if row["family_id"] == item["family_id"]), "tasks": len(entries[0]["task_ids"]) * sum(1 for row in entries if row["family_id"] == item["family_id"])} for item in entries}}, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Master Architecture Catalog", "",
        f"The supplied inventory seeds **{len(entries)} entries** across 24 families. It is a scope inventory, not an implementation or compatibility claim. Registry records are the canonical machine-readable index.", "",
        "## Status semantics", "",
        "`not-reviewed` means the source has not been inspected at the pinned revision. `not-verified` means no valid execution evidence is recorded. Compilation, host execution, physical hardware execution, performance, and production qualification are independent gates.", "",
    ]
    grouped: dict[str, list[dict]] = {}
    for entry in entries:
        grouped.setdefault(entry["family"], []).append(entry)
    for family, models in grouped.items():
        lines.extend([f"## {family}", "", "| Stable ID | Architecture | Inventory source suggestion | Priority | Strategy candidate | Evidence status |", "|---|---|---|---|---|---|"])
        for item in models:
            lines.append(f"| `{item['id']}` | {item['name']} | {item['inventory_source_label']} | {item['priority_seed']} | {item['implementation_strategy_candidate']} | {item['source_review_status']} |")
        lines.append("")
    CATALOG.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print(f"generated {len(entries)} registry entries, {len(tasks)} per-architecture tasks, and {len(block_tasks)} reusable-block tasks in {len(groups)} family shards")


if __name__ == "__main__":
    main()
