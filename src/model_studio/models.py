"""Compact, native starter architectures intended for extension and edge export.

The detector is a small anchor-free YOLO-style model, not an implementation of
Ultralytics YOLO. This keeps the native path permissively licensed and auditable.
"""

from __future__ import annotations

import torch
from torch import Tensor, nn
from torch.nn import functional as F


class ConvBNAct(nn.Sequential):
    def __init__(self, in_channels: int, out_channels: int, kernel: int = 3, stride: int = 1):
        super().__init__(
            nn.Conv2d(in_channels, out_channels, kernel, stride, kernel // 2, bias=False),
            nn.BatchNorm2d(out_channels),
            nn.SiLU(inplace=True),
        )


class ResidualBlock(nn.Module):
    def __init__(self, channels: int):
        super().__init__()
        self.layers = nn.Sequential(
            ConvBNAct(channels, channels, 3),
            nn.Conv2d(channels, channels, 3, padding=1, bias=False),
            nn.BatchNorm2d(channels),
        )
        self.act = nn.SiLU(inplace=True)

    def forward(self, x: Tensor) -> Tensor:
        return self.act(x + self.layers(x))


class CNNClassifier(nn.Module):
    def __init__(self, num_classes: int, in_channels: int = 3, width: int = 32):
        super().__init__()
        self.backbone = nn.Sequential(
            ConvBNAct(in_channels, width, 3, 2),
            ResidualBlock(width),
            ConvBNAct(width, width * 2, 3, 2),
            ResidualBlock(width * 2),
            ConvBNAct(width * 2, width * 4, 3, 2),
            ResidualBlock(width * 4),
            nn.AdaptiveAvgPool2d(1),
        )
        self.head = nn.Linear(width * 4, num_classes)

    def forward(self, x: Tensor) -> Tensor:
        return self.head(self.backbone(x).flatten(1))


class SignalCNNClassifier(nn.Module):
    """1D CNN for complex SigMF windows represented as two real I/Q channels."""

    def __init__(self, num_classes: int, in_channels: int = 2, width: int = 32):
        super().__init__()
        self.backbone = nn.Sequential(
            nn.Conv1d(in_channels, width, 7, stride=2, padding=3, bias=False),
            nn.BatchNorm1d(width),
            nn.GELU(),
            nn.Conv1d(width, width * 2, 5, stride=2, padding=2, bias=False),
            nn.BatchNorm1d(width * 2),
            nn.GELU(),
            ResidualBlock1D(width * 2),
            nn.Conv1d(width * 2, width * 4, 3, stride=2, padding=1),
            nn.GELU(),
            nn.AdaptiveAvgPool1d(1),
        )
        self.head = nn.Linear(width * 4, num_classes)

    def forward(self, x: Tensor) -> Tensor:
        return self.head(self.backbone(x).flatten(1))


class ResidualBlock1D(nn.Module):
    def __init__(self, channels: int):
        super().__init__()
        self.layers = nn.Sequential(
            nn.Conv1d(channels, channels, 3, padding=1, bias=False),
            nn.BatchNorm1d(channels),
            nn.GELU(),
            nn.Conv1d(channels, channels, 3, padding=1, bias=False),
            nn.BatchNorm1d(channels),
        )

    def forward(self, x: Tensor) -> Tensor:
        return F.gelu(x + self.layers(x))


class PatchTransformerClassifier(nn.Module):
    """Small ViT classifier with fixed image geometry for reproducible export."""

    def __init__(
        self,
        num_classes: int,
        image_size: int = 64,
        patch_size: int = 8,
        in_channels: int = 3,
        dim: int = 128,
        depth: int = 4,
        heads: int = 4,
    ):
        super().__init__()
        if image_size % patch_size:
            raise ValueError("image_size must be divisible by patch_size")
        side = image_size // patch_size
        self.patch = nn.Conv2d(in_channels, dim, patch_size, stride=patch_size)
        self.cls = nn.Parameter(torch.zeros(1, 1, dim))
        self.pos = nn.Parameter(torch.zeros(1, side * side + 1, dim))
        layer = nn.TransformerEncoderLayer(
            dim, heads, dim * 4, batch_first=True, norm_first=True, activation="gelu"
        )
        self.encoder = nn.TransformerEncoder(
            layer, depth, norm=nn.LayerNorm(dim), enable_nested_tensor=False
        )
        self.head = nn.Linear(dim, num_classes)
        nn.init.trunc_normal_(self.pos, std=0.02)
        nn.init.trunc_normal_(self.cls, std=0.02)

    def forward(self, x: Tensor) -> Tensor:
        x = self.patch(x).flatten(2).transpose(1, 2)
        cls = self.cls.expand(x.shape[0], -1, -1)
        return self.head(self.encoder(torch.cat((cls, x), dim=1) + self.pos)[:, 0])


class YOLOStyleDetector(nn.Module):
    """Single-scale, anchor-free dense detector producing normalized xywh cells."""

    def __init__(self, num_classes: int, in_channels: int = 3, width: int = 24):
        super().__init__()
        self.num_classes = num_classes
        self.backbone = nn.Sequential(
            ConvBNAct(in_channels, width, 3, 2),
            ConvBNAct(width, width * 2, 3, 2),
            ResidualBlock(width * 2),
            ConvBNAct(width * 2, width * 4, 3, 2),
            ResidualBlock(width * 4),
        )
        self.head = nn.Conv2d(width * 4, 5 + num_classes, 1)

    def forward(self, x: Tensor) -> Tensor:
        raw = self.head(self.backbone(x)).permute(0, 2, 3, 1)
        boxes = raw[..., :4].sigmoid()
        return torch.cat((boxes, raw[..., 4:]), dim=-1)


class UNet(nn.Module):
    def __init__(self, in_channels: int = 3, num_classes: int = 2, width: int = 24):
        super().__init__()
        self.enc1 = nn.Sequential(ConvBNAct(in_channels, width), ConvBNAct(width, width))
        self.enc2 = nn.Sequential(
            ConvBNAct(width, width * 2, 3, 2), ConvBNAct(width * 2, width * 2)
        )
        self.enc3 = nn.Sequential(
            ConvBNAct(width * 2, width * 4, 3, 2), ConvBNAct(width * 4, width * 4)
        )
        self.up2 = nn.Sequential(ConvBNAct(width * 6, width * 2), ConvBNAct(width * 2, width * 2))
        self.up1 = nn.Sequential(ConvBNAct(width * 3, width), ConvBNAct(width, width))
        self.out = nn.Conv2d(width, num_classes, 1)

    def forward(self, x: Tensor) -> Tensor:
        a = self.enc1(x)
        b = self.enc2(a)
        c = self.enc3(b)
        d = F.interpolate(c, size=b.shape[-2:], mode="bilinear", align_corners=False)
        d = self.up2(torch.cat((d, b), dim=1))
        d = F.interpolate(d, size=a.shape[-2:], mode="bilinear", align_corners=False)
        return self.out(self.up1(torch.cat((d, a), dim=1)))


class DenoisingConvAutoencoder(nn.Module):
    def __init__(self, in_channels: int = 3, width: int = 32):
        super().__init__()
        self.encoder = nn.Sequential(
            ConvBNAct(in_channels, width, 3, 2),
            ConvBNAct(width, width * 2, 3, 2),
            ConvBNAct(width * 2, width * 4, 3, 2),
        )
        self.decoder = nn.Sequential(
            nn.ConvTranspose2d(width * 4, width * 2, 4, 2, 1),
            nn.SiLU(),
            nn.ConvTranspose2d(width * 2, width, 4, 2, 1),
            nn.SiLU(),
            nn.ConvTranspose2d(width, in_channels, 4, 2, 1),
            nn.Sigmoid(),
        )

    def forward(self, x: Tensor) -> Tensor:
        return self.decoder(self.encoder(x))


class AttentionAutoencoder(nn.Module):
    def __init__(self, in_channels: int = 3, width: int = 32, heads: int = 4):
        super().__init__()
        self.encoder = nn.Sequential(
            ConvBNAct(in_channels, width, 3, 2),
            ConvBNAct(width, width * 2, 3, 2),
        )
        self.attn = nn.MultiheadAttention(width * 2, heads, batch_first=True)
        self.norm = nn.LayerNorm(width * 2)
        self.decoder = nn.Sequential(
            nn.ConvTranspose2d(width * 2, width, 4, 2, 1),
            nn.SiLU(),
            nn.ConvTranspose2d(width, in_channels, 4, 2, 1),
            nn.Sigmoid(),
        )

    def forward(self, x: Tensor) -> Tensor:
        z = self.encoder(x)
        b, c, h, w = z.shape
        tokens = z.flatten(2).transpose(1, 2)
        tokens = self.norm(tokens + self.attn(tokens, tokens, tokens, need_weights=False)[0])
        return self.decoder(tokens.transpose(1, 2).reshape(b, c, h, w))


class TinyCausalLM(nn.Module):
    """Decoder-only transformer for byte-token language-model experiments."""

    def __init__(
        self,
        vocab_size: int = 259,
        width: int = 128,
        heads: int = 4,
        layers: int = 4,
        max_length: int = 128,
    ):
        super().__init__()
        self.max_length = max_length
        self.token = nn.Embedding(vocab_size, width)
        self.position = nn.Embedding(max_length, width)
        block = nn.TransformerEncoderLayer(
            width, heads, width * 4, batch_first=True, norm_first=True
        )
        self.transformer = nn.TransformerEncoder(
            block, layers, norm=nn.LayerNorm(width), enable_nested_tensor=False
        )
        self.lm_head = nn.Linear(width, vocab_size, bias=False)
        self.lm_head.weight = self.token.weight

    def forward(self, input_ids: Tensor) -> Tensor:
        n, seq = input_ids.shape
        if seq > self.max_length:
            raise ValueError(f"sequence length {seq} exceeds configured maximum {self.max_length}")
        pos = torch.arange(seq, device=input_ids.device)
        h = self.token(input_ids) + self.position(pos)[None]
        mask = torch.triu(
            torch.ones(seq, seq, dtype=torch.bool, device=input_ids.device), diagonal=1
        )
        return self.lm_head(self.transformer(h, mask=mask))


MODEL_REGISTRY = {
    "cnn": CNNClassifier,
    "signal_cnn": SignalCNNClassifier,
    "vit": PatchTransformerClassifier,
    "yolo": YOLOStyleDetector,
    "unet": UNet,
    "denoising_autoencoder": DenoisingConvAutoencoder,
    "attention_autoencoder": AttentionAutoencoder,
    "llm": TinyCausalLM,
}


def build_model(name: str, **kwargs) -> nn.Module:
    try:
        return MODEL_REGISTRY[name](**kwargs)
    except KeyError as exc:
        raise ValueError(f"Unknown model {name!r}; choose from {sorted(MODEL_REGISTRY)}") from exc


def count_parameters(model: nn.Module, trainable_only: bool = False) -> int:
    return sum(p.numel() for p in model.parameters() if not trainable_only or p.requires_grad)


def load_transfer_weights(
    model: nn.Module, checkpoint: str, strict: bool = False
) -> tuple[list[str], list[str]]:
    """Load a plain state dict or Lightning checkpoint without optimizer state."""
    state = torch.load(checkpoint, map_location="cpu", weights_only=False)
    if "state_dict" in state:
        state = state["state_dict"]
        if any(key.startswith("student.") for key in state):
            state = {
                key.removeprefix("student."): value
                for key, value in state.items()
                if key.startswith("student.")
            }
        else:
            state = {key.removeprefix("model."): value for key, value in state.items()}
    missing, unexpected = model.load_state_dict(state, strict=strict)
    return list(missing), list(unexpected)


def freeze_module(module: nn.Module, frozen: bool = True) -> None:
    for parameter in module.parameters():
        parameter.requires_grad = not frozen
