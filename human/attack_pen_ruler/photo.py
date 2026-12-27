"""Damage real photos: blur, smaller writing, more/less darkness, noise. Words only. Then what goes with thick/thin across pages."""
from lib import *
F=json.load(open("human/attack_pen_ruler/main.json")); MD=["as is","blur 0.7","blur 1.2","writing 80%","writing 65%","ink 60% as dark","noise 8"]
def inb(p,x,y):
    q=np.zeros((2400,1500),bool); s=z(p); t=s["inb"]>.5; q[s["y"][t].round().astype(int),s["x"][t].round().astype(int)]=1; q=nd.binary_dilation(q,np.ones((5,5))); return q[np.clip(y.round().astype(int),0,2399),np.clip(x.round().astype(int),0,1499)]
def one(p):
    a=load(D1+p+".jpg"); o=[]; g=np.random.default_rng(1)
    for m in MD:
        f=1.; b=a
        if m[:4]=="blur": b=nd.gaussian_filter(a,(float(m[5:]),)*2+(0,))
        if m[:7]=="writing":
            f=float(m[8:10])/100; s=np.asarray(Image.fromarray(a.astype(np.uint8)).resize((round(1400*f),round(a.shape[0]*f)),Image.LANCZOS),np.float32); b=np.zeros_like(a)+np.median(a,(0,1)); b[:s.shape[0],:s.shape[1]]=s
        if m[:3]=="ink": d,_,_=dark(a); bg=a.mean(2)/np.maximum(1-d,.05); b=a+(bg-a.mean(2))[...,None]*.4*(d>.08)[...,None]
        if m[:5]=="noise": b=np.clip(a+g.normal(0,8,a.shape[:2])[...,None],0,255)
        s=strokes(b); t=inb(p,s[2]/f,s[3]/f); o.append(fitw(s[0][t]-F[p]["lt"],s[1][t],np.ones(t.sum())) if t.sum()>1000 else None)
    return p,o
if __name__=="__main__":
    g=np.random.default_rng(5); Q={}
    for n,k in GR.items():
        v=[p for p in ALL if K(p)==k and F[p].get("text")]; Q[n]=list(g.permutation(v)[:16])
    with ProcessPoolExecutor(3) as e: O=dict(e.map(one,sum(Q.values(),[])))
    print("change against the untouched photo: angle, and thick/thin (median)")
    for n,v in [("all",sum(Q.values(),[])),*Q.items()]:
        print(n,len(v),"pages")
        for i,m in enumerate(MD):
            q=[p for p in v if O[p][i] and O[p][0]]; f=lambda q:cm([gap(O[p][i][0],O[p][0][0]) for p in q]); d=[abs(gap(O[p][i][0],O[p][0][0])) for p in q]; print(f"   {m:16s} angle {f(q):+.1f} {ci(boots(q,f,500))} typical size {np.median(d):.1f}  thick/thin {np.median([O[p][i][1] for p in q]):.2f}")
    P=[p for p in ALL if F[p].get("text")]; from scipy.stats import spearmanr
    col=("H","sharp","dk","ink"); print("\nthick/thin (words only) rank correlation:",{c:round(float(spearmanr([F[p]["text"][1] for p in P],[F[p][c] for p in P])[0]),2) for c in col}," angle:",{c:round(float(spearmanr([F[p]["text"][0] for p in P],[F[p][c] for p in P])[0]),2) for c in col})
    print("published thick/thin against share of marks that are not words:",round(float(spearmanr([F[p]["full"][1] for p in P],[F[p]["share"] for p in P])[0]),2))
    a,b=("1","H"),("3","S")
    for nm,V in (("published",lambda p:F[p]["full"][1]),("words only",lambda p:F[p]["text"][1])):
        A=[p for p in P if K(p)==a]; B=[p for p in P if K(p)==b]; f=lambda q:np.median([V(p) for p in q]); print(f"label 3 stars minus label 1 plants, thick/thin, {nm}: {f(B)-f(A):+.2f} {ci(boots(B,f)-boots(A,f,seed=2))}")
    for cs in (("H",),("sharp",),("dk",),("H","sharp","dk")):
        def ad(q):
            X=np.array([[1,K(p)==b]+[F[p][c] for c in cs] for p in q],float); X[:,2:]=(X[:,2:]-X[:,2:].mean(0))/X[:,2:].std(0); return np.linalg.lstsq(X,[F[p]["text"][1] for p in q],rcond=None)[0][1]
        q=[p for p in P if K(p) in (a,b)]; print("   words only, adjusted for",cs,f"{ad(q):+.2f} {ci(boots(q,ad))}")
