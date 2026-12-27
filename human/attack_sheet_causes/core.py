"""Shared engine. A = two leaves of a sheet against leaves of other sheets (left leaf with right leaf, same quire + hand label, one vote per sheet).
B = four pages of a sheet, three ways to pair them."""
import json,re,csv,math,numpy as np; from collections import defaultdict,Counter
F=json.load(open("human/attack_pen_ruler/main.json")); R=json.load(open("human/attack_sheet_causes/feats.json")); I={}
for r in open("data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace"):
    m=re.match(r"^<(f\d+[rv]\d?)>\s*<!(.*?)>",r)
    if m: I[m[1]]=dict(re.findall(r"\$([A-Z])=(\w)",m[2]))
N2={r["p"]:(float(r["thin"]),float(r["ratio"]),float(r["mean"])) for r in csv.DictReader(open("sheet_survey/nib/aligned_parts.csv")) if r["smooth"]=="2.3" and r["label"]=="all"}
IDX={r["page"]:r["i"] for r in json.load(open("sheet_survey/highres.json"))}
g=np.random.default_rng(11); gap=lambda a,b:(a-b+90)%180-90; fo=lambda p:int(re.match(r"f(\d+)",p)[1]); S=lambda p:(I[p]["Q"],I[p]["B"]); G=lambda p:(I[p]["Q"],I[p]["H"])
def cm(v): return np.degrees(np.angle(np.exp(2j*np.radians(np.asarray(v,float))).mean()))/2
mid=defaultdict(set); [mid[S(p)].add(fo(p)) for p in I if I[p].get("B")]; mid={k:sorted(v) for k,v in mid.items()}
P=[p for p in R if re.match(r"^f\d+[rv]$",p) and I[p].get("H") and len(mid[S(p)])==2]
CL=lambda p,l=1.25:F[p]["text"][1]>=l
side=lambda p:("1" if fo(p)==mid[S(p)][0] else "2")+p[-1]
def scal(f,circ=False,lim=0):
    v={p:f(p) for p in P if CL(p,lim)}; v={p:x for p,x in v.items() if x is not None and np.isfinite(x)}
    if circ: c=cm(list(v.values())); v={p:gap(x,c) for p,x in v.items()}
    return v
def leaves(v):
    L=defaultdict(list); [L[(G(p),S(p),side(p)[0])].append(x) for p,x in v.items()]; return {k:np.mean(x,0) for k,x in L.items()}
dist0=lambda a,b:np.abs(a-b)
def Atest(v,d=dist0,groups=G,n=5000,boot=2000,near=None,ret=False):
    L=leaves(v); gr=sorted({k[0] for k in L}); W=[]
    for q in gr:
        l=[k for k in L if k[0]==q and k[2]=="1"]; r=[k for k in L if k[0]==q and k[2]=="2"]; sh=[k[1] for k in l if (q,k[1],"2") in L]
        if len(r)<2 or len(l)<2 or not sh: continue
        l.sort(key=lambda k:k[1] not in sh); l=sorted([k for k in l if k[1] in sh],key=lambda k:k[1])+[k for k in l if k[1] not in sh]; r=[(q,k[1],"2") for k in l if k[1] in sh]+[k for k in r if k[1] not in sh]
        W.append((np.array([[d(L[a],L[b]) for b in r] for a in l],float),len(sh),[k[1] for k in l[:len(sh)]]))
    def st(D,m,pr,pl):
        D=D[np.ix_(pl,pr)]; s=np.diag(D)[:m]; o=np.array([np.mean(np.r_[np.delete(D[i],i),np.delete(D[:,i],i)]) for i in range(m)]); return s,o
    def tot(f): z=[st(D,m,*f(D)) for D,m,_ in W]; return np.concatenate([a[0] for a in z]),np.concatenate([a[1] for a in z])
    s,o=tot(lambda D:(np.arange(D.shape[1]),np.arange(D.shape[0]))); e=np.mean(o-s); z=np.array([(lambda a:np.mean(a[1]-a[0]))(tot(lambda D:(g.permutation(D.shape[1]),g.permutation(D.shape[0])))) for _ in range(n)]) if n else np.array([0])
    b=[np.mean((o-s)[g.integers(0,len(s),len(s))]) for _ in range(boot)]; rt=[(lambda i:s[i].mean()/o[i].mean())(g.integers(0,len(s),len(s))) for _ in range(boot)]
    out=dict(same=s.mean(),other=o.mean(),n=len(s),gap=e,lo=np.percentile(b,2.5),hi=np.percentile(b,97.5),p=(1+(z>=e).sum())/(n+1),ratio=s.mean()/o.mean(),rlo=np.percentile(rt,2.5),rhi=np.percentile(rt,97.5))
    return (out,W,s,o) if ret else out
