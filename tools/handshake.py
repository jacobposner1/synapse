#!/usr/bin/env python3
"""Move The Neurexin Handshake in and out of index.html.

index.html carries the Handshake page as a JavaScript string (NRX_SRC) and
loads it into an iframe. To edit the Handshake on its own:

    python3 tools/handshake.py extract   # index.html -> standalone/neurexin-handshake.html
    # ...edit standalone/neurexin-handshake.html and open it in a browser...
    python3 tools/handshake.py embed     # standalone/neurexin-handshake.html -> index.html
"""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"
STANDALONE = ROOT / "standalone" / "neurexin-handshake.html"
PAT = re.compile(r'const NRX_SRC=("(?:[^"\\]|\\.)*");')

def extract():
    s = INDEX.read_text(encoding="utf-8")
    m = PAT.search(s)
    if not m:
        sys.exit("NRX_SRC not found in index.html")
    STANDALONE.parent.mkdir(exist_ok=True)
    STANDALONE.write_text(json.loads(m.group(1)), encoding="utf-8")
    print(f"wrote {STANDALONE.relative_to(ROOT)}")

def embed():
    s = INDEX.read_text(encoding="utf-8")
    html = STANDALONE.read_text(encoding="utf-8")
    lit = json.dumps(html, ensure_ascii=False).replace("</", "<\\/")
    new, n = PAT.subn(lambda _: f"const NRX_SRC={lit};", s, count=1)
    if n != 1:
        sys.exit("NRX_SRC not found in index.html")
    INDEX.write_text(new, encoding="utf-8")
    print("updated index.html")

if __name__ == "__main__":
    {"extract": extract, "embed": embed}.get((sys.argv[1:] or [""])[0], lambda: sys.exit(__doc__))()
