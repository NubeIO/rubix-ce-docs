# Allianz Home – insurance kit (pre-PoC trial) guides

Three customer guides for the Allianz pre-PoC trial kit (wall panel with built-in LoRa, MicroEdge on the water meter,
MicroEdge Optical on the electricity meter, leak disc, shut-off valve in demo mode).

| Guide | Source | PDFs |
|---|---|---|
| Installation Guide | `guides/Installation Guide.md` | `guides/pdfs/Installation Guide-A4.pdf`, `-A5.pdf` |
| User Guide | `guides/User Guide.md` | `guides/pdfs/User Guide-A4.pdf`, `-A5.pdf` |
| Plumbing Fitment Guide (draft) | `guides/Plumbing Fitment Guide.md` | `guides/pdfs/Plumbing Fitment Guide-A4.pdf`, `-A5.pdf` |

- Open items before v1.0: [`TBC.md`](TBC.md). Design notes: [`design/`](design/).
- This folder is outside `docs/`, so it is not part of the Docusaurus site.

## Build

Needs pandoc and a Python 3.11 venv with `weasyprint pymupdf pillow` in `guides/pdf-toolkit/.venv`.

```bash
cd insurance-kit/guides
python3 -m venv pdf-toolkit/.venv && pdf-toolkit/.venv/bin/pip install weasyprint pymupdf pillow   # once
pdf-toolkit/build.sh --a4
pdf-toolkit/build.sh --a5
```

Branding and guide list: `guides/pdf-toolkit/project.toml`. The Allianz logo is an interim trace; replace it with the
official SVG before anything leaves the trial.