def showA(tag,v,**k):
    a=Atest(v,**k); print(f"  {tag:44s} same {a['same']:.3g} other {a['other']:.3g} ({a['n']} sheets)  gap {a['gap']:+.3g} [{a['lo']:+.3g}, {a['hi']:+.3g}]  same/other {a['ratio']:.2f} [{a['rlo']:.2f}, {a['rhi']:.2f}]  p {a['p']:.4f}",flush=True); return a
PAIR=[[("1r","2v"),("1v","2r")],[("1r","1v"),("2r","2v")],[("1r","2r"),("1v","2v")]]
def Btest(v,d=dist0,n=20000,sideoff=True):
    X=defaultdict(dict); [X[(S(p),G(p))].update({side(p):x}) for p,x in v.items()]; X={k:x for k,x in X.items() if len(x)==4}
    if sideoff: m={s:np.mean([x[s] for x in X.values()],0) for s in ("1r","1v","2r","2v")}; r=(m["1r"]+m["2r"]-m["1v"]-m["2v"])/4; X={k:{s:x[s]-(r if s[1]=="r" else -r) for s in x} for k,x in X.items()}
    T=np.array([[sum(d(x[a],x[b]) for a,b in pr)/2 for pr in PAIR] for x in X.values()]); m=T.mean(0); K=len(T); o=T.mean(1)-T[:,0]; z=T.mean(1)[None]-T[np.arange(K)[None],g.integers(0,3,(n,K))]; p=(1+(z.mean(1)>=o.mean()).sum())/(n+1)
    i=g.integers(0,K,(4000,K)); c=lambda j:np.percentile((T[i][:,:,j]-T[i][:,:,0]).mean(1),[2.5,97.5]); return dict(m=m,K=K,leaf=(m[1]-m[0],*c(1)),nei=(m[2]-m[0],*c(2)),p=p,win=np.bincount(T.argmin(1),minlength=3),T=T,keys=list(X))
def showB(tag,v,**k):
    b=Btest(v,**k); print(f"  {tag:44s} face {b['m'][0]:.3g} leaf {b['m'][1]:.3g} neither {b['m'][2]:.3g} ({b['K']} sheets) leaf-face {b['leaf'][0]:+.3g} [{b['leaf'][1]:+.3g}, {b['leaf'][2]:+.3g}] neither-face {b['nei'][0]:+.3g} [{b['nei'][1]:+.3g}, {b['nei'][2]:+.3g}] p {b['p']:.4f} closest {b['win'].tolist()}",flush=True); return b
ANG=scal(lambda p:F[p]["text"][0],True,1.25)
def resid(v,cols,lab=True):
    """take covariates out; slopes come from differences inside quire+label groups"""
    ps=list(v); y=np.array([v[p] for p in ps]); X=np.array([[float(c(p)) for c in cols] for p in ps]); X=(X-X.mean(0))/(X.std(0)+1e-9); k=[G(p) for p in ps]; Yc=y.copy();Xc=X.copy()
    for q in set(k): i=[j for j,a in enumerate(k) if a==q]; Yc[i]-=y[i].mean(); Xc[i]-=X[i].mean(0)
    b=np.linalg.solve(Xc.T@Xc+1.0*np.eye(X.shape[1]),Xc.T@Yc); r=1-((Yc-Xc@b)**2).sum()/(Yc**2).sum(); return {p:y[j]-X[j]@b for j,p in enumerate(ps)},r
BADW=[p for p in P if not np.isfinite(R[p]["ww"])]
for k in ("ww","wh"):
    m=np.nanmean([R[p][k] for p in P])
    for p in BADW: R[p][k]=m
PH={"photo height":lambda p:R[p]["ph"],"brightness":lambda p:R[p]["br"],"warmth (red/blue)":lambda p:R[p]["rb"],"red/green":lambda p:R[p]["rg"],"left-right shade":lambda p:R[p]["shade"],"sharpness":lambda p:F[p]["sharp"],"page/line tilt":lambda p:F[p]["lt"],"parchment roughness":lambda p:R[p]["tex"],"grain, level/upright":lambda p:R[p]["gc"],"grain, diagonal":lambda p:R[p]["gs"],"visible leaf area":lambda p:R[p]["leaf"]}
AM={"stroke points":lambda p:np.log(F[p]["nt"]),"words":lambda p:np.log(R[p]["words"]),"blob height":lambda p:F[p]["H"],"word width, same words":lambda p:R[p]["ww"],"word height, same words":lambda p:R[p]["wh"]}
MX=[(lambda i:lambda p:R[p]["mix"][i])(i) for i in range(15)]
