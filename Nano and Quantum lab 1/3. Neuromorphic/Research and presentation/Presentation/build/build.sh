#!/bin/zsh
# build.sh [spec.js] : deck_spec.js -> ../Neuromorphic_VO2_talk.pptx, checked and rendered (render/slide-NN.png, sheet-N.png)
cd "${0:A:h}" || exit 2
export PATH="$HOME/.nvm/versions/node/v22.11.0/bin:$PATH"
export NODE_PATH="$PWD/node_modules"
[ -n "$1" ] && export DECK_SPEC="$PWD/$1"
OUT="${DECK_OUT:-$PWD/../Neuromorphic_VO2_talk.pptx}"; export DECK_OUT="$OUT"
node build_deck.js || exit 1
PY=/Users/killercookie/neuro_venv/bin/python
VAL="$HOME/.claude/skills/synced/d6790d69-a145-448a-a063-4e19928ca603_a93b6ff0-926c-4e3e-b230-7123d7ffca3f/pptx/scripts/office/validate.py"
[ -f "$VAL" ] && { $PY "$VAL" "$OUT" 2>&1 | tail -6; }
[ "$NO_RENDER" = 1 ] && exit 0
mkdir -p render /tmp/lo_neuro_deck/user/fonts
cp -n ../assets/fonts/*.ttf /tmp/lo_neuro_deck/user/fonts/ 2>/dev/null  # headless LibreOffice only sees fonts in its own profile
/Applications/LibreOffice.app/Contents/MacOS/soffice -env:UserInstallation=file:///tmp/lo_neuro_deck --headless --convert-to pdf --outdir render "$OUT" >/dev/null 2>&1 || { echo "LibreOffice conversion failed"; exit 1; }
$PY render.py "render/${OUT:t:r}.pdf"
