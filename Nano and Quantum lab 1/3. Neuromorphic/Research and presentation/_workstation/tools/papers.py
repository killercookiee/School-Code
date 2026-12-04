#!/usr/bin/env python
"""papers.py : find papers, find their open-access copy, download and read them.

  papers.py search "VO2 relaxation oscillator frequency" [--n 12] [--from 2015] [--sort cited]
        OpenAlex search: title, year, venue, citations, DOI, open-access PDF address.
  papers.py oa 10.1021/acsnano.4c03840
        every open-access location OpenAlex knows for a DOI (publisher, repository, arXiv) + licence.
  papers.py get <key> <pdf-url>
        downloads to Research/papers/<key>.pdf (skips when it is already there), checks it is a real PDF,
        prints page count and the first lines. <key> is the BibTeX key (see doi2bib.py).
  papers.py text <key|path.pdf> [--pages 1-4] [--grep "relaxation"] [--max 12000]
        text of a local PDF (page range, or only the paragraphs holding a word).
  papers.py arxiv "all:vanadium dioxide oscillator" [--n 8]
        arXiv search (be gentle: at most one call every few seconds).

Only open-access copies: never a paywall bypass, never a login, never sci-hub or the like.
"""
import re
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path

import requests

WS = Path(__file__).resolve().parents[2]
PAPERS = WS / "Research" / "papers"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36",
      "Accept": "application/pdf,text/html;q=0.9,*/*;q=0.8"}
API = {"User-Agent": "literature-notes/1.0 (python-requests)"}


def opt(argv, name, default=None):
    if name in argv:
        i = argv.index(name)
        v = argv[i + 1]
        del argv[i:i + 2]
        return v
    return default


def get_json(url, params=None, tries=4):
    for k in range(tries):
        r = requests.get(url, params=params, headers=API, timeout=40)
        if r.status_code == 200:
            return r.json()
        if r.status_code in (429, 500, 502, 503):
            time.sleep(2 + 3 * k)
            continue
        raise SystemExit(f"HTTP {r.status_code} from {url}: {r.text[:200]}")
    raise SystemExit(f"{url} kept answering {r.status_code}; wait a little and retry")


def cmd_search(argv):
    n = int(opt(argv, "--n", 12))
    since = opt(argv, "--from")
    sort = opt(argv, "--sort", "relevance")
    q = " ".join(argv)
    params = {"search": q, "per-page": min(n, 50),
              "select": "id,doi,title,publication_year,cited_by_count,primary_location,open_access,best_oa_location,authorships,type"}
    if since:
        params["filter"] = f"from_publication_date:{since}-01-01"
    if sort == "cited":
        params["sort"] = "cited_by_count:desc"
    d = get_json("https://api.openalex.org/works", params)
    for w in d.get("results", []):
        src = ((w.get("primary_location") or {}).get("source") or {}).get("display_name") or "?"
        au = [a["author"]["display_name"] for a in (w.get("authorships") or [])[:3]]
        oa = w.get("open_access") or {}
        best = w.get("best_oa_location") or {}
        print(f"- {w.get('title')}\n    {', '.join(au)}{' et al.' if len(w.get('authorships') or []) > 3 else ''} | {src} {w.get('publication_year')} | cited {w.get('cited_by_count')} | {w.get('type')}")
        print(f"    doi: {(w.get('doi') or '').replace('https://doi.org/', '')} | oa: {oa.get('oa_status')} | pdf: {best.get('pdf_url') or oa.get('oa_url') or '-'}")


def cmd_oa(argv):
    doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", argv[0])
    w = get_json(f"https://api.openalex.org/works/doi:{doi}")
    print(f"{w.get('title')} ({w.get('publication_year')}), cited {w.get('cited_by_count')}, oa_status={(w.get('open_access') or {}).get('oa_status')}")
    for loc in w.get("locations") or []:
        src = (loc.get("source") or {}).get("display_name")
        print(f"- {src} | is_oa={loc.get('is_oa')} | licence={loc.get('license')} | version={loc.get('version')}\n    landing: {loc.get('landing_page_url')}\n    pdf: {loc.get('pdf_url')}")
    ids = w.get("ids") or {}
    print("ids:", {k: v for k, v in ids.items() if k in ("pmid", "pmcid", "doi")})
    print("tips: Nature-family OA papers: https://www.nature.com/articles/<id>.pdf ; arXiv: https://arxiv.org/pdf/<id> ; PMC: https://europepmc.org/backend/ptpmcrender.fcgi?accid=PMC<id>&blobtype=pdf ; Hungarian authors often deposit at real.mtak.hu or repozitorium.omikk.bme.hu")


