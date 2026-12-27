"""The claim's own stroke cache, stored boxes against corrected boxes; and which of three joins to the back top is strongest."""
import numpy as np,json; from stars import arrow,LV,table,H,O,F,SH; from lib import z,BX
import itertools
MP=json.load(open("starink/maps.json")); ex=[l for l in LV if l not in(104,115)]
def inside(p):
    c=z(p); q=MP[p]; u=np.linalg.solve(np.array([[q[1],q[2]],[q[4],q[5]]]),np.array([c["x"]-q[0],c["y"]-q[3]])); i=np.zeros(len(c["x"]),bool)
    for w,x,y,a,b in BX[p]: i|=(u[0]>=x-2)&(u[0]<=x+a+2)&(u[1]>=y-2)&(u[1]<=y+b+2)
    n=int(c["lab"].max())+1; return (np.bincount(c["lab"],weights=i,minlength=n)/np.maximum(np.bincount(c["lab"],minlength=n),1))[c["lab"]]>.5
M={}
for fixed in(0,1):
    for l in LV:
        for s in "rv":
            p=f"f{l}{s}"; c=z(p); t=inside(p) if fixed else c["inb"]>.5; y=c["y"][t]; a,b=np.quantile(y,[.25,.75]); M[fixed,"dark",p]=[np.log(np.median(c["dk"][t][q])) for q in(y<=a,y>=b)]; M[fixed,"width",p]=[np.log(np.mean(c["ink"][t][q])) for q in(y<=a,y>=b)]
for m in("dark","width"):
    for fixed in(0,1):
        for L in(LV,ex): arrow(np.array([M[fixed,m,f"f{l}r"]+M[fixed,m,f"f{l}v"] for l in L]),L,tag=f"claim's cache {m}, {'corrected' if fixed else 'stored'} boxes, {len(L)}")
print("\nis front foot > back top stronger than front foot > back foot (same skin, no direction needed)? flips by leaf")
for t,D in(("own 2014",H),("own 2004",O),("starink",F)):
    for L in(LV,ex):
        x=table(D,leaves=L); x=(x-x.mean(0))/x.std(0); d=x[:,1]*x[:,2]-x[:,1]*x[:,3]; e=np.array(list(itertools.product((1,-1),repeat=len(d)))); print(f"  {t} {len(L)}: {np.mean(x[:,1]*x[:,2]):+.2f} against {np.mean(x[:,1]*x[:,3]):+.2f}, p {np.mean(abs(e@d)>=abs(d.sum())-1e-9):.2f}")
