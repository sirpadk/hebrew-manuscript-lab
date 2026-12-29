"""images.py <id>
overview.png  the whole page with a pixel grid, for finding the lines
lines/        every line, enlarged, in four overlapping parts (1 = rightmost), with a ruler in photo pixels
letters.png   the hand-picked letter table, if letters.json exists"""
import json, sys
from PIL import Image, ImageDraw, ImageOps
from common import LAB, load, font, rtl
if len(sys.argv) != 2: sys.exit(__doc__)
D, doc = load(sys.argv[1]); im = Image.open(LAB/doc["image"]["src"]).convert("L"); W, H = im.size
s = min(1, 1600/max(W, H)); o = im.resize((round(W*s), round(H*s))).convert("RGB"); d = ImageDraw.Draw(o); f = font(14)
step = next(q for q in (50, 100, 200, 500, 1000, 2000) if q*s >= 45)
for v in range(0, max(W, H), step):
    if v < H: d.line((0, v*s, o.width, v*s), fill=(210, 60, 60)); d.text((2, v*s), str(v), font=f, fill=(180, 0, 0))
    if v < W: d.line((v*s, 0, v*s, o.height), fill=(90, 130, 220)); d.text((v*s+2, 0), str(v), font=f, fill=(0, 0, 180))
o.save(D/"overview.png")
half = doc.get("lineHeight", 62)*.68; k = 126/half                 # half the height of a strip; enlargement
(D/"lines").mkdir(exist_ok=True)
for l in doc["lines"]:
    for part in range(4):
        x1 = W-part*W*.235; x0 = max(0, x1-W*.295); yr, yl = l["y"]; y = yl+(yr-yl)*(x0+x1)/2/W
        q = (int(x0), int(y-half), int(x1), int(y+half)); c = im.crop(q)
        c = ImageOps.autocontrast(c.resize((round(c.width*k), round(c.height*k)), Image.LANCZOS), cutoff=1)
        o = Image.new("L", (c.width, c.height+26), 255); o.paste(c, (0, 26)); d = ImageDraw.Draw(o)
        st = next(q for q in (10, 20, 50, 100, 200, 500) if q*k >= 60)
        for v in range(-(-q[0]//st)*st, q[2], st): X = (v-q[0])*k; d.line((X, 18, X, 26), fill=0); d.text((X+2, 2), str(v), font=f, fill=0)
        o.save(D/f"lines/{l['n']:02d}-{part+1}.png")
print("overview.png,", len(doc["lines"]), "lines")
if not (D/"letters.json").exists(): sys.exit()
cuts = json.loads((D/"letters.json").read_text(encoding="utf-8"))
F, G, CW, CH, N = font(44, True), font(26), 230, 260, 6
o = Image.new("L", (CW*N, CH*max(1, -(-len(cuts)//N))), 255); d = ImageDraw.Draw(o)
for i, c in enumerate(cuts):
    X = CW*(N-1-i%N); Y = CH*(i//N); x, y, w, h = c["box"]; g = ImageOps.autocontrast(im.crop((x, y, x+w, y+h))); s = min(150/h, 200/w)
    g = g.resize((max(1, round(w*s)), max(1, round(h*s))), Image.LANCZOS); o.paste(g, (X+CW//2-g.width//2, Y+8)); d.rectangle((X, Y, X+CW-1, Y+CH-1), outline=170)
    d.text((X+CW/2, Y+190), rtl(c["letter"]), font=F, fill=0, anchor="mm"); d.text((X+CW/2, Y+235), rtl(c["word"]), font=G, fill=90, anchor="mm")
o.save(D/"letters.png"); print("letters.png")
