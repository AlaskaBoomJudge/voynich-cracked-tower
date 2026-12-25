"""Each word becomes one pixel. Red = start of word, green = middle, blue = end. Within each part, spellings that share signs get near values
(first main direction of sign counts, then spread evenly over the words so the whole range is used)."""
import re,sys,numpy as np
from collections import Counter
from PIL import Image,ImageDraw,ImageFont
rng=np.random.default_rng(1)
def join(w): return w.replace("cth","T").replace("ckh","K").replace("cph","P").replace("cfh","F").replace("ch","C").replace("sh","S")
def parts(w):
    n=len(w)
    if n==1: return w,"",w
    if n==2: return w[0],"",w[1]
    k=2 if n>=6 else 1
    return w[:k],w[k:-k],w[-k:]
def colours(words):
    kinds=Counter(words); out={}
    cols=[]
    for j in range(3):
        c=Counter()
        for w,n in kinds.items(): c[parts(w)[j]]+=n
        K=list(c); A=sorted({s for k in K for s in k}); ix={s:i for i,s in enumerate(A)}; X=np.zeros((len(K),len(A)+1)); W=np.array([c[k] for k in K],float)
        for i,k in enumerate(K):
            for s in k: X[i,ix[s]]+=1
            X[i,-1]=.5*len(k)
        X-=(W[:,None]*X).sum(0)/W.sum(); C=(X*W[:,None]).T@X; v=np.linalg.eigh(C)[1][:,-1]; p=X@v
        if p[np.argmax(W)]>0: p=-p
        o=np.argsort(p,kind="stable"); r=np.empty(len(K)); cum=np.cumsum(W[o]); r[o]=(cum-W[o]/2)/W.sum(); cols.append(dict(zip(K,r)))
    for w in kinds: a=parts(w); out[w]=tuple(int(35+215*cols[j][a[j]]) for j in range(3))
    return out,cols
pages=[];cur=None
for l in open("data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace"):
    m=re.match(r"<(f[^.>,\s]+)>",l)
    if m: cur=(m[1],[]); pages.append(cur); continue
    m=re.match(r"<f[^>]*?,([^>]*)>\s*(.*)",l)
    if not m or cur is None: continue
    t=re.sub(r"<->","|",m[2]); t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"@\d+;","?",t); t=re.sub(r"[{}']","",t)
    q=[]
    for i,s in enumerate(t.split("|")):
        if i: q.append(None)
        q+=[join(x) for x in re.split(r"[.,\s]+",s) if x]
    cur[1].append(q)
V=[w for _,L in pages for l in L for w in l if w]; col,sc=colours(V); F=lambda n:ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf",n)
if __name__=="__main__":
    print(len(V),"words",len(pages),"pages")
    u=9; W=2600; im=Image.new("RGB",(W,9000),(18,18,20)); d=ImageDraw.Draw(im); d.text((30,20),"The Voynich Manuscript, one pixel per word",font=F(46),fill="white"); d.text((30,82),"Red = how the word starts.  Green = its middle.  Blue = how it ends.  Similar spelling, similar colour.  Each block is a page, each row a line.",font=F(24),fill=(200,200,200))
    x,y,h=30,140,0
    for name,L in pages:
        w=max(map(len,L)); bw=max(w*u,62)
        if x+bw>W-30: x=30; y+=h+44; h=0
        d.text((x,y),name,font=F(17),fill=(170,170,170))
        for r,l in enumerate(L):
            for c,q in enumerate(l):
                if q: d.rectangle((x+c*u,y+26+r*u,x+c*u+u-1,y+26+r*u+u-1),fill=col[q])
        x+=bw+22; h=max(h,26+len(L)*u)
    im.crop((0,0,W,y+h+40)).save("pixels/voynich_pages.png")
    N=198*198
    def read(f): return [w for l in open(f,encoding="utf8") for w in l.split()]
    sh=[w for _,L in pages for w in [q for l in L for q in l if q]]; T=[("Voynich, in book order",V)]
    s=[]
    for _,L in pages: q=[w for l in L for w in l if w]; s+=[q[i] for i in rng.permutation(len(q))]
    T.append(("Voynich, words shuffled inside each page",s)); T.append(("Voynich, whole book shuffled",[V[i] for i in rng.permutation(len(V))]))
    for n,f in(("Latin herbal","latin_clean"),("Copying machine (nonsense)","selfcopy_1"),("Naibbe cipher (real message)","naibbe")): T.append((n,read(f"recut/texts/{f}.txt")))
    k=4; S=198*k; im=Image.new("RGB",(3*S+120,2*(S+60)+110),(18,18,20)); d=ImageDraw.Draw(im); d.text((30,14),"One pixel per word, read left to right, top to bottom",font=F(40),fill="white")
    for i,(n,t) in enumerate(T):
        c=col if i<3 else colours(t)[0]; a=np.zeros((N,3),np.uint8); q=np.array([c[w] for w in t[:N]],np.uint8); a[:len(q)]=q; X=30+(i%3)*(S+30); Y=90+(i//3)*(S+60); d.text((X,Y),f"{n} ({min(len(t),N):,} words)",font=F(26),fill=(220,220,220)); im.paste(Image.fromarray(a.reshape(198,198,3)).resize((S,S),0),(X,Y+40))
    im.save("pixels/compare.png")
    for j,n in enumerate(("start red","middle green","end blue")): print(n,[(k,round(v,2)) for k,v in sorted(sc[j].items(),key=lambda z:z[1]) if sum(1 for w in V[:6000] if parts(w)[j]==k)>60])
