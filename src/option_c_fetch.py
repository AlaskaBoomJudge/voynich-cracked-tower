"""Option C, step 1: list the single-plant herbal pages and fetch their images.

Scope: folios 1-57 (quires 1-7 plus f57r), which have no foldouts, so each page
is one image with one plant. Scan leaf number = position of the page in the
transliteration's page order + 2 (leaf 5 is f2v; checked by eye).

Images: archive.org item TheVoynichManuscript, medium size (about 547 x 769).

    python -I src/option_c_fetch.py
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts run with python -I

import voynich  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "option_c"
IMG = ROOT / "data" / "raw" / "scan" / "pages"
URL = "https://archive.org/download/TheVoynichManuscript/page/n{leaf}_medium.jpg"


def herbal_pages() -> list[dict]:
    pages, meta = [], {}
    for raw in Path(voynich.DEFAULT_PATH).read_text(encoding="latin-1").splitlines():
        m = re.match(r"^<(f\w+)>\s+<!(.*)>", raw)
        if m:
            pages.append(m.group(1))
            meta[m.group(1)] = dict(re.findall(r"\$(\w)=(\w+)", m.group(2)))
    out = []
    for i, p in enumerate(pages):
        if int(re.match(r"f(\d+)", p).group(1)) > 57:
            break
        if meta[p].get("I") == "H":
            out.append({"page": p, "leaf": i + 2, "language": meta[p].get("L", ""),
                        "hand": meta[p].get("H", ""), "quire": meta[p].get("Q", "")})
    return out


def main() -> None:
    OUT.mkdir(exist_ok=True)
    IMG.mkdir(parents=True, exist_ok=True)
    pages = herbal_pages()
    (OUT / "pages.json").write_text(json.dumps(pages, indent=1))
    for s in pages:
        dest = IMG / f"{s['page']}.jpg"
        if dest.exists() and dest.stat().st_size > 5000:
            continue
        subprocess.run(["curl", "-sS", "-L", "--max-time", "60", "-o", str(dest), URL.format(leaf=s["leaf"])],
                       check=False)
        time.sleep(0.4)
    sizes = [f.stat().st_size for f in IMG.glob("*.jpg")]
    print(len(pages), "herbal pages;", len(sizes), "images,", sum(sizes) // 1024, "KB, smallest", min(sizes))
    print("first", pages[0], "last", pages[-1])
    from collections import Counter
    print(Counter((s["language"], s["hand"]) for s in pages))


if __name__ == "__main__":
    main()
