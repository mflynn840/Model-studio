# Known limitations

- The architecture registry is derived from the supplied inventory. It is not an exhaustive upstream model registry and does not prove the upstream repository exists.
- Names such as “official,” “PyTorch,” and library labels are copied as inventory suggestions. They are not repository URLs, releases, code-license conclusions, or checkpoint-license conclusions.
- Strategy labels are candidate implementation boundaries only.
- The generated task set has 30,104 per-architecture records plus 216 reusable-block records. Together with the inherited checklist (1,645 stable-ID items and 22 unnumbered checkboxes), the current visible Model Studio total is 31,987, within 13 checkboxes of the approximate 32,000 target. Do not close this gap with count-only tasks.
- Local paper downloads cover selected foundational methods. They do not cover every catalog row, and paper source availability is not a blanket redistribution license.
- Eleven curated source snapshots and 17 paper PDFs are a foundational corpus only. They do not satisfy the request to resolve and download a code implementation and research citation for every inventory entry.
- No source implementation, training workflow, export, compilation, or hardware execution is certified by the docs alone.
- Model Studio references to Hailo, TensorRT, LiteRT, and Modalix are plans for independent target analysis; the exact hardware/toolchain matrix remains undiscovered.
