# Handover: Floconnex Installer Guide and User Guide

Branch `docs/floconnex-guides-baseline` (from `Product-Release-2026`). State on 2026-12-12: both guides written to the
style brief, two review rounds applied, pictures mostly from the shipped apps and the 0.10.12 panel simulator.

## What is here

| Path | What |
|---|---|
| `docs/Floconnex/pdf-toolkit/guides-src/installer.src.md`, `user.src.md` | **The sources. Edit these.** Figures are referenced by name (`Figure @name`); numbers are generated. |
| `docs/Floconnex/Floconnex Installer Guide.md`, `Floconnex User Guide.md` | Generated website pages (Docusaurus). Do not edit by hand. |
| `docs/Floconnex/pdfs/` | PDF, A4 and A5 (customer hand-out). |
| `docs/Floconnex/docx/` | DOCX, A4 and A5. |
| `docs/Floconnex/img/orig/` | Raw screenshots (`lcd/` panel 1024x600, `app/` phone 1080x2400). |
| `docs/Floconnex/img/fig/` | Generated figures (callouts, blur, device frame). Do not edit by hand. |
| `docs/Floconnex/pdf-toolkit/annotate/figures.toml` | Per figure: source shot, callout positions, blur/crop boxes. |
| `docs/Floconnex/pdf-toolkit/annotate/annotate.py` | Draws callouts (navy, max 4), blurs QR / Panel ID / IPs, adds the device frame. `--grid` helps place callouts. |
| `docs/Floconnex/pdf-toolkit/annotate/settings_map.py` | Draws the Settings map (Appendix B). |
| `docs/Floconnex/pdf-toolkit/annotate/sim_shots.py` | Captures panel screens from the firmware simulator (`lcd-os-sim`). |
| `docs/Floconnex/pdf-toolkit/floconnex-skin.css` | Brand: Manrope, Floconnex navy, At a glance cards, page flow. |
| `src/css/custom.css` (end of file) | Website: callouts, At a glance, scroll/hover motion (Floconnex pages only, off with reduced motion). |
| `FLOCONNEX-REVIEW-NOTES.md` | Older review notes and the TBC list (see "Open items" below for the current state). |

## Build

Needs Python 3.12 with weasyprint, python-docx, pymupdf, pillow, pypandoc_binary (pandoc 3.9). The scripts expect a venv at
`docs/Floconnex/pdf-toolkit/.venv` (git-ignored; a symlink is fine) with `pandoc` in its `bin/`.

```bash
docs/Floconnex/pdf-toolkit/make-guides.sh    # numbers figures, draws figures, builds PDF A4/A5 + DOCX A4/A5
yarn install && yarn build                   # website (yarn 1.22.22, as in package.json)
```

Known site-build issue on Linux, not from this branch: `docs/LoraLink/UART user manual.md` references 9 images as `.png`
while the files are `.PNG` (commit 44fc750). Fix the case or the build stops on case-sensitive file systems.

## Workflow for a change

1. Edit the `.src.md` (style: task titles as verbs, bold action then result, picture after the step, one Note/Important/Warning
   per section, "If something goes wrong" table per task).
2. New or changed picture: put the raw shot in `img/orig/`, add or update its entry in `figures.toml`
   (`annotate.py img --grid SRC OUT` writes a 50 px grid to find positions), blur every QR, Panel ID, IP and real device address.
3. Run `make-guides.sh`, look at the PDF pages, then `yarn build`.

## Open items

- **Panel re-shoots N01-N28** (requested from the Floconnex coordinator session, to come from the 0.10.13 wording build with
  neutral data: Home-WiFi, Sample User, Laundry, A1B2C3D4). They replace panel figures that still show test names
  (TestLeak, BenchFakeValve, "Sim water meter", John Smith on the Linked screen, real neighbour SSIDs on Wi-Fi).
- **0.10.13 changes** marked `[UPDATED-IN-0.10.13]` in the sources (About / software update card redesign): re-shoot
  About (P01/P03) from a real panel and update the wording.
- **TBC items in the text** (need product / PO answers): TBC-01 kit photo, 02 Wi-Fi bands, 03 mounting, 04 store links,
  06-09 sensor and valve fitting text + photos, 10 support contact (also back cover), 16 radio distance, 20 hand-over code,
  21 battery replacement, 22 trademark owner (back cover), 24 where the installer password is set, 27 emergency line.
- Cover subtitle is "December 2026" (`pdf-toolkit/project.toml`); set the real document version before release.
- The repo is **public** (GitHub Pages deploys on a version tag from `master`). Merge and tag only when the PO approves the content.

## Sources of truth used

Panel firmware `NubeIO/allianz-dashboard-lcd-firmware` (0.10.12, simulator `lcd-os-sim`), Floconnex app
`NubeIO/allianz-home-app` (main 7f6cbf1e), Floconnex Installer `NubeIO/allianz-installer-app` (main baa2ccf2), tester kit
v10.11 docs (first run, installer QR, OTA guide). Product wording bugs found while writing go to the product teams to be fixed
first; the guides then follow the fixed wording.
