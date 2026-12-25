# Handover: Floconnex User Guide

Branch `docs/floconnex-guides-baseline` (from `Product-Release-2026`). State on 2026-12-12: both guides written to the
style brief, two review rounds applied, pictures mostly from the shipped apps and the 0.10.12 panel simulator.

## What is here

| Path | What |
|---|---|
| `docs/Floconnex/pdf-toolkit/guides-src/user.src.md` | **The source. Edit this.** Figures are referenced by name (`Figure @name`); numbers are generated. The Installer Guide was removed on 2026-12-17: the Installer app is retired and the home owner links the panel, sets the radio channel and adds devices in the Floconnex app. |
| `docs/Floconnex/pdf-toolkit/guides-src/dev.src.md` | Source of the **Floconnex Developer Guide** ("For developers and bench testers"): generated page `docs/Floconnex/Floconnex Developer Guide.md`, PDFs and DOCX next to the User Guide's. Built by the same `make-guides.sh`. |
| `docs/Floconnex/Floconnex User Guide.md` | Generated website page (Docusaurus). Do not edit by hand. |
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
2. New or changed picture: put the raw shot in `img/orig/`, add or update its entry in `figures.toml`, blur every QR,
   Panel ID, IP and real device address, mask every password.
   - **Panel pictures come from the firmware simulator** (`pdf-toolkit/annotate/sim_shots.py`, one entry per shot). On a
     firmware checkout run `annotate/sim-neutral-data.sh <firmware dir>` first (local edits only, never committed: sample
     owner "Sample User", Panel ID `lcd-a0b1c2d3e4f5`, device addresses `A1C0B2D3` / `B4C0D5E6`, neutral Wi-Fi names),
     build `lcd-os-sim`, then `sim_shots.py <sim> <out> [names]`. Every shot is checked for real names, IDs and addresses
     (`leaks()`) and writes its layout to `annotate/layouts/<shot>.tsv`.
   - **Callouts by text:** in `figures.toml` a mark can name the text on screen, `["Next", 4]`; the number goes on the
     corner of the button that text sits on (options `right`, `above`, `below`, `on`, `text`, `#2`, `~`). A firmware change
     that moves a button moves its callout. `masks = [["Kitchen leak"]]` hides a text the same way.
   - **`crop = "dialog"`** keeps only the step's dialog (legible in print); in the source use
     `<img src={require("./img/fig/x.png").default} width="320" />`, and the PDF shows it with its legend beside it, like a
     phone screenshot.
   - Phone pictures: Installer app on the AVD `installer-e2e`, household app from the app team (see earlier notes).
   - **Phone app pictures** come from `annotate/app_shots.py <app repo> <commit>` (the app's light reference screenshots to
     `img/orig/app/G-*.png`, last run on b33ae19b). After a run, look at the changed raws for real IDs, then check the callouts.
3. Run `make-guides.sh`, look at the PDF pages, then `yarn build`.

## Open items

- **Support contact:** PoC, so no email or phone (operator 12-14): the guides send households to their installer and
  installers to their Floconnex contact person. Add a support block in `pdf-toolkit/project.toml` `contact` before a
  production release. Every decision is approved and applied (`lvglpro-coord/OPERATOR-DECISIONS-2026-12-14-floconnex-guides.md`).
- **Remote support pictures:** User §6.4 is text only. The simulator cannot draw the Settings row, the consent sheet or
  the banner without a support relay; take them from a real 0.10.14 panel (`os shot`) in a support session.
- **Raw shots are published too:** `sim_shots.py` blurs / masks every raw with its figure's `blurs` / `masks`
  (figures.toml, coordinates only). A new figure with a QR, Panel ID or password needs coordinate blurs, not text ones.
- **Photos:** the shot list (`img/fig/photo-shot-list.png`) for the kit, each device with its button, and the fitted
  sensors. Until then the guides use the device art from the apps.
- **About this panel** pictures are simulator crops (0.10.14); a real panel `os shot` can replace them.
- The repo is **public** (GitHub Pages deploys on a version tag from `master`). Merge and tag only when the PO approves.

## Sources of truth used

Panel firmware `NubeIO/allianz-dashboard-lcd-firmware` (1e4ca3b6 = 0.10.14, SDK 612c9353, simulator `lcd-os-sim`), Floconnex app
`NubeIO/allianz-home-app` (main 7f6cbf1e), Floconnex Installer `NubeIO/allianz-installer-app` (main 07b13f9, pictures I01-I12 + I03b + I05c on the AVD with Demo data), tester kit
v10.11 docs (first run, installer QR, OTA guide). Product wording bugs found while writing go to the product teams to be fixed
first; the guides then follow the fixed wording.

## Pictures (2026-12-17)

No placeholders left. The v10.18 shots (Pixel 6a, app dd194e2c; panel 0.10.18 Settings > Display) are `img/orig/app/V18-*.png` and `img/orig/lcd/V18-settings-display.png` (names and panel ID blurred in the raw too), entries at the end of `figures.toml`. `img/placeholder-picture.png` is kept for any future placeholder.
