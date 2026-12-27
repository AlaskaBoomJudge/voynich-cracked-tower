"""Other hand signals and the spelling: by sheet, by face."""
from core import *
from scipy.stats import spearmanr
OK=[p for p in P]; J=json.load(open("tinyai/zl.json")) if False else None
sg={"ANGLE":ANG,"slant of upright strokes":scal(lambda p:R[p]["slant"]),"thick against thin":scal(lambda p:np.log(F[p]["text"][1])),"ink darkness":scal(lambda p:F[p]["dk"]),"stroke width":scal(lambda p:F[p]["ink"]),"blob height":scal(lambda p:F[p]["H"]),"word width, same words":scal(lambda p:R[p]["ww"]),"word height, same words":scal(lambda p:R[p]["wh"]),"thick/thin, 2nd ruler":scal(lambda p:np.log(N2[p][1]) if p in N2 else None),"stroke width, 2nd ruler":scal(lambda p:np.log(N2[p][2]) if p in N2 else None)}
ctl=[PH[k] for k in ("brightness","warmth (red/blue)","red/green","sharpness","photo height","parchment roughness")]
print("BY SHEET, then the same with brightness, colour, sharpness, photo size, roughness taken out")
for n,v in sg.items(): showA(n,v); showA("    photo out",resid(v,ctl)[0])
print("\nBY FACE")
for n,v in sg.items(): showB(n,v); showB("    photo out",resid(v,ctl)[0])
W={}
for r in open("data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace"):
    m=re.match(r"^<(f\d+[rv]\d?)\.\d+\w?,(.)P(.)[^>]*>\s*(.*)",r)
    if m: t=re.sub(r"<[^>]*>|\{[^}]*\}",".",m[4]); t=re.sub(r"\[([^:\]]*)[^\]]*\]",r"\1",t); W.setdefault(m[1],[]).extend(w for w in re.split(r"[.,\s]+",t) if re.fullmatch(r"[a-z]+",w))
W={p:w for p,w in W.items() if p in P and len(w)>=30}
def prof(fn):
    C={p:Counter(x for w in ws for x in fn(w)) for p,ws in W.items()}; voc=sorted({k for c in C.values() for k in c}); ix={k:i for i,k in enumerate(voc)}; o={}
    for p,c in C.items(): v=np.zeros(len(voc)); [v.__setitem__(ix[k],n) for k,n in c.items()]; o[p]=np.sqrt(v/v.sum())
    return o
TX={"sign pairs in words":prof(lambda w:["^"+w[0]]+[w[i:i+2] for i in range(len(w)-1)]+[w[-1]+"$"]),"whole words":prof(lambda w:[w])}
hd=lambda a,b:np.linalg.norm(a-b)
print("\nTEXT (distance between spelling profiles; word pages:",len(W),")")
for n,v in TX.items():
    showA(n+", by sheet",v,d=hd); showB(n+", by face",v,d=hd)
    for h in "123": showA("    label "+h,{p:x for p,x in v.items() if I[p]["H"]==h},d=hd); showB("    label "+h,{p:x for p,x in v.items() if I[p]["H"]==h},d=hd)
print("\nDO TEXT AND ANGLE GO TOGETHER? leaf pairs, same quire and label; rank corr of the two distances; shuffle leaves' angles inside the group")
La=leaves(ANG)
for n,v in TX.items():
    Lt=leaves(v); ks=[k for k in La if k in Lt]
    for tag,kp in (("other sheets only",lambda a,b:a[1]!=b[1]),("all",lambda a,b:True)):
        pr=[(a,b) for i,a in enumerate(ks) for b in ks[i+1:] if a[0]==b[0] and kp(a,b)]; gp=[a[0] for a,b in pr]
        def st(M):
            x=np.array([hd(Lt[a],Lt[b]) for a,b in pr]); y=np.array([abs(M[a]-M[b]) for a,b in pr])
            for q in set(gp): i=[j for j,k in enumerate(gp) if k==q]; x[i]-=x[i].mean(); y[i]-=y[i].mean()
            return np.corrcoef(x,y)[0,1]
        o=st(La); z=[]
        for _ in range(500):
            M={}
            for q in set(gp): k=[a for a in ks if a[0]==q]; [M.__setitem__(a,La[k[j]]) for a,j in zip(k,g.permutation(len(k)))]
            z.append(st(M))
        print(f"  {n}, {tag}: {o:+.2f}, {len(pr)} pairs, p {np.mean(np.array(z)>=o):.3f}")
    # same-sheet gap in angle with text distance taken out
    pr=[(a,b) for i,a in enumerate(ks) for b in ks[i+1:] if a[0]==b[0]]; y=np.array([abs(La[a]-La[b]) for a,b in pr]); t=np.array([hd(Lt[a],Lt[b]) for a,b in pr]); s=np.array([a[1]==b[1] for a,b in pr],float); gp=np.array([str(a[0]) for a,b in pr])
    for q in set(gp): i=gp==q; y[i]-=y[i].mean();t[i]-=t[i].mean();s[i]-=s[i].mean()
    print("   same-sheet drop in angle distance: alone %.2f, with text distance held %.2f"%(np.linalg.lstsq(s[:,None],y,rcond=None)[0][0],np.linalg.lstsq(np.c_[s,t],y,rcond=None)[0][0]))
print("\nDO THE SIGNALS CHANGE TOGETHER ACROSS FACES? size and sign of face difference against the angle's")
def contr(v):
    X=defaultdict(dict); [X[S(p)].update({side(p):x}) for p,x in v.items()]; return {k:(x["1r"]+x["2v"]-x["1v"]-x["2r"])/2 for k,x in X.items() if len(x)==4}
ca=contr(ANG)
for n,v in list(sg.items())[1:]: c=contr(v); ks=[k for k in ca if k in c]; a=spearmanr([ca[k] for k in ks],[c[k] for k in ks]); b=spearmanr([abs(ca[k]) for k in ks],[abs(c[k]) for k in ks]); print(f"  {n:26s} signed {a[0]:+.2f} (p {a[1]:.2f}) size {b[0]:+.2f} (p {b[1]:.2f})")
