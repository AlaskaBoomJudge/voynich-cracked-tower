import sys; sys.path.insert(0,"../order")
from pages_practice import *
# is the planted 'page-to-page difference' really as large as the book's? compare direct split-half strength
def same(X,Xa,Xb,D,ix):
    a=D.cen(Xa);b=D.cen(Xb); w=D.w[ix]; return float(((a[ix]*b[ix]).sum(1)*w).sum()/w.sum())
print("nuisance names leaf sheet quire side f3 f10 f30 alone")
real={}
for h in "123":
    ix=np.flatnonzero(hh==h); real[h]=same(X,Xa,Xb,D,ix); print("scribe",h,"n",len(ix),"fit",TH[h].round(3),"sum",TH[h].sum().round(3),"direct split-half",round(real[h],3), "kinds",Counter(np.array(g)[ix]))
for kind in("fitted levels","page random","cycle 12 100 book regular","cycle 12 25 book regular"):
    o={h:[] for h in "123"}
    for s in range(15):
        rng=np.random.default_rng(5000+s); u=make(kind,rng); x=feats(u)[:3]; [o[h].append(same(*x,D,np.flatnonzero(hh==h))) for h in "123"]
    print(kind,{h:(round(np.mean(v),3),"x real",round(np.mean(v)/real[h],2)) for h,v in o.items()})
print([(p["n"],p["pos"]) for p in pg][::6])
print({h:(int(pos[hh==h].min()),int(pos[hh==h].max())) for h in "123"})
print("clocks:",Counter((a[0],a[3]) for a in D.names))
