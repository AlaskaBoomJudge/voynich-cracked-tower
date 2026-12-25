"""bundle number, project's own measure (process.full); author's fakes with new seeds; my own partial-record fake"""
import sys; sys.argv=["x"]
from process import *
import pickle
def partial(L,b,share,seed,tau=(3,5,4,4,6,3)):
    """six settings, each redrawn by itself at its own times. A share of the words is chosen to suit all six (strength b), the rest ignore them. Same 500-word stretch, own joins."""
    r=np.random.default_rng(seed); q=collections.Counter(); ca=collections.Counter(); cb=collections.Counter()
    for x in L:
        for u,v in zip(x,x[1:]): q[u[-2:],v[:2]]+=1; ca[u[-2:]]+=1; cb[v[:2]]+=1
    N=sum(ca.values()); O=[]; i=0; st=[None]*6
    while i<len(L):
        j=i;n=0
        while j<len(L) and n<500: n+=len(L[j]); j+=1
        c=collections.Counter(w for x in L[i:j] for w in x); ty=list(c); p=np.array([c[w] for w in ty],float); cp=p.cumsum()/p.sum(); FX=np.array([[str(f(w)) for f in VF] for w in ty]); s2=[w[:2] for w in ty]; f0=collections.Counter(x[0] for x in L[i:j]); fw=np.array([f0[w]+.02 for w in ty]); jc={}
        for x in L[i:j]:
            o=[]
            for k in range(len(x)):
                for f in range(6):
                    if st[f] is None or r.random()<1/tau[f]: st[f]=FX[cp.searchsorted(r.random()),f]
                if k==0: w=fw
                else:
                    a=o[-1][-2:]
                    if a not in jc: jc[a]=p*np.array([(q[a,z]+.5)/(ca[a]*cb[z]/N+.5) for z in s2])
                    w=jc[a]
                if r.random()<share: w=w*np.exp(b*(FX==np.array(st)).sum(1))
                z=w.cumsum(); o.append(ty[z.searchsorted(r.random()*z[-1])])
            O.append(o)
        i=j
    return O
def job(a):
    kind,e,sd,b=a; L=VO[e,"23"]
    if kind=="VOYNICH": X=L; s=0
    elif kind in("process","memory"): X=maker(L,kind,b,sd); s=b
    else:
        g=m13(L); lo,hi=0.,1.
        for it in range(7):
            s=(lo+hi)/2
            if m13(partial(L,b,s,sd+it),8)<g: lo=s
            else: hi=s
        X=partial(L,b,s,sd+99)
    o=full(M(X,VF),R=40,seed=sd); pl=[o[f"v{k}"][0]/o[f"m{k}"][0] for k in(1,2,3)]; return a,s,o["bundle"][0],o["mean13"][0],o["far23"][0],pl
if __name__=="__main__":
    J=[("VOYNICH","ZL",11,0),("VOYNICH","IT",11,0)]+[(k,"ZL",sd,b) for k,b in(("process",.6),("memory",.28)) for sd in range(301,308)]+[("part of words",e,sd,b) for b in(1.,1.5,2.5) for e,ss in(("ZL",(401,501,601)),("IT",(701,))) for sd in ss]
    with Pool(5) as p:
        for a,s,bu,m,f,pl in p.imap(job,J,chunksize=1): print(f"{a[0]:14s} {a[1]} seed{a[2]} strength {a[3]} share/beta {s:.2f} | bundle {bu:5.2f} (1,2,3 apart {pl[0]:.1f} {pl[1]:.1f} {pl[2]:.1f}) | mean {m:.2f} far {f:.2f}",flush=True)
