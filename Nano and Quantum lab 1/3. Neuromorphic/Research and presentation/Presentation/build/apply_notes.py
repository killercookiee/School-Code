#!/usr/bin/env python
"""apply_notes.py : put speaker notes from fragments/notes_*.json into deck_spec.js.

    ~/neuro_venv/bin/python apply_notes.py            (applies every fragments/notes_*.json)

A fragment is a JSON object {"<slide number>": "<full note text, first line [m:ss]>", ...}; the slide number is the
position in the deck as `node -e "require('./deck_spec.js').slides"` gives it (1-based). A note must not contain a
backtick or "${". Each slide's `notes: `...`` literal is replaced as a whole.
"""
import glob, json, re, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
NODE = Path.home() / ".nvm/versions/node/v22.11.0/bin/node"
spec = HERE / "deck_spec.js"
s = spec.read_text(encoding="utf8")
spans = [(m.start(1), m.end(1)) for m in re.finditer(r"notes: `(.*?)`", s, re.S)]
n_slides = int(subprocess.run([str(NODE), "-e", "console.log(require('./deck_spec.js').slides.length)"], cwd=HERE,
                              capture_output=True, text=True, check=True).stdout)
if len(spans) != n_slides:
    sys.exit(f"{len(spans)} notes literals but {n_slides} slides: every slide needs a notes field first")
new = {}
for f in sorted(glob.glob(str(HERE / "fragments" / "notes_*.json"))):
    for k, v in json.load(open(f, encoding="utf8")).items():
        if "`" in v or "${" in v:
            sys.exit(f"{f}: note {k} contains a backtick or ${{")
        new[int(k)] = v.strip("\n")
for k in sorted(new, reverse=True):
    a, b = spans[k - 1]
    s = s[:a] + new[k] + s[b:]
spec.write_text(s, encoding="utf8")
print(f"applied {len(new)} notes: slides {sorted(new)}")
