"""Own test, sharing only the file reader with the study. Words -> first sign, last sign, signs contained (z-scored page rates).
Pages: inside scribe+picture kind. Two chances, no fitted model: (a) whole sheets swapped between places inside the quire; (b) swapped anywhere in the scribe's stretch, slow trend taken off first.
Star list: circular shifts are no use, so whole pages' paragraph runs are kept and pages are shuffled in order (c), and paragraphs shuffled inside pages (d).
Cycle score = mean likeness at lag kT minus at the other lags within the same span of lags (different sheets only)."""
import sys; sys.path.insert(0,"../order")
from lib import load,parts
import numpy as np,re
from collections import Counter,defaultdict
import pages
rng=np.random.default_rng(424242)
def F(units):
    al=sorted({c for u in units for w in u for c in w}); W=[[("f",w[0]) for w in u]+[("l",w[-1]) for w in u]+[("c",c) for w in u for c in set(w)] for u in units]
    tot=Counter(x for r in W for x in r); nw=sum(map(len,units)); K=[k for k,v in tot.items() if .03<v/nw<.97]; X=np.array([[Counter(r)[k]/len(u) for k in K] for r,u in zip(W,units)]) if 0 else np.array([(lambda c,n:[c[k]/n for k in K])(Counter(r),len(u)) for r,u in zip(W,units)])
    p=np.array([tot[k]/nw for k in K]); return (X-p)/np.sqrt(p*(1-p))
def resid(X,g,pos,w,deg):
    X=X.copy()
    for q in sorted(set(g)):
        i=np.flatnonzero(np.array(g)==q); t=(pos[i]-pos[i].mean())/max(1,np.ptp(pos[i])); A=np.vander(t,1+(deg if len(i)>8 else 0)); s=np.sqrt(w[i])[:,None]; X[i]-=A@np.linalg.lstsq(A*s,X[i]*s,rcond=None)[0]
    return X
def scores(L,ok,wt,pos,Ts):
    i,j=np.nonzero(np.triu(ok,1)); d=abs(pos[i]-pos[j]); l=L[i,j]; w=wt[i]*wt[j]; mx=d.max()+1; n=np.bincount(d,w,mx); s=np.bincount(d,w*l,mx); out=[]
    lo=np.bincount(np.minimum(d,mx-1),w,mx)
    dd=np.arange(mx)
    for T in Ts:
        r=(dd>T/2)&(dd<=min(mx-1,6*T+T//2)); c=np.cos(2*np.pi*dd/T); a=n*r; m=(a*c).sum()/a.sum(); out.append((s*r*(c-m)).sum()/np.sqrt((a*(c-m)**2).sum()))
        e=(dd%T==0)*1.; m=(a*e).sum()/a.sum(); out.append((s*r*(e-m)).sum()/np.sqrt((a*(e-m)**2).sum()))
    return np.array(out)
def fam(t,O): m,s=O.mean(0),O.std(0); z=(t-m)/s; Q=((O-m)/s).max(1); return ((Q>=z.max()).sum()+1)/(len(O)+1),z
def runpages(ed,plant=None,B=1500,mode="quire"):
    pg=pages.setup(ed) if isinstance(ed,str) else ed; h=np.array([p["h"] for p in pg]); g=[p["g"] for p in pg]; pos=np.array([p["pos"] for p in pg]); sh=np.array([p["q"]+p["b"] for p in pg]); q=np.array([p["q"] for p in pg]); w=np.array([len(p["w"]) for p in pg],float); w=w/(w+100); U=[p["w"] for p in pg] if plant is None else plant
    X=F(U); X=resid(X,g,pos,w,1 if mode=="quire" else 2); L=X@X.T; ok=(h[:,None]==h)&(sh[:,None]!=sh); Ts=list(range(3,41)); t=scores(L,ok,w,pos,Ts)
    slots=defaultdict(list)
    for i in range(len(pg)): slots[sh[i]+h[i]].append(i)
    grp=defaultdict(list); [grp[(q[v[0]] if mode=="quire" else "")+h[v[0]]].append(s) for s,v in slots.items()]
    O=[]
    for _ in range(B):
        p2=pos.copy()
        for v in grp.values():
            for a,b in zip(v,rng.permutation(len(v))):
                A=slots[a]; Bn=slots[v[b]]
                for k,i in enumerate(A): p2[i]=pos[Bn[k]] if k<len(Bn) else pos[Bn[-1]]+k-len(Bn)+1
        O.append(scores(L,ok,w,p2,Ts))
    p,z=fam(t,np.array(O)); nm=[(T,k) for T in Ts for k in("smooth","same")]; o=np.argsort(-z)[:4]; return p,[(nm[i],round(z[i],1)) for i in o],{T:(round(z[2*Ts.index(T)],1),round(z[2*Ts.index(T)+1],1)) for T in(7,12,28,29,30)}
if __name__=="__main__":
    for ed in("ZL","IT"):
        for m in("quire","any"): print(ed,"pages, sheets swapped:",m,*runpages(ed,mode=m),flush=True)
    import stars
    for ed in("ZL","IT"):
        r=stars.setup(ed); k=np.array([x["k"] for x in r]); hf=np.array([x["half"] for x in r]); P=np.array([x["p"] for x in r]); w=np.array([len(x["w"]) for x in r],float); w=w/(w+100); X=F([x["w"] for x in r]); X=resid(X,list(P),k,w,0); L=X@X.T; ok=(hf[:,None]==hf); Ts=list(range(3,41)); t=scores(L,ok,w,k,Ts); O=[]
        for _ in range(3000):
            k2=k.copy()
            for x in set(P): i=np.flatnonzero(P==x); k2[i]=k[rng.permutation(i)]
            O.append(scores(L,ok,w,k2,Ts))
        O=np.array(O); p,z=fam(t,O); nm=[(T,s) for T in Ts for s in("smooth","same")]; print(ed,"star list, paragraphs shuffled inside pages, T 3-40: p",p,[(nm[i],round(z[i],1)) for i in np.argsort(-z)[:4]],"T7,12,28,29,30:",[(T,z[2*(T-3)].round(1),z[2*(T-3)+1].round(1)) for T in(7,12,28,29,30)],flush=True)
