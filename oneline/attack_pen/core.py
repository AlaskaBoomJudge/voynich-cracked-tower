"""Own engine: place on the line rebuilt from the text, page measures averaged per sheet, one shuffle shared by all measures."""
import sys,json,re; sys.path[:0]=["order"]
import numpy as np; from collections import defaultdict,Counter
from lib import PG,M
F=json.load(open("human/attack_pen_ruler/main.json")); K=json.load(open("human/attack_sheet_causes/feats.json")); E=json.load(open("human/attack_sheet_ruler/pages.json")); SH=json.load(open("oneline/sheets.json"))
g=np.random.default_rng(5); H=np.array([s["H"]+s["g"] for s in SH]); Q=np.array([s["k"][0] for s in SH]); NS=len(SH); KEY=[s["k"]+"/".join(map(str,s["fol"])) for s in SH]
def cnt(pages):
    c=Counter()
    for p in pages:
        for l,*_ in PG[p]:
            for w in l[1:-1]: c.update(a+b for a,b in zip(w,w[1:]))
    return c
CN=[cnt(s["pages"]) for s in SH]; V=sorted(set().union(*CN)); vec=lambda c:np.sqrt(np.array([c[v] for v in V],float)/max(1,sum(c.values())))
X=np.array([vec(c) for c in CN]); A=H=="1A-plants"; B=H=="2B-bathing"
def anch(i,x):
    a=A.copy();b=B.copy(); a[i]=b[i]=False; a=X[a].mean(0);b=X[b].mean(0); return (x-a)@(b-a)/((b-a)@(b-a))
an=np.array([anch(i,X[i]) for i in range(NS)]); W=X-X.mean(0); pc=W@np.linalg.svd(W,full_matrices=False)[2][0]; pc*=np.sign(np.corrcoef(pc,an)[0,1])
gp=lambda a,b:(a-b+90)%180-90; cm=lambda v:np.degrees(np.angle(np.exp(2j*np.radians(np.asarray(v,float))).mean()))/2
def sheet(f,circ=False,pages=None):
    o=[]
    for s in (pages or [s["pages"] for s in SH]):
        v=[]
        for p in s:
            try: x=f(p)
            except (KeyError,TypeError): x=None
            if x is not None and np.isfinite(x): v.append(x)
        o.append((cm(v) if circ else np.mean(v)) if v else np.nan)
    return np.array(o)
def fa(k="text",D=F,lo=1.25): return lambda p:D[p][k][0] if D[p][k][1]>=lo else None
PEN=fa(); EDGE=lambda p:E[p]["edge"] if E[p]["edge_s"]>=.26 else None
SEVEN={"pen angle":(PEN,1),"thick-thin":(lambda p:np.log(F[p]["text"][1]),0),"ink darkness":(lambda p:F[p]["dk"],0),"stroke width":(lambda p:F[p]["ink"],0),"writing height":(lambda p:F[p]["H"],0),"slant":(lambda p:K[p]["slant"],0),"word width":(lambda p:K[p]["ww"],0)}
Y7={k:(sheet(f,c),c) for k,(f,c) in SEVEN.items()}; ORD=sheet(lambda p:float(re.match(r"f(\d+)",p)[1]))
def blocks(lab,ok,m): return [i for i in (np.where((lab==h)&ok)[0] for h in sorted(set(lab))) if len(i)>=m]
def dm(v,bl,c=False):
    o=np.full(len(v),np.nan)
    for i in bl: e=gp(v[i],cm(v[i])) if c else v[i]; o[i]=e-e.mean()
    return o
def test(pos,y,c=False,lab=H,cov=(),mask=None,N=20000,m=3,rank=False):
    """inside-block correlation, covariates (also centered inside blocks) taken out of both sides; place residuals shuffled inside blocks"""
    ok=np.isfinite(y)&np.all([np.isfinite(z) for z in cov]+[np.ones(len(y),bool)],0)
    if mask is not None: ok&=mask
    bl=blocks(lab,ok,m); al=np.concatenate(bl); 
    yy=dm(y,bl,c); xx=dm(pos,bl)
    if rank:
        R=lambda v:np.concatenate([(lambda r:(r-r.mean())/len(i))(np.argsort(np.argsort(v[i])).astype(float)) for i in bl]); yy[al]=R(yy); xx[al]=R(xx)
    if cov:
        Z=np.column_stack([dm(z,bl)[al] for z in cov]); Z=Z/(Z.std(0)+1e-12); rs=lambda v:v-Z@np.linalg.lstsq(Z,v,rcond=None)[0]
    else: rs=lambda v:v
    a=rs(xx[al]); b=rs(yy[al]); r=np.corrcoef(a,b)[0,1]; ix=np.tile(np.arange(len(al)),(N,1)); s=0
    for i in bl: n=len(i); ix[:,s:s+n]=s+np.argsort(g.random((N,n)),1); s+=n
    z=a[ix]
    if cov: z=z-(z@np.linalg.pinv(Z).T)@Z.T
    z=z-z.mean(1,keepdims=True); q=b-b.mean(); z=z@q/np.sqrt((z**2).sum(1)*(q@q)); return r,(1+(abs(z)>=abs(r)-1e-12).sum())/(N+1),len(al),a,b
def show(t,*a,**k):
    r=test(*a,**k); print(f"  {t:52s} r {r[0]:+.2f} p {r[1]:.3f} n {r[2]}",flush=True); return r
