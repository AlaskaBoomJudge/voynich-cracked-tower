"""Strips: each text line cut out, straightened and brought to one size (24 px = average room per sign on the page)."""
import re,json,gzip,csv,os,sys,difflib,pickle,numpy as np
sys.path.insert(0,"edges/fit")
from PIL import Image
from scipy import ndimage as ni
from collections import defaultdict,Counter
import voy
def join(w): return w.replace("cth","T").replace("ckh","K").replace("cph","P").replace("cfh","F").replace("ch","C").replace("sh","S")
UN=str.maketrans({"C":"ch","S":"sh","T":"cth","K":"ckh","P":"cph","F":"cfh"}); un=lambda w:w.translate(UN)
def words(t):
    "from tinyai/dig/base.py: (word, raw, separator before, separator after)"
    t=re.sub(r"<!.*?>","",t); t=re.sub(r"<->","|",t); t=re.sub(r"<[^>]*>","",t).replace(" ",""); toks=[];cur="";sep="";dep=0
    for c in t+".":
        if c in "[{": dep+=1
        if c in "]}": dep-=1
        if c in ".,|" and not dep:
            if cur: toks.append([cur,sep,c]); cur=""; sep=c
            else: sep="|" if "|" in (sep,c) else c
        else: cur+=c
    r=[]
    for raw,a,b in toks:
        w=raw
        while "[" in w:
            k=re.sub(r"\[([^:\[\]]*):[^\[\]]*\]",r"\1",w)
            if k==w: break
            w=k
        r.append((join(re.sub(r"@\d+;?","?",w).replace("{","").replace("}","").replace("'","")),raw,a,b))
    # a separator is a drawing if either side says so
    return [(w,x,(r[i-1][3] if i and a!="|" else a),("|" if i+1<len(r) and r[i+1][2]=="|" else b)) for i,(w,x,a,b) in enumerate(r)]
def loci(f):
    out=defaultdict(list)
    for l in open(f,encoding="latin-1"):
        m=re.match(r"<(f\w+)\.(\w+),(.)(\w)(\w?)>\s*(.*)",l)
        if m and m[4]=="P": out[m[1]].append((m[2],m[6]))
    return out
meta=json.load(open("tinyai/zl.json"))["meta"]
U=24; UP,DN=62,46
def photo(p):
    for d in("data/raw/beinecke","touch/native"):
        if os.path.exists(f"{d}/{p}.jpg"): return f"{d}/{p}.jpg","native"
    return f"data/raw/beinecke_half/{p}.jpg","half"
def pages():
    return {r["page"]:{k:float(r[k]) for k in("x0","y0","sx","sy","score")} for r in csv.DictReader(open("crossings/maps.csv"))}
def darkness(a):
    s=8; q=a[:a.shape[0]//s*s,:a.shape[1]//s*s].reshape(a.shape[0]//s,s,-1,s).max((1,3)); bg=ni.gaussian_filter(ni.percentile_filter(q,60,9),2)
    bg=ni.zoom(bg,(a.shape[0]/bg.shape[0],a.shape[1]/bg.shape[1]),order=1)[:a.shape[0],:a.shape[1]]
    return np.clip((bg-a)/np.maximum(bg,60),0,1)
MEM={}
def strips(p,m,ZL,BL,top=None):
    f,kind=photo(p)
    if MEM.get("p")!=p: im=Image.open(f).convert("RGB"); MEM.clear(); MEM.update(p=p,W=im.size[0],D=darkness(np.asarray(im).astype(np.float32)[:,:,1]))
    W=MEM["W"]; D=MEM["D"]; k=W/1400
    T=[]
    for loc,t in ZL[p]:
        w=words(t)
        if w: T.append(dict(loc=loc,W=w,words=[un(x[0]) for x in w]))
    B=BL.get(p,[]); M=voy.match(T,B); ns=[];o=[]
    for i,j in M.items():
        b=B[j]; n=sum(len(x[0]) for x in T[i]["W"])
        if not any(x[3]=="|" for x in T[i]["W"][:-1]): ns.append((b[-1][1]+b[-1][3]-b[0][1])*m["sx"]*k/n)
    if not ns: return [],None
    adv=float(np.median(ns)); z=adv/U   # native px per strip px
    if top: M=dict(sorted(M.items(),key=lambda t:-(len(T[t[0]]['W'])-(100 if len(T[t[0]]['W'])!=len(B[t[1]]) or any(x[3]=='|' for x in T[t[0]]['W'][:-1]) else 0)))[:top])
    for i,j in M.items():
        b=B[j]; cx=np.array([r[1]+r[3]/2 for r in b])*m["sx"]*k+m["x0"]*k; cy=np.array([r[2]+r[4]/2 for r in b])*m["sy"]*k+m["y0"]*k
        x0=(b[0][1]*m["sx"]+m["x0"])*k-2*adv; x1=((b[-1][1]+b[-1][3])*m["sx"]+m["x0"])*k+3*adv
        n=int((x1-x0)/z); X=x0+(np.arange(n)+.5)*z; 
        # smooth row path through the rectangle middles, then follow the ink
        c=np.polyfit(cx,cy,min(2,len(b)//3)) if len(b)>2 else [np.mean(cy)]; Y=np.polyval(c,np.clip(X,cx[0],cx[-1]))
        def cut(Y,up=UP,dn=DN): 
            r=(np.arange(-up,dn))*z; return ni.map_coordinates(S,[Y[None]+r[:,None],np.repeat(X[None],up+dn,0)],order=1,mode="constant")
        kk=max(1,int(round(z))) if z>1.5 else 1
        if MEM.get("kk")!=kk: MEM["kk"]=kk; MEM["S"]=ni.uniform_filter(D,kk) if kk>1 else D
        S=MEM["S"]
        off=np.zeros(n)
        G=cut(Y,90,90); O=np.clip(G/.25,0,1); w=ni.gaussian_filter1d(O,55,axis=1)
        for it in range(1): pass
        # row centre = where a 17-row band holds most ink against bands above and below
        bd=ni.uniform_filter1d(w,17,axis=0); sc=bd-.5*np.roll(bd,18,0)*0-.5*np.roll(bd,-20,0)*0; r=np.arange(-90,90); sc=sc-.00012*np.abs(r)[:,None]**1.5*sc.max()*10; sc=ni.gaussian_filter1d(sc,60,axis=1)
        lo=90-26;hi=90+27; off=r[lo:hi][sc[lo:hi].argmax(0)]; off=ni.gaussian_filter1d(ni.median_filter(off.astype(float),81,mode="nearest"),30,mode="nearest")
        Y2=Y+off*z; G=cut(Y2)
        bx=[((r[1]*m["sx"]+m["x0"])*k-x0)/z for r in b]; bx2=[(((r[1]+r[3])*m["sx"]+m["x0"])*k-x0)/z for r in b]
        o.append(dict(p=p,kind=kind,line=i,loc=T[i]["loc"],W=T[i]["W"],bw=[r[0] for r in b],bx=bx,bx2=bx2,G=G.astype(np.float32),z=z,X0=x0,Y=Y2,shift=float(np.abs(off).max())))
    return o,adv
