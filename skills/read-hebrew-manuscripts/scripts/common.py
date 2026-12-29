"""Shared helpers. A lab is a folder with viewer.html and documents/<id>/document.json.
It is ./manuscript-lab unless the MANUSCRIPT_LAB environment variable names another folder."""
import json, os, re, sys
from pathlib import Path
from PIL import ImageFont
for s in (sys.stdout, sys.stderr): s.reconfigure(encoding="utf-8")
LAB = Path(os.environ.get("MANUSCRIPT_LAB", "manuscript-lab")).resolve()

def load(doc_id):
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", doc_id): sys.exit("The id may hold only a-z, 0-9 and hyphens")
    d = LAB/"documents"/doc_id
    if not (d/"document.json").exists(): sys.exit(f"Not found: {d/'document.json'}")
    return d, json.loads((d/"document.json").read_text(encoding="utf-8"))

def save(path, doc):
    """Readable JSON, with number lists kept on one line."""
    s = json.dumps(doc, ensure_ascii=False, indent=1)
    s = re.sub(r"\[\s+(-?\d+(?:,\s+-?\d+)*)\s+\]", lambda m: "["+re.sub(r"\s+", " ", m[1])+"]", s)
    path.write_text(s+"\n", encoding="utf-8")

def font(size, bold=False):
    names = ["arialbd.ttf", "Arial Bold.ttf", "DejaVuSans-Bold.ttf"] if bold else []
    for n in names+["arial.ttf", "Arial.ttf", "DejaVuSans.ttf"]:
        try: return ImageFont.truetype(n, size, layout_engine=ImageFont.Layout.BASIC)
        except OSError: pass
    sys.exit("No font with Hebrew letters was found. Install Arial or DejaVu Sans.")

def rtl(s):
    """Hebrew for Pillow's basic layout, which draws left to right."""
    return " ".join(p[::-1] for p in reversed(s.split(" ")))