def cmd_get(argv):
    force = "--force" in argv
    if force:
        argv.remove("--force")
    key, url = argv[0], argv[1]
    PAPERS.mkdir(parents=True, exist_ok=True)
    out = PAPERS / f"{key}.pdf"
    if out.exists() and not force:
        print(f"exists: {out} ({out.stat().st_size // 1024} kB)")
    else:
        r = requests.get(url, headers=UA, timeout=90, allow_redirects=True, stream=True)
        data = b""
        for chunk in r.iter_content(1 << 16):
            data += chunk
            if len(data) > 45 * 1024 * 1024:
                raise SystemExit("larger than 45 MB: not saved")
        if r.status_code != 200 or not data[:1024].lstrip().startswith(b"%PDF"):
            raise SystemExit(f"not a PDF (HTTP {r.status_code}, content-type {r.headers.get('content-type')}, starts {data[:60]!r}). Try another open-access location (papers.py oa <doi>).")
        out.write_bytes(data)
        print(f"saved: {out} ({len(data) // 1024} kB)")
    import pymupdf
    doc = pymupdf.open(out)
    first = doc[0].get_text()[:500].replace("\n", " ")
    print(f"pages: {len(doc)} | first lines: {first}")


def resolve(p):
    path = Path(p)
    if not path.exists():
        path = PAPERS / (p if p.endswith(".pdf") else p + ".pdf")
    if not path.exists():
        raise SystemExit(f"no such PDF: {p}")
    return path


def cmd_text(argv):
    pages = opt(argv, "--pages")
    grep = opt(argv, "--grep")
    mx = int(opt(argv, "--max", 12000))
    import pymupdf
    doc = pymupdf.open(resolve(argv[0]))
    lo, hi = 1, len(doc)
    if pages:
        a, _, b = pages.partition("-")
        lo, hi = int(a), int(b or a)
    out = []
    for i in range(lo - 1, min(hi, len(doc))):
        t = doc[i].get_text()
        if grep:
            paras = [p for p in re.split(r"\n\s*\n|(?<=\.)\n", t) if re.search(grep, p, re.I)]
            if paras:
                out.append(f"--- page {i + 1} ---\n" + "\n...\n".join(p.strip() for p in paras))
        else:
            out.append(f"--- page {i + 1} ---\n{t}")
    s = "\n".join(out)
    print(s[:mx] + (f"\n[cut at {mx} of {len(s)} characters: use --pages or --max]" if len(s) > mx else ""))
    print(f"[{len(doc)} pages in total]")


def cmd_arxiv(argv):
    n = int(opt(argv, "--n", 8))
    q = " ".join(argv)
    r = requests.get("https://export.arxiv.org/api/query", params={"search_query": q, "max_results": n, "sortBy": "relevance"}, headers=API, timeout=40)
    ns = {"a": "http://www.w3.org/2005/Atom"}
    for e in ET.fromstring(r.text).findall("a:entry", ns):
        aid = e.find("a:id", ns).text.rsplit("/abs/", 1)[-1]
        title = re.sub(r"\s+", " ", e.find("a:title", ns).text).strip()
        au = [x.find("a:name", ns).text for x in e.findall("a:author", ns)][:3]
        print(f"- {title}\n    {', '.join(au)} | {e.find('a:published', ns).text[:10]} | arXiv:{aid} | pdf: https://arxiv.org/pdf/{aid}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
    else:
        {"search": cmd_search, "oa": cmd_oa, "get": cmd_get, "text": cmd_text, "arxiv": cmd_arxiv}[a[0]](a[1:])
