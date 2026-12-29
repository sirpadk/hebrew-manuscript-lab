"""matrix.py <document id>
Split every sure word into pieces of ink. Where the number of pieces equals the number of letters, each piece
becomes an example of its letter (matrix.png). Then compare the pieces of unclear words with the examples (matches.json)."""
import json, re, sys
from statistics import median
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from common import LAB, load, font
if len(sys.argv) != 2: sys.exit(__doc__)
K=3; D,doc=load(sys.argv[1])
im=Image.open(LAB/doc["image"]["src"]).convert("L")
# The sizes below were tuned for word boxes about 62 pixels high, so the photo is brought to that scale first.
hs=[w["box"][3] for l in doc["lines"] if not (l.get("title") or l.get("otherHand")) for w in l["words"]]
if not hs: sys.exit("No words yet")
Z=62/median(hs)
if abs(Z-1)<.05: Z=1
else: im=im.resize((round(im.width*Z),round(im.height*Z)),Image.LANCZOS)
BG=im.resize((im.width//4,im.height//4),Image.BOX).filter(ImageFilter.MedianFilter(9)).resize(im.size,Image.BILINEAR)

def pieces(box):
    """Ink pieces of one word, right to left: (mask, x0, y0) in enlarged pixels relative to the word."""
    x,y,w,h=(round(v*Z) for v in box); pad=14
    q=(x-pad,y-14,x+w+pad,y+h+22); c,b=(i.crop(q).resize(((w+2*pad)*K,(h+36)*K),Image.LANCZOS) for i in (im,BG))
    a=np.asarray(c,float); bg=np.asarray(b,float)
    ink=a<bg*0.68; H,W=ink.shape; lab=np.zeros((H,W),int); out=[]; n=0
    for sy,sx in zip(*np.nonzero(ink)):
        if lab[sy,sx]: continue
        n+=1; lab[sy,sx]=n; st=[(sy,sx)]; px=[]
        while st:
            cy,cx=st.pop(); px.append((cy,cx))
            for ny in(cy-1,cy,cy+1):
                for nx in(cx-1,cx,cx+1):
                    if 0<=ny<H and 0<=nx<W and ink[ny,nx] and not lab[ny,nx]: lab[ny,nx]=n; st.append((ny,nx))
        q=np.array(px); y0,x0=q.min(0); y1,x1=q.max(0)+1
        if len(px)<60: continue
        cy,cx=q.mean(0); base=(14+32)*K                       # middle of the writing
        if not pad*K-6<=cx<=W-pad*K+6: continue               # belongs to a neighbour
        if y1<base-8 and len(px)<700: continue                # abbreviation stroke or dot above
        if y0>base+16*K or y1<base-12*K: continue             # other line
        m=np.zeros((y1-y0,x1-x0),bool); m[q[:,0]-y0,q[:,1]-x0]=True; out.append((m,x0,y0-base))
    return sorted(out,key=lambda p:-(p[1]+p[0].shape[1]))

def feat(p):
    m,x,y=p; h,w=m.shape; s=max(h,w); c=Image.new("L",(s,s)); c.paste(Image.fromarray((m*255).astype("uint8")),((s-w)//2,(s-h)//2))
    g=np.asarray(c.resize((20,20),Image.BOX).filter(ImageFilter.GaussianBlur(1)),float)/255; g=g/(np.linalg.norm(g)+1e-6)
    return np.concatenate([g.ravel(),[h/110,w/110,y/90,(y+h)/90]])

FINAL="םןץףך"
def letters(t): return re.sub(r"[^א-ת]","",t)
ex=[]; used=0; sure=0
for l in doc["lines"]:
    if l.get("title") or l.get("otherHand"): continue
    for w in l["words"]:
        t=letters(w["text"])
        if w["status"]=="sure" and t:
            sure+=1; ps=pieces(w["box"])
            if len(ps)==len(t):
                used+=1
                for i,(c,p) in enumerate(zip(t,ps)): ex.append(dict(c=c+("·" if c=="ה" and i==len(t)-1 else ""),word=w["id"],text=w["text"],p=p,f=feat(p)))
if len(ex)<20: sys.exit(f"Only {len(ex)} letter examples. Read more sure words first.")
F=np.array([e["f"] for e in ex]); C=np.array([e["c"] for e in ex])
def rank(f,skip=None,k=5):
    d=np.linalg.norm(F-f,axis=1)
    if skip is not None: d=np.where(skip,9,d)
    o=np.argsort(d)[:k]; v={}
    for i in o: v[C[i]]=v.get(C[i],0)+1/(d[i]+.05)
    t=sum(v.values()); return sorted(((c,round(x/t,2)) for c,x in v.items()),key=lambda q:-q[1])
# drop pieces that look like none of their own kind (wrong split)
wd=np.array([e["word"] for e in ex]); keep=[]
raw=[[c for c,_ in rank(F[i],wd==e["word"])] for i,e in enumerate(ex)]   # honest test: before anything is dropped
raw1=sum(r[0]==e["c"] for r,e in zip(raw,ex))/len(ex); raw3=sum(e["c"] in r[:3] for r,e in zip(raw,ex))/len(ex)
for i,e in enumerate(ex):
    r=[c for c,_ in rank(F[i],wd==e["word"],7)]; keep.append(e["c"] in r or (C==e["c"]).sum()<3)
ex=[e for e,k in zip(ex,keep) if k]; F=np.array([e["f"] for e in ex]); C=np.array([e["c"] for e in ex]); wd=np.array([e["word"] for e in ex])
top1=top3=0
for i,e in enumerate(ex):                                      # test on a word never seen
    r=[c for c,_ in rank(F[i],wd==e["word"])]; top1+=r[0]==e["c"]; top3+=e["c"] in r[:3]
stats=dict(sureWords=sure,splitWords=used,pieces=len(keep),examples=len(ex),kinds=len(set(C)),firstAll=round(raw1,2),top3All=round(raw3,2),firstClean=round(top1/len(ex),2),top3Clean=round(top3/len(ex),2))
print(stats); print({c:int((C==c).sum()) for c in sorted(set(C))})
res={}
for l in doc["lines"]:                                       # a word is never compared with its own letters
    for w in l["words"]:
        if not (l.get("title") or l.get("otherHand")): res[w["id"]]=dict(text=w["text"],pieces=[rank(feat(p),wd==w["id"])[:3] for p in pieces(w["box"])])
(D/"matches.json").write_text(json.dumps(dict(stats=stats,words=res),ensure_ascii=False,indent=0),encoding="utf-8")
FN=font(44,True); G=font(16)
ks=sorted(set(C)); N=12; o=Image.new("L",(90+N*92,len(ks)*100),255); d=ImageDraw.Draw(o)
for r,c in enumerate(ks):
    y=r*100; d.line((0,y,o.width,y),fill=190); d.text((o.width-45,y+48),c.replace("·",""),font=FN,fill=0,anchor="mm")
    if "·" in c: d.text((o.width-45,y+86),"end",font=G,fill=90,anchor="mm")
    for j,e in enumerate([e for e in ex if e["c"]==c][:N]):
        g=Image.fromarray(((~e["p"][0])*255).astype("uint8")); s=min(80/g.width,74/g.height,.9); g=g.resize((max(1,int(g.width*s)),max(1,int(g.height*s))),Image.LANCZOS)
        X=o.width-90-(j+1)*92+46; o.paste(g,(X-g.width//2,y+40-g.height//2)); d.text((X,y+90),e["word"],font=G,fill=110,anchor="mm")
o.save(D/"matrix.png")
