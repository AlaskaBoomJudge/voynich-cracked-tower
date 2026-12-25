"""Added sign, or existing words with those beginnings preferred? Measures where the two fakes differ."""
import sys; sys.path.insert(0,"undo/attack")
from fakes import *
def m(R):
    L=Look(R); F=[r for r in R if r["z"]=="F" and r["w"][0] in DF]; I=[r for r in R if r["z"]=="I" and r["w"][0] in DF]; kn=lambda r:L(r["w"],r["s"])>0
    g=gap(F,I,L,drop,"sign+next sign",False,B=2)["v"]; al=Counter(r["w"] for r in R); N=sum(v==1 for v in al.values()); c=Counter(al)
    for r in F: c[r["w"]]-=1; c[r["w"][1:]]+=len(r["w"])>2
    ch=[r for r in F if r["w"][1] in "CS"]
    return [100*np.mean([not kn(r) for r in F]),g[0],g[2],g[1]-g[3],100*np.mean([not kn(r) for r in ch]),len({r["w"] for r in ch})/len(ch)*100,100*np.mean([L(r["w"][1:],r["s"])>0 for r in ch]),100*np.mean([L.t[r["w"]]==0 for r in F]),sum(al[r["w"]]==1 for r in F),N-sum(v==1 for v in c.values())]
if __name__=="__main__":
    T={H:dict(v) for H,v in tables().items()}; N=["unknown%","known,next-matched","its control","after-drop vs ctl","x+ch/sh unknown%","x+ch/sh kinds/100","x+ch/sh after known%","never inside%","once-only","once-only gone"]
    print(" "*8," | ".join(N))
    for k,n in(("REAL",1),("like1",10),("like2",10),("addfit",10),("none",10)): v=np.array([m(R0 if k=="REAL" else fake(k,50+s,T)) for s in range(n)]); print(f"{k:8s}"," | ".join(f"{a:6.1f} +-{b:3.1f}" for a,b in zip(v.mean(0),v.std(0))),flush=True)
