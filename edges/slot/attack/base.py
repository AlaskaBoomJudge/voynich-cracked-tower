"""Planted slot in existing look-alike families: ordinary rate, rate after planting, and z of the TRUE family on all six sheets (no search, no rate cap)."""
import sys;sys.path.insert(0,sys.argv[1]);sys.argv=[sys.argv[0],sys.argv[1],"x"]
import lib
from drive import *
for q in(.8,1.0):
  for t,test in TESTS.items():
    out=[]
    for s in range(4):
        base=pour(tokens(f"recut/texts/seam_ZL_23_{s+1}.txt"));r=random.Random(s);V=[w for p,h,L in base for l in L for w in l if test(w)];O=[]
        for p,sh,L in base:
            L=[list(l) for l in L];I=[(i,j) for i,l in enumerate(L) for j in range(1,len(l)-1)]
            if I and r.random()<q: i,j=I[min(len(I)-1,max(0,int(len(I)*r.gauss(.6,.15))))];L[i][j]=r.choice(V)
            O.append((p,sh,L))
        lib.FIX.clear();lib.FIX["t"]=test
        a=lib.run(base,True,K=200,seed=s)["fixed"]["t"];b=lib.run(O,True,K=200,seed=s)["fixed"]["t"];out.append((a[2],b[2],b[0]))
    print(q,t,"ordinary %.2f planted %.2f"%tuple(np.mean(out,0)[:2]),"z",[round(float(x[2]),1) for x in out],flush=True)
