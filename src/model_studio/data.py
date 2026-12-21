"""Reusable Lightning data modules and small reference datasets."""

from __future__ import annotations

import json
from pathlib import Path

import lightning.pytorch as pl
import numpy as np
import torch
from PIL import Image
from torch import Tensor
from torch.nn import functional as F
from torch.utils.data import DataLoader, Dataset


def _loader(
    dataset,
    batch_size: int,
    shuffle: bool = False,
    workers: int = 0,
    collate_fn=None,
    pin_memory: bool = False,
):
    return DataLoader(
        dataset,
        batch_size=batch_size,
        shuffle=shuffle,
        num_workers=workers,
        pin_memory=pin_memory,
        persistent_workers=workers > 0,
        collate_fn=collate_fn,
    )


class SyntheticImageDataset(Dataset):
    """Deterministic colored-bar images so smoke tests have a learnable target."""

    def __init__(
        self, length: int, size: int = 32, classes: int = 3, channels: int = 3, seed: int = 11
    ):
        self.length, self.size, self.classes, self.channels, self.seed = (
            length,
            size,
            classes,
            channels,
            seed,
        )

    def __len__(self):
        return self.length

    def __getitem__(self, index):
        label = index % self.classes
        gen = torch.Generator().manual_seed(self.seed + index)
        image = torch.rand(self.channels, self.size, self.size, generator=gen) * 0.08
        channel = label % self.channels
        start = (label * max(1, self.size // self.classes)) % self.size
        image[channel, :, start : min(self.size, start + max(2, self.size // self.classes))] += 0.85
        return image.clamp_(0, 1), torch.tensor(label, dtype=torch.long)


class SyntheticSegmentationDataset(Dataset):
    def __init__(self, length: int, size: int = 32, classes: int = 3, seed: int = 21):
        self.length, self.size, self.classes, self.seed = length, size, classes, seed

    def __len__(self):
        return self.length

    def __getitem__(self, index):
        gen = torch.Generator().manual_seed(self.seed + index)
        mask = torch.zeros(self.size, self.size, dtype=torch.long)
        side = max(3, self.size // (self.classes + 1))
        for cls in range(1, self.classes):
            x = (index * 3 + cls * 7) % max(1, self.size - side)
            y = (index * 5 + cls * 11) % max(1, self.size - side)
            mask[y : y + side, x : x + side] = cls
        image = F.one_hot(mask, num_classes=self.classes).permute(2, 0, 1).float()
        image = (
            image * 0.8 + torch.rand(self.classes, self.size, self.size, generator=gen) * 0.15
        ).clamp(0, 1)
        return image, mask


class SyntheticDetectionDataset(Dataset):
    def __init__(self, length: int, size: int = 64, classes: int = 3):
        self.length, self.size, self.classes = length, size, classes

    def __len__(self):
        return self.length

    def __getitem__(self, index):
        cls = index % self.classes
        image = torch.zeros(3, self.size, self.size)
        x0, y0, w, h = 0.12 + (index % 3) * 0.08, 0.18 + (index % 2) * 0.1, 0.32, 0.3
        x1, y1 = min(x0 + w, 0.98), min(y0 + h, 0.98)
        xlo, ylo = int(x0 * self.size), int(y0 * self.size)
        xhi, yhi = max(xlo + 1, int(x1 * self.size)), max(ylo + 1, int(y1 * self.size))
        image[cls % 3, ylo:yhi, xlo:xhi] = 1
        return {
            "image": image,
            "boxes": torch.tensor([[x0, y0, x1, y1]], dtype=torch.float32),
            "labels": torch.tensor([cls]),
        }


class SyntheticDenoisingDataset(Dataset):
    def __init__(
        self, length: int, size: int = 32, channels: int = 3, seed: int = 31, noise: float = 0.25
    ):
        self.length, self.size, self.channels, self.seed, self.noise = (
            length,
            size,
            channels,
            seed,
            noise,
        )

    def __len__(self):
        return self.length

    def __getitem__(self, index):
        gen = torch.Generator().manual_seed(self.seed + index)
        clean = torch.zeros(self.channels, self.size, self.size)
        y, x = (index * 3) % self.size, (index * 5) % self.size
        clean[:, y : y + max(2, self.size // 6), :] = 0.8
        clean[:, :, x : x + max(2, self.size // 8)] += 0.2
        clean.clamp_(0, 1)
        noisy = (clean + torch.randn(clean.shape, generator=gen) * self.noise).clamp(0, 1)
        return noisy, clean


class SyntheticTextDataset(Dataset):
    def __init__(self, length: int, sequence_length: int = 32, vocab_size: int = 258):
        self.length, self.sequence_length, self.vocab_size = length, sequence_length, vocab_size

    def __len__(self):
        return self.length

    def __getitem__(self, index):
        base = (index % 16) + 2
        ids = torch.tensor(
            [(base + j % 4) % self.vocab_size for j in range(self.sequence_length + 1)]
        )
        return {"input_ids": ids[:-1], "labels": ids[1:]}


def detection_collate(batch):
    return {
        "image": torch.stack([s["image"] for s in batch]),
        "boxes": [s["boxes"] for s in batch],
        "labels": [s["labels"] for s in batch],
    }


class SyntheticDataModule(pl.LightningDataModule):
    def __init__(
        self,
        task: str = "classification",
        batch_size: int = 8,
        train_size: int = 64,
        val_size: int = 24,
        image_size: int = 32,
        num_classes: int = 3,
        channels: int = 3,
        sequence_length: int = 32,
        num_workers: int = 0,
        pin_memory: bool = False,
    ):
        super().__init__()
        self.save_hyperparameters()

    def setup(self, stage: str | None = None):
        h = self.hparams
        if h.task not in {
            "classification",
            "segmentation",
            "detection",
            "reconstruction",
            "language_modeling",
        }:
            raise ValueError(f"unsupported synthetic task: {h.task}")

        def create_dataset(length, seed):
            if h.task == "classification":
                return SyntheticImageDataset(length, h.image_size, h.num_classes, h.channels, seed)
            if h.task == "segmentation":
                return SyntheticSegmentationDataset(length, h.image_size, h.num_classes, seed)
            if h.task == "detection":
                return SyntheticDetectionDataset(length, h.image_size, h.num_classes)
            if h.task == "reconstruction":
                return SyntheticDenoisingDataset(length, h.image_size, h.channels, seed)
            return SyntheticTextDataset(length, h.sequence_length)

        self.train_dataset = create_dataset(h.train_size, 101)
        self.val_dataset = create_dataset(h.val_size, 1001)

    def train_dataloader(self):
        collate = detection_collate if self.hparams.task == "detection" else None
        return _loader(
            self.train_dataset,
            self.hparams.batch_size,
            True,
            self.hparams.num_workers,
            collate,
            self.hparams.pin_memory,
        )

    def val_dataloader(self):
        collate = detection_collate if self.hparams.task == "detection" else None
        return _loader(
            self.val_dataset,
            self.hparams.batch_size,
            False,
            self.hparams.num_workers,
            collate,
            self.hparams.pin_memory,
        )


class COCODetectionDataset(Dataset):
    """COCO instances JSON reader; returns normalized xyxy boxes and contiguous category IDs."""

    def __init__(
        self,
        image_dir: str | Path,
        annotation_file: str | Path,
        image_size: int = 640,
        category_ids: list[int] | None = None,
    ):
        self.root, self.image_size = Path(image_dir), image_size
        data = json.loads(Path(annotation_file).read_text())
        cats = sorted(data.get("categories", []), key=lambda x: x["id"])
        selected = [c["id"] for c in cats if category_ids is None or c["id"] in category_ids]
        self.cat_to_idx = {cat_id: idx for idx, cat_id in enumerate(selected)}
        self.idx_to_name = {
            self.cat_to_idx[c["id"]]: c["name"] for c in cats if c["id"] in self.cat_to_idx
        }
        self.images = {int(x["id"]): x for x in data["images"]}
        self.anns: dict[int, list] = {image_id: [] for image_id in self.images}
        for ann in data.get("annotations", []):
            if not ann.get("iscrowd", 0) and ann["category_id"] in self.cat_to_idx:
                self.anns[int(ann["image_id"])].append(ann)
        self.ids = sorted(self.images)

    def __len__(self):
        return len(self.ids)

    def __getitem__(self, idx):
        info = self.images[self.ids[idx]]
        with Image.open(self.root / info["file_name"]) as im:
            w0, h0 = im.size
            im = im.convert("RGB").resize(
                (self.image_size, self.image_size), Image.Resampling.BILINEAR
            )
            image = torch.from_numpy(np.asarray(im).copy()).permute(2, 0, 1).float() / 255
        boxes, labels = [], []
        for ann in self.anns[self.ids[idx]]:
            x, y, w, h = ann["bbox"]
            boxes.append([x / w0, y / h0, (x + w) / w0, (y + h) / h0])
            labels.append(self.cat_to_idx[ann["category_id"]])
        return {
            "image": image,
            "boxes": torch.tensor(boxes, dtype=torch.float32).reshape(-1, 4),
            "labels": torch.tensor(labels, dtype=torch.long),
        }


class COCODetectionDataModule(pl.LightningDataModule):
    def __init__(
        self,
        image_dir: str,
        annotation_file: str,
        val_image_dir: str | None = None,
        val_annotation_file: str | None = None,
        image_size: int = 640,
        batch_size: int = 8,
        num_workers: int = 4,
        category_ids: list[int] | None = None,
        pin_memory: bool = False,
    ):
        super().__init__()
        self.save_hyperparameters()

    def setup(self, stage: str | None = None):
        h = self.hparams
        self.train_set = COCODetectionDataset(
            h.image_dir, h.annotation_file, h.image_size, h.category_ids
        )
        self.val_set = COCODetectionDataset(
            h.val_image_dir or h.image_dir,
            h.val_annotation_file or h.annotation_file,
            h.image_size,
            h.category_ids,
        )

    def train_dataloader(self):
        return _loader(
            self.train_set,
            self.hparams.batch_size,
            True,
            self.hparams.num_workers,
            detection_collate,
            self.hparams.pin_memory,
        )

    def val_dataloader(self):
        return _loader(
            self.val_set,
            self.hparams.batch_size,
            False,
            self.hparams.num_workers,
            detection_collate,
            self.hparams.pin_memory,
        )


class ImageMaskDataset(Dataset):
    def __init__(self, image_dir: str | Path, mask_dir: str | Path, image_size: int = 256):
        self.image_dir, self.mask_dir, self.image_size = Path(image_dir), Path(mask_dir), image_size
        self.images = sorted(
            p
            for p in self.image_dir.iterdir()
            if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".tif", ".tiff"}
        )

    def __len__(self):
        return len(self.images)

    def __getitem__(self, idx):
        path = self.images[idx]
        with Image.open(path) as im:
            im = im.convert("RGB").resize(
                (self.image_size, self.image_size), Image.Resampling.BILINEAR
            )
            image = torch.from_numpy(np.asarray(im).copy()).permute(2, 0, 1).float() / 255
        with Image.open(self.mask_dir / path.name) as im:
            im = im.resize((self.image_size, self.image_size), Image.Resampling.NEAREST)
            mask = torch.from_numpy(np.asarray(im).copy()).long()
            if mask.ndim == 3:
                mask = mask[..., 0]
        return image, mask


class SegmentationDataModule(pl.LightningDataModule):
    def __init__(
        self,
        train_images: str,
        train_masks: str,
        val_images: str,
        val_masks: str,
        image_size: int = 256,
        batch_size: int = 8,
        num_workers: int = 4,
        pin_memory: bool = False,
    ):
        super().__init__()
        self.save_hyperparameters()

    def setup(self, stage: str | None = None):
        h = self.hparams
        self.train_set = ImageMaskDataset(h.train_images, h.train_masks, h.image_size)
        self.val_set = ImageMaskDataset(h.val_images, h.val_masks, h.image_size)

    def train_dataloader(self):
        return _loader(
            self.train_set,
            self.hparams.batch_size,
            True,
            self.hparams.num_workers,
            pin_memory=self.hparams.pin_memory,
        )

    def val_dataloader(self):
        return _loader(
            self.val_set,
            self.hparams.batch_size,
            False,
            self.hparams.num_workers,
            pin_memory=self.hparams.pin_memory,
        )


class SigMFDataset(Dataset):
    """SigMF capture windows labeled by core:label; output shape is (I/Q, samples)."""

    DTYPES = {
        "cf32_le": np.dtype("<c8"),
        "ci16_le": np.dtype("<i2"),
        "ci8": np.dtype("i1"),
        "cu8": np.dtype("u1"),
    }

    def __init__(
        self,
        meta_file: str | Path,
        window_samples: int = 1024,
        stride: int | None = None,
        label_to_index: dict[str, int] | None = None,
    ):
        self.meta_path, self.window_samples = Path(meta_file), window_samples
        self.stride = stride or window_samples
        meta = json.loads(self.meta_path.read_text())
        dtype_name = meta.get("global", {}).get("core:datatype", "cf32_le")
        if dtype_name not in self.DTYPES:
            raise ValueError(
                f"unsupported SigMF datatype {dtype_name!r}; supported: {sorted(self.DTYPES)}"
            )
        dtype = self.DTYPES[dtype_name]
        stem = self.meta_path.name.removesuffix(".sigmf-meta")
        self.data_path = self.meta_path.with_name(stem + ".sigmf-data")
        raw = np.fromfile(self.data_path, dtype=dtype)
        if np.issubdtype(dtype, np.complexfloating):
            signal = np.stack((raw.real, raw.imag), axis=0).astype(np.float32)
        else:
            if raw.size % 2:
                raise ValueError("SigMF interleaved I/Q data must contain an even sample count")
            scale = (
                127.5 if dtype == np.dtype("u1") else (32768.0 if dtype.itemsize == 2 else 128.0)
            )
            iq = raw.reshape(-1, 2).astype(np.float32)
            if dtype == np.dtype("u1"):
                iq -= 127.5
            signal = (iq / scale).T
        self.signal = torch.from_numpy(signal.copy())
        annotations = meta.get("annotations", [])
        raw_labels = [str(a.get("core:label", a.get("label", "0"))) for a in annotations]
        self.label_to_index = label_to_index or {
            name: i for i, name in enumerate(sorted(set(raw_labels)))
        }
        self.index_to_label = {index: name for name, index in self.label_to_index.items()}
        self.labels: list[tuple[int, int]] = []
        for ann in annotations:
            start = int(ann.get("core:sample_start", 0))
            end = min(
                start + int(ann.get("core:sample_count", self.window_samples)), self.signal.shape[1]
            )
            label_name = str(ann.get("core:label", ann.get("label", "0")))
            if label_name not in self.label_to_index:
                raise ValueError(
                    f"validation label {label_name!r} is absent from training label map"
                )
            label = self.label_to_index[label_name]
            for offset in range(start, end - self.window_samples + 1, self.stride):
                self.labels.append((offset, label))
        if not self.labels:
            raise ValueError(f"no complete labeled windows found in {self.meta_path}")

    def __len__(self):
        return len(self.labels)

    def __getitem__(self, index):
        start, label = self.labels[index]
        return self.signal[:, start : start + self.window_samples], torch.tensor(
            label, dtype=torch.long
        )


class SigMFDataModule(pl.LightningDataModule):
    def __init__(
        self,
        train_meta: str,
        val_meta: str,
        window_samples: int = 1024,
        stride: int | None = None,
        batch_size: int = 32,
        num_workers: int = 0,
        pin_memory: bool = False,
    ):
        super().__init__()
        self.save_hyperparameters()

    def setup(self, stage: str | None = None):
        h = self.hparams
        self.train_set = SigMFDataset(h.train_meta, h.window_samples, h.stride)
        self.val_set = SigMFDataset(
            h.val_meta, h.window_samples, h.stride, self.train_set.label_to_index
        )
        self.class_names = [
            self.train_set.index_to_label[i] for i in range(len(self.train_set.index_to_label))
        ]

    def train_dataloader(self):
        return _loader(
            self.train_set,
            self.hparams.batch_size,
            True,
            self.hparams.num_workers,
            pin_memory=self.hparams.pin_memory,
        )

    def val_dataloader(self):
        return _loader(
            self.val_set,
            self.hparams.batch_size,
            False,
            self.hparams.num_workers,
            pin_memory=self.hparams.pin_memory,
        )


class ByteTokenizer:
    """Byte tokenizer: pad=0, BOS=1, byte values shifted by two."""

    pad_id, bos_id, vocab_size = 0, 1, 258

    def encode(self, text: str, max_length: int) -> Tensor:
        values = [self.bos_id, *(b + 2 for b in text.encode("utf-8")[: max_length - 1])]
        return torch.tensor(values + [self.pad_id] * (max_length - len(values)), dtype=torch.long)

    def decode(self, ids: list[int]) -> str:
        return bytes(i - 2 for i in ids if i >= 2).decode("utf-8", errors="replace")


class TextFileDataset(Dataset):
    def __init__(self, path: str | Path, sequence_length: int = 128):
        self.sequence_length = sequence_length
        tokenizer = ByteTokenizer()
        self.tokens = torch.tensor([tokenizer.bos_id, *(b + 2 for b in Path(path).read_bytes())])
        self.starts = list(range(0, max(1, len(self.tokens) - sequence_length), sequence_length))

    def __len__(self):
        return len(self.starts)

    def __getitem__(self, idx):
        seq = self.tokens[self.starts[idx] : self.starts[idx] + self.sequence_length + 1]
        seq = F.pad(seq, (0, self.sequence_length + 1 - len(seq)))
        return {"input_ids": seq[:-1], "labels": seq[1:]}


class TextDataModule(pl.LightningDataModule):
    def __init__(
        self,
        train_file: str,
        val_file: str,
        sequence_length: int = 128,
        batch_size: int = 8,
        num_workers: int = 0,
        pin_memory: bool = False,
    ):
        super().__init__()
        self.save_hyperparameters()

    def setup(self, stage: str | None = None):
        h = self.hparams
        self.train_set, self.val_set = (
            TextFileDataset(h.train_file, h.sequence_length),
            TextFileDataset(h.val_file, h.sequence_length),
        )

    def train_dataloader(self):
        return _loader(
            self.train_set,
            self.hparams.batch_size,
            True,
            self.hparams.num_workers,
            pin_memory=self.hparams.pin_memory,
        )

    def val_dataloader(self):
        return _loader(
            self.val_set,
            self.hparams.batch_size,
            False,
            self.hparams.num_workers,
            pin_memory=self.hparams.pin_memory,
        )
