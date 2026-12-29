"""new.py <photo> <id> [title]: start a document. Creates the lab folder on first use."""
import shutil, sys
from pathlib import Path
from PIL import Image, ImageOps
from common import LAB, save
import re
if len(sys.argv) < 3: sys.exit(__doc__)
photo, i = Path(sys.argv[1]), sys.argv[2]
if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", i): sys.exit("The id may hold only a-z, 0-9 and hyphens")
d = LAB/"documents"/i
if d.exists(): sys.exit(f"{d} already exists")
im = ImageOps.exif_transpose(Image.open(photo)).convert("RGB")   # upright, without the camera's metadata
d.mkdir(parents=True)
if not (LAB/"viewer.html").exists(): shutil.copy(Path(__file__).resolve().parents[1]/"assets/viewer.html", LAB/"viewer.html")
im.save(d/"photo.png")
save(d/"document.json", dict(schema=1, id=i, title=sys.argv[3] if len(sys.argv) > 3 else i,
     image=dict(src=f"documents/{i}/photo.png", width=im.width, height=im.height), defaultBasis="האותיות נראות בבירור", lines=[], corrections=[]))
print(d/"document.json", im.size)
