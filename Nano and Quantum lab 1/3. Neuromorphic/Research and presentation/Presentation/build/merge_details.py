#!/usr/bin/env python
"""merge_details.py : fragments/detail_*.json (not detail_keys.json) -> slide_details.json.
A fragment: {"<key from fragments/detail_keys.json>": {"title": "...", "sections": [["Heading", "text"], ...]}, ...}.
Text: plain lines; a line "- x" is a list item; "Q: ..." then "A: ..." a question and its answer. No markup, no backtick."""
import glob, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
keys = {k["key"]: k["slide"] for k in json.load(open(HERE / "fragments" / "detail_keys.json", encoding="utf8"))}
out, bad = {}, []
for f in sorted(glob.glob(str(HERE / "fragments" / "detail_*.json"))):
    if f.endswith("detail_keys.json"):
        continue
    for k, v in json.load(open(f, encoding="utf8")).items():
        if k not in keys:
            bad.append(f"{Path(f).name}: unknown key {k!r}")
        elif not (isinstance(v.get("sections"), list) and all(isinstance(x, list) and len(x) == 2 for x in v["sections"])):
            bad.append(f"{Path(f).name}: {k!r} has no valid sections")
        else:
            out[k] = v
(HERE / "slide_details.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf8")
words = {keys[k]: sum(len(t.split()) for _, t in v["sections"]) for k, v in out.items()}
print(f"merged {len(out)} of {len(keys)} slides; missing: {sorted(set(keys.values()) - set(words))}")
print("words per slide: " + ", ".join(f"{n}:{w}" for n, w in sorted(words.items())))
print("\n".join(bad))
