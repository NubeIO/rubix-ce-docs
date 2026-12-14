#!/usr/bin/env bash
# make-guides.sh: build the Floconnex guides from their sources.
#   1. guides-src/*.src.md -> ../Floconnex *.md (figure names become numbers, number_figures.py)
#   2. annotate/annotate.py: every figure (callouts, privacy blur, device frame)
#   3. build.sh --a4/--a5 --toc (PDF) and build-docx.sh (DOCX)
# Edit the guides in guides-src/, never the generated .md next to pdf-toolkit/.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="$HERE/.venv/bin/python"
"$PY" -I "$HERE/annotate/number_figures.py" "$HERE/guides-src/installer.src.md" "$HERE/../Floconnex Installer Guide.md"
"$PY" -I "$HERE/annotate/number_figures.py" "$HERE/guides-src/user.src.md" "$HERE/../Floconnex User Guide.md"
ann="$("$PY" -I "$HERE/annotate/annotate.py" "$HERE/../img")"   # fails the build on a bad figures.toml
grep -E 'NOTE' <<<"$ann" || true
"$PY" -I "$HERE/annotate/mockups.py" "$HERE/../img"
"$PY" -I "$HERE/annotate/settings_map.py" "$HERE/../img" installer settings-map-installer.png
"$PY" -I "$HERE/annotate/settings_map.py" "$HERE/../img" user settings-map-user.png
bash "$HERE/build.sh" --a4 --toc
bash "$HERE/build.sh" --a5 --toc
bash "$HERE/build-docx.sh"
