import json

import numpy as np
import torch
from PIL import Image

from model_studio.data import (
    COCODetectionDataset,
    ImageMaskDataset,
    SigMFDataset,
    SyntheticDataModule,
    detection_collate,
)


def test_synthetic_task_dataloaders():
    for task in (
        "classification",
        "detection",
        "segmentation",
        "reconstruction",
        "language_modeling",
    ):
        dm = SyntheticDataModule(
            task=task,
            batch_size=2,
            train_size=4,
            val_size=2,
            image_size=32,
            num_classes=3,
            sequence_length=8,
        )
        dm.setup("fit")
        batch = next(iter(dm.train_dataloader()))
        if task == "classification":
            assert batch[0].shape == (2, 3, 32, 32)
        elif task == "detection":
            assert batch["image"].shape == (2, 3, 32, 32)
            assert len(batch["boxes"]) == 2
        elif task == "segmentation":
            assert batch[1].shape == (2, 32, 32)
        elif task == "reconstruction":
            assert batch[0].shape == batch[1].shape
        else:
            assert batch["input_ids"].shape == (2, 8)


def test_cpu_data_loader_does_not_probe_cuda(monkeypatch):
    def unexpected_cuda_probe():
        raise AssertionError("Data loader should use the configured pin_memory value")

    monkeypatch.setattr(torch.cuda, "is_available", unexpected_cuda_probe)
    dm = SyntheticDataModule(task="classification", batch_size=2, train_size=4, val_size=2)
    dm.setup("fit")
    images, labels = next(iter(dm.train_dataloader()))
    assert images.shape[0] == labels.shape[0] == 2


def test_coco_box_normalization_and_variable_target_collation(tmp_path):
    (tmp_path / "images").mkdir()
    Image.new("RGB", (20, 10), "white").save(tmp_path / "images" / "one.png")
    annotation = {
        "images": [{"id": 1, "file_name": "one.png", "width": 20, "height": 10}],
        "categories": [{"id": 7, "name": "person"}],
        "annotations": [
            {
                "id": 1,
                "image_id": 1,
                "category_id": 7,
                "bbox": [2, 1, 8, 4],
                "area": 32,
                "iscrowd": 0,
            }
        ],
    }
    ann_path = tmp_path / "instances.json"
    ann_path.write_text(json.dumps(annotation))
    sample = COCODetectionDataset(tmp_path / "images", ann_path, image_size=16)[0]
    assert sample["image"].shape == (3, 16, 16)
    assert torch.allclose(sample["boxes"][0], torch.tensor([0.1, 0.1, 0.5, 0.5]))
    batch = detection_collate(
        [sample, {**sample, "boxes": torch.zeros(0, 4), "labels": torch.zeros(0, dtype=torch.long)}]
    )
    assert batch["image"].shape[0] == 2 and batch["boxes"][1].shape == (0, 4)


def test_segmentation_image_and_mask_pair(tmp_path):
    image_dir, mask_dir = tmp_path / "images", tmp_path / "masks"
    image_dir.mkdir()
    mask_dir.mkdir()
    Image.new("RGB", (8, 8), "red").save(image_dir / "a.png")
    Image.fromarray(np.pad(np.ones((4, 4), dtype=np.uint8), 2)).save(mask_dir / "a.png")
    image, mask = ImageMaskDataset(image_dir, mask_dir, image_size=16)[0]
    assert image.shape == (3, 16, 16)
    assert mask.shape == (16, 16) and set(mask.unique().tolist()) == {0, 1}


def test_sigmf_complex_windows_and_string_label_mapping(tmp_path):
    samples = (np.arange(128, dtype=np.float32) + 1j * np.arange(128, dtype=np.float32)).astype(
        "<c8"
    )
    samples.tofile(tmp_path / "capture.sigmf-data")
    meta = {
        "global": {"core:datatype": "cf32_le"},
        "annotations": [
            {"core:sample_start": 0, "core:sample_count": 64, "core:label": "BPSK"},
            {"core:sample_start": 64, "core:sample_count": 64, "core:label": "QPSK"},
        ],
    }
    meta_path = tmp_path / "capture.sigmf-meta"
    meta_path.write_text(json.dumps(meta))
    dataset = SigMFDataset(meta_path, window_samples=32, stride=32)
    iq, label = dataset[0]
    assert iq.shape == (2, 32) and torch.isfinite(iq).all()
    assert dataset.index_to_label[int(label)] == "BPSK"
    assert len(dataset) == 4
