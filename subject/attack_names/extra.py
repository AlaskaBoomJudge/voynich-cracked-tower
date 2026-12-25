"""rarity 1% and 2%: do they survive dropping first lines? IT too. And page border vs paragraph start inside the page."""
from attack import *; from second import it
r=np.random.default_rng(5)
def drop(U,L,lo):
    X=[]
    for u,z in zip(U,L):
        z2=z+[(len(u),0)]; X.append([w for (a,t),(b,_) in zip(z2,z2[1:]) if not t for w in u[a:b]])
    return [x for x in X if len(x)>=lo]
def dealmid(U,L):
    """control for line position: words dealt again inside classes (paragraph first line / line start / line end / middle), whole section"""
    C=defaultdict(list);K=[]
    for j,(u,z) in enumerate(zip(U,L)):
        z2=z+[(len(u),0)]
        for (a,t),(b,_) in zip(z2,z2[1:]):
            for i in range(a,b): k=(bool(t),"s" if i==a else "e" if i==b-1 else "m"); C[k].append(u[i]); K.append((j,k))
    for k in C: C[k]=iter([C[k][i] for i in r.permutation(len(C[k]))])
    o=[[] for _ in U]
    for j,k in K: o[j].append(next(C[k]))
    return o
for sec,k in SEC.items():
    D={"page":40,"par":20}[k[3]]; U,ids,L=vlines(*k); I,_=it(*k); X=drop(U,L,30 if k[3]=="page" else 12)
    print(sec); [print(f"   rare<= {100*q}%: ZL {bt(U,D,r,q)}  IT {bt(I,D,r,q)}  IT slide {bt(I,D,r,q,null='slide')} ZL no paragraph first lines {bt(X,D,r,q)}") for q in(.005,.01,.02)]
    for q in(.005,.01):
        z=[]
        for _ in range(100): s=bt(dealmid(U,L),D,r,q,R=400); z.append((float(s.split("(")[0]),float(s.split("(")[1][:-1])))
        z=np.array(z); print(f"   dealt inside line-position classes, {100*q}%: mean ratio {z[:,0].mean():.2f}, share as low as ZL {np.mean(z[:,0]<=float(bt(U,D,r,q).split('(')[0])):.2f}, share chance<=.05 {np.mean(z[:,1]<=.05):.2f} <=.008 {np.mean(z[:,1]<=.008):.2f}",flush=True)
