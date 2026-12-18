# License compatibility matrix

## Rules

- Keep source-code, pretrained weights, training data, tokenizer/assets, and trademarks as separate provenance/license records.
- A package license does not license a checkpoint, training corpus, generated output, or the architecture name.
- Copy only files whose applicable license and attribution are recorded. Preserve notices in each curated snapshot.
- Isolate incompatible or copyleft integrations behind a separately packaged process/plugin. Isolation does not itself resolve legal obligations; obtain legal review before distributing or offering a service.
- Unknown/mixed terms block redistribution and production promotion. Model Studio can still record a reference URL and use instructions without bundling the artifact.

## Existing local checkout evidence

| Source | Observed code license | Weights/assets | Planned handling |
|---|---|---|---|
| DINOv3 Lightning wrapper | MIT for wrapper repository only | Unverified; submodule and README weight URL are suspect | Workflow reference only; separately source actual upstream model and weights |
| Imagen PyTorch | MIT | Unverified | Optional isolated source snapshot; no weights bundled |
| `pl3dunet` | MIT | No pretrained artifact checked | Narrow shape reference; prefer maintained, separately reviewed implementation for production |
| Ultralytics | AGPL-3.0; separate commercial licensing route advertised | Unverified | Keep under `references/code/agpl/`; no proprietary-core import without approved path |
| TorchSig Models | MIT for selected source; dependency metadata includes AGPL-3.0 Ultralytics | Checkpoint/data terms unverified | Treat source license and transitive dependency obligations separately; isolate optional workflow and obtain licensing review |
| `vit-pytorch` | MIT for repo | Per-module pretrained weights unverified | Curate modules independently; this is a collection, not one canonical upstream |
| `x-transformers` | MIT for repo | No checkpoint terms implied | Optional building-block reference; not canonical named-LLM source |

## Inventory state

The 568-row registry initializes `source_license` and `pretrained_weight_license` independently as `not-verified`. This is deliberate. Do not change either field based only on the library label in the seed inventory. Store evidence URL, file path, revision, SPDX conclusion, exception, reviewer, and review date.
