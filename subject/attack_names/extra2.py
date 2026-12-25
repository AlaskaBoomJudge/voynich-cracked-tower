"""scribe 1 plants at the looser rarity limits: leaf borders only, false alarms, page taste; star page favourites with other nulls"""
from attack import *; from second import it
from extra_drop import drop
r=np.random.default_rng(6); k=SEC["plants, scribe 1 A"]; U,ids,L=vlines(*k); I,ii=it(*k); G=groups(ids,"page")
for q in(.005,.01,.02): core.RARE=q; print(f"scribe 1, rare<={100*q}%: leaf only ZL {border(U,G,40,r,8000)} IT {border(I,groups(ii,'page'),40,r,8000)}",flush=True)
p=lambda s: float(s.split("(")[1][:-1]); F=Flavour(U)
for n,g in(("dealt",lambda:deal(U,r)),("near .4/40",lambda:copier(U,r,.4,40)),("near .5/15",lambda:copier(U,r,.5,15)),("page taste in signs",lambda:F.draw(r)),("page copier .05",lambda:copier(U,r,.05)),("page copier .1",lambda:copier(U,r,.1))):
    z=[bt(g(),40,r,.01,R=600) for _ in range(150)]; print(f"  1% limit, {n}: median {np.median([float(s.split('(')[0]) for s in z]):.2f} <=.05 {np.mean([p(s)<=.05 for s in z]):.2f} <=.008 {np.mean([p(s)<=.008 for s in z]):.3f}",flush=True)
core.RARE=.005; k=SEC["stars, scribe 3 B, pages"]; U,ids,L=vlines(*k); G=groups(ids,"page"); X=drop(U,L,30)
def pull(U,g,l="stem",R=1500): o=stats(U,l)[2]; return round((1+sum(stats(g(),l)[2]>=o-1e-12 for _ in range(R)))/(R+1),4)
print("star pages pull: slide",pull(U,lambda:shift(U,r)),"inside leaf",pull(U,lambda:local(U,r,G)),"no paragraph first lines, slide",pull(X,lambda:shift(X,r)),flush=True)
for q in(.0025,.01): core.RARE=q; print("star pages pull, rare limit",q,pull(U,lambda:shift(U,r)))
