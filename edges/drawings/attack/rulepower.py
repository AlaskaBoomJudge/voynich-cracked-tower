"""Could the study's own rule ever have said 'fades'? Its rule run on its own plants with the sheet range."""
import sys; sys.path.insert(0,"..")
from practice2 import *
R=[x for x in read("ZL") if x["h"]=="1"];P=pairs(R);C=Chain(P,R,"1");W=weights(P,"1")
for n,f in {"pen habit":lambda r:C.make(R,r,"pen",*W),"carries on repainted":lambda r:C.make(R,r,"paint",*W),"straight on":lambda r:sham(R,r,P,"1")}.items():
    V=Counter();U=[]
    for k in range(100):
        z=Score(pairs(f(np.random.default_rng(k+1001))),FN); a,b=z.calc("off")[3],z.calc("raw")[3]; m=max(a,b); q=np.nanpercentile(np.maximum(z.boot("off",300)[:,3],z.boot("raw",300)[:,3]),[2.5,97.5]); U.append(q[1])
        V["fades" if m<.5 and q[1]<.75 else "carries on" if m>.5 and q[0]>.25 else "undecided"]+=1
    print(n,dict(V),"median upper end %.2f"%np.median(U),flush=True)
