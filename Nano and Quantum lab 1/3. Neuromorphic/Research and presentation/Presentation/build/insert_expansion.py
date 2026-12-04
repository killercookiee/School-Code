#!/usr/bin/env python
"""insert_expansion.py : put the slide objects fragments/E1.slide.js, E2..., in this order, at the marker line
"// >>> EXPANSION SLIDES GO HERE" of deck_spec.js (the marker is kept, so the script can be run once only: it refuses
if a fragment's title is already in the spec). A fragment holds exactly one object literal: "  {" ... "  },".
"""
import glob, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = HERE / "deck_spec.js"
s = spec.read_text(encoding="utf8")
mark = "  // >>> EXPANSION SLIDES GO HERE (before the summary) <<<"
assert s.count(mark) == 1, "marker missing"
parts = []
for f in sorted(glob.glob(str(HERE / "fragments" / "E*.slide.js"))):
    t = Path(f).read_text(encoding="utf8").strip("\n")
    m = re.search(r'title: "([^"]*)"', t)
    if not (t.lstrip().startswith("{") and t.rstrip().endswith("},") and m):
        sys.exit(f"{f}: must be one object literal '  {{ ... }},' with a title")
    if m.group(1) in s:
        sys.exit(f"{f}: a slide with this title is already in the spec")
    parts.append(f"  // ------------------------------------------------------------------ expansion ({Path(f).name})\n" + t)
s = s.replace(mark, "\n".join(parts) + "\n" + mark)
spec.write_text(s, encoding="utf8")
print(f"inserted {len(parts)} expansion slides")
