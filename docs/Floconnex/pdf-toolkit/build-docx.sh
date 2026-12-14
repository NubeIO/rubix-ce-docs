#!/usr/bin/env bash
# ============================================================
# build-docx.sh: Word (.docx) build of the guides, A4 and A5.
#
# Same source as the PDFs and the website: the guide .md files next to
# pdf-toolkit/. Same manifest: project.toml (guide list, cover text,
# back page). Output: docs/Floconnex/docx/<guide>-A4.docx / -A5.docx.
#
# Usage (from the repo root or anywhere):
#   pdf-toolkit/build-docx.sh                 # all guides, A4 and A5
#   pdf-toolkit/build-docx.sh --a5            # A5 only
#   pdf-toolkit/build-docx.sh "Floconnex User Guide"
#
# Needs pandoc and python-docx + PyMuPDF in pdf-toolkit/.venv (the same
# venv build.sh uses).
#
# Known limit: no Contents page in the .docx. A Word TOC is a field that
# Word asks to update on open; the PDFs carry the Contents page instead.
# ============================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
PY="$SCRIPT_DIR/.venv/bin/python"
PANDOC="$SCRIPT_DIR/.venv/bin/pandoc"
MANIFEST="$SCRIPT_DIR/project.toml"
OUT_DIR="$SRC_DIR/docx"

SIZES=(a4 a5)
GUIDES=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    --a4) SIZES=(a4) ;;
    --a5) SIZES=(a5) ;;
    *)    GUIDES+=("$1") ;;
  esac
  shift
done
if [[ ${#GUIDES[@]} -eq 0 ]]; then
  while IFS= read -r line; do GUIDES+=("$line"); done < <(
    "$PY" -I -c 'import sys,tomllib;[print(g["file"].removesuffix(".md")) for g in tomllib.load(open(sys.argv[1],"rb"))["guides"]]' "$MANIFEST")
fi

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$OUT_DIR"

# Logo and cover image as PNG (Word handles SVG poorly).
LOGO_SVG="$SCRIPT_DIR/$("$PY" -I -c 'import sys,tomllib;print(tomllib.load(open(sys.argv[1],"rb"))["brand"]["logo"])' "$MANIFEST")"
LOGO_PNG="$TMP/logo.png"
"$PY" -I -c 'import sys,pymupdf;d=pymupdf.open(sys.argv[1]);d[0].get_pixmap(dpi=600,alpha=True).save(sys.argv[2])' "$LOGO_SVG" "$LOGO_PNG"

for size in "${SIZES[@]}"; do
  REF="$TMP/reference-$size.docx"
  "$PY" -I "$SCRIPT_DIR/docx/make_reference.py" "$PANDOC" "$size" "$LOGO_PNG" "$REF"
  SUFFIX="-$(printf '%s' "$size" | tr '[:lower:]' '[:upper:]')"
  for g in "${GUIDES[@]}"; do
    cover_rel="$("$PY" -I -c 'import sys,tomllib,pathlib;m=tomllib.load(open(sys.argv[1],"rb"));print(next(x["cover_image"] for x in m["guides"] if pathlib.Path(x["file"]).stem==sys.argv[2]))' "$MANIFEST" "$g")"
    prep="$TMP/$g-$size.md"
    "$PY" -I "$SCRIPT_DIR/docx/prep_docx.py" "$SRC_DIR/$g.md" "$MANIFEST" "$size" "$LOGO_PNG" "$SCRIPT_DIR/$cover_rel" "$prep"
    out="$OUT_DIR/$g$SUFFIX.docx"
    "$PANDOC" "$prep" -f markdown -t docx --reference-doc="$REF" --resource-path="$SRC_DIR" -o "$out"
    "$PY" -I "$SCRIPT_DIR/docx/fit_tables.py" "$out"   # tables to the text width (A5 grids were wider than the page)
    echo "    -> $out"
  done
done
echo "done."
