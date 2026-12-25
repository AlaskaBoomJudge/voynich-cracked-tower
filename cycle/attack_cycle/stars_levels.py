import sys; sys.path.insert(0,"../order")
from stars import *
def same(X,Xa,Xb,ix):
    a=D.cen(Xa);b=D.cen(Xb); w=D.w[ix]; return float(((a[ix]*b[ix]).sum(1)*w).sum()/w.sum())
real={}
for h in "ab":
    ix=np.flatnonzero(hf==h); real[h]=same(X,Xa,Xb,ix); print(h,len(ix),TH[h].round(3),TH[h].sum(),"direct",real[h],"k",K[ix].min(),K[ix].max())
for kind in("fitted levels","cycle 12 100 book regular","cycle 12 50 book regular"):
    o={h:[] for h in "ab"}
    for s in range(15):
        u=make(kind,np.random.default_rng(5000+s)); x=feats(u)[:3]; [o[h].append(same(*x,np.flatnonzero(hf==h))) for h in "ab"]
    print(kind,{h:(np.mean(v).round(3),(np.mean(v)/real[h]).round(2)) for h,v in o.items()})
print(Counter(p["p"] for p in pg)); print({p["n"]:(p["m"].get("H"),p["m"].get("L"),p["m"].get("B")) for p in load("ZL") if re.match("f1(0[3-9]|1)",p["n"])})
