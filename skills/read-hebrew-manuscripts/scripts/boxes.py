"""boxes.py <id>: find word boxes.
Give a line its "y" and a "draft" with the words you see, right to left: {"n": 1, "y": [180, 180], "draft": "בראשית ברא", "words": []}
Every line without words gets one box per draft word, cut at the widest gaps, all marked doubtful.
boxes.png shows every box over the photo. Always look at it: long tails and dashes can shift a cut. Fix "box" by hand."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from common import LAB, load, save
if len(sys.argv) != 2: sys.exit(__doc__)
D, doc = load(sys.argv[1]); im = Image.open(LAB/doc["image"]["src"]).convert("L"); W, H = im.size; u = doc.get("lineHeight", 62)/62
bg = im.resize((max(1, W//4), max(1, H//4)), Image.BOX).filter(ImageFilter.MedianFilter(9)).resize(im.size, Image.BILINEAR)
ink = np.asarray(im, float) < np.asarray(bg, float)*.72
def parts(y0, y1):
    """Pieces of ink in a band: (x0, x1, y0, y1)."""
    y0 = max(0, int(y0)); a = ink[y0:int(y1)].copy(); out = []
    for sy, sx in zip(*np.nonzero(a)):
        if not a[sy, sx]: continue
        a[sy, sx] = False; st = [(sy, sx)]; q = [sx, sx, sy, sy]
        while st:
            y, x = st.pop(); q = [min(q[0], x), max(q[1], x), min(q[2], y), max(q[3], y)]
            for ny in (y-1, y, y+1):
                for nx in (x-1, x, x+1):
                    if 0 <= ny < a.shape[0] and 0 <= nx < W and a[ny, nx]: a[ny, nx] = False; st.append((ny, nx))
        out.append((q[0], q[1], q[2]+y0, q[3]+y0))
    return out
for l in doc["lines"]:
    ws = l.get("draft", "").split()
    if l["words"] or not ws: continue
    yr, yl = l["y"]; mid = lambda x: yl+(yr-yl)*x/W; m = []
    for x0, x1, y0, y1 in sorted(parts(min(yr, yl)-60*u, max(yr, yl)+60*u)):
        c = mid((x0+x1)/2)                                     # skip dots, vowels, dashes and other lines
        if y1-y0 < 11*u or abs((y0+y1)/2-c) > 34*u or y1 < c-22*u or y0 > c+16*u or x0 < 3 or x1 > W-4: continue
        if m and x0 <= m[-1][1]+1: m[-1][1] = max(m[-1][1], x1)
        else: m.append([x0, x1])
    if len(m) < len(ws): print(f"line {l['n']}: found {len(m)} pieces for {len(ws)} words, add boxes by hand"); continue
    g = sorted(sorted(range(1, len(m)), key=lambda i: m[i][0]-m[i-1][1])[len(m)-len(ws):]); cut = [0]+g+[len(m)]
    for k, (t, i, j) in enumerate(zip(ws, cut[::-1][1:], cut[::-1]), 1):
        x0, x1 = max(0, m[i][0]-3), min(W, m[j-1][1]+4); h = round(62*u); y = min(H-h, max(0, round(mid((x0+x1)/2)-h/2)))
        l["words"].append(dict(id=f"{l['n']}.{k}", text=t, box=[int(x0), y, int(x1-x0), h], status="unread" if t == "[?]" else "doubtful", meaning="", basis=""))
    l.pop("draft"); print(f"line {l['n']}: {len(ws)} words")
save(D/"document.json", doc); o = im.convert("RGB"); d = ImageDraw.Draw(o)
for l in doc["lines"]:
    for w in l["words"]: x, y, ww, h = w["box"]; d.rectangle((x, y, x+ww, y+h), outline=(220, 0, 0), width=max(1, round(u)))
o.save(D/"boxes.png"); print("boxes.png")
