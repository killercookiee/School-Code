#!/usr/bin/env python
"""doi2bib.py : BibTeX from real metadata (Crossref or arXiv), never from memory.

  doi2bib.py 10.1038/s41467-018-07052-w            -> prints one BibTeX entry (key made by the rule)
  doi2bib.py 10.1038/s41467-018-07052-w --key x    -> same, with your key
  doi2bib.py --arxiv 2403.01234                     -> entry for an arXiv preprint
  doi2bib.py <doi> --append ID                      -> also appends it to Research/bib/ID.bib (skips a key already there)

Key rule (same paper = same key for every agent): first author's family name + year + first
significant word of the title, lower-case ASCII letters and digits only, e.g. yi2018biological.
"""
import html
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path

import requests

WS = Path(__file__).resolve().parents[2]
UA = {"User-Agent": "literature-notes/1.0 (python-requests)"}
STOP = {"a", "an", "the", "on", "of", "in", "for", "and", "to", "with", "by", "at", "from", "as", "is", "are", "its", "via", "using"}


def fold(s):
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c))


def make_key(family, year, title):
    fam = re.sub(r"[^a-z]", "", fold(family).lower()) or "anon"
    words = [re.sub(r"[^a-z0-9]", "", fold(w).lower()) for w in re.split(r"[\s\-–:/]+", title)]
    word = next((w for w in words if w and w not in STOP), "x")
    return f"{fam}{year}{word}"


def clean_title(t):
    t = html.unescape(t or "")
    t = re.sub(r"<sub>(.*?)</sub>", r"$_{\1}$", t)
    t = re.sub(r"<sup>(.*?)</sup>", r"$^{\1}$", t)
    t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r"\s+", " ", t).strip()
    for a, b in (("&", r"\&"), ("%", r"\%"), ("#", r"\#")):
        t = t.replace(a, b)
    t = re.sub(r"(?<!\$)_(?!\{)", r"\\_", t)
    return t


def plain_title(t):
    return re.sub(r"<[^>]+>", "", html.unescape(t or ""))


def entry(kind, key, fields):
    lines = [f"@{kind}{{{key},"]
    for k, v in fields.items():
        if v:
            lines.append(f"  {k} = {{{v}}},")
    lines.append("}")
    return "\n".join(lines)


def from_crossref(doi, key=None):
    r = requests.get(f"https://api.crossref.org/works/{doi}", headers=UA, timeout=30)
    if r.status_code != 200:
        raise SystemExit(f"Crossref has no record for DOI {doi} (HTTP {r.status_code}). Check the DOI; do not invent the entry.")
    m = r.json()["message"]
    authors = m.get("author") or []
    names = []
    for a in authors:
        if a.get("family"):
            names.append(f"{a['family']}, {a.get('given', '')}".strip().rstrip(","))
        elif a.get("name"):
            names.append("{" + a["name"] + "}")
    year = None
    for f in ("published-print", "published-online", "published", "issued", "created"):
        dp = (m.get(f) or {}).get("date-parts") or [[None]]
        if dp[0] and dp[0][0]:
            year = dp[0][0]
            break
    title = (m.get("title") or [""])[0]
    fam = authors[0].get("family") or authors[0].get("name", "anon") if authors else "anon"
    key = key or make_key(fam, year, plain_title(title))
    typ = m.get("type", "")
    kind = {"journal-article": "article", "book-chapter": "incollection", "book": "book", "proceedings-article": "inproceedings",
            "posted-content": "misc", "monograph": "book", "report": "techreport"}.get(typ, "misc")
    cont = (m.get("container-title") or [""])[0]
    fields = {
        "author": " and ".join(names),
        "title": "{" + clean_title(title) + "}",
        "journal" if kind == "article" else "booktitle" if kind in ("incollection", "inproceedings") else "howpublished": html.unescape(cont),
        "volume": m.get("volume"),
        "number": m.get("issue"),
        "pages": m.get("page") or m.get("article-number"),
        "year": str(year) if year else None,
        "publisher": m.get("publisher") if kind != "article" else None,
        "doi": doi,
        "url": f"https://doi.org/{doi}",
    }
    return key, entry(kind, key, fields)


def from_arxiv(aid, key=None):
    r = requests.get("https://export.arxiv.org/api/query", params={"id_list": aid}, headers=UA, timeout=30)
    ns = {"a": "http://www.w3.org/2005/Atom"}
    e = ET.fromstring(r.text).find("a:entry", ns)
    if e is None or e.find("a:title", ns) is None:
        raise SystemExit(f"arXiv has no record for {aid}")
    title = re.sub(r"\s+", " ", e.find("a:title", ns).text).strip()
    names = [n.find("a:name", ns).text for n in e.findall("a:author", ns)]
    year = e.find("a:published", ns).text[:4]
    fam = names[0].split()[-1] if names else "anon"
    key = key or make_key(fam, year, title)
    bibnames = []
    for n in names:
        parts = n.split()
        bibnames.append(f"{parts[-1]}, {' '.join(parts[:-1])}" if len(parts) > 1 else n)
    fields = {"author": " and ".join(bibnames), "title": "{" + clean_title(title) + "}", "howpublished": f"arXiv:{aid}",
              "year": year, "eprint": aid, "archivePrefix": "arXiv", "url": f"https://arxiv.org/abs/{aid}"}
    return key, entry("misc", key, fields)


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return
    key = None
    append = None
    if "--key" in argv:
        i = argv.index("--key")
        key = argv[i + 1]
        del argv[i:i + 2]
    if "--append" in argv:
        i = argv.index("--append")
        append = argv[i + 1]
        del argv[i:i + 2]
    if argv[0] == "--arxiv":
        k, bib = from_arxiv(argv[1].replace("arXiv:", ""), key)
    else:
        doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", argv[0].strip())
        if doi.lower().startswith("10.48550/arxiv."):
            k, bib = from_arxiv(doi.split("arXiv.", 1)[-1] if "arXiv." in doi else doi.split("arxiv.", 1)[-1], key)
        else:
            k, bib = from_crossref(doi, key)
    print(bib)
    if append:
        path = WS / "Research" / "bib" / f"{append}.bib"
        old = path.read_text() if path.exists() else ""
        if re.search(r"@\w+\{" + re.escape(k) + ",", old):
            print(f"% key {k} already in {path.name}: not appended", file=sys.stderr)
        else:
            path.write_text(old + ("\n" if old and not old.endswith("\n") else "") + bib + "\n\n")
            print(f"% appended {k} to {path}", file=sys.stderr)


if __name__ == "__main__":
    main(sys.argv[1:])
