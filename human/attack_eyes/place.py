"""Same-place control from OTHER pages (cannot remove any real looking), paragraph contrast by group, ends of lines, split halves."""
from core import *
rng=np.random.default_rng(5)
def items(p):
    w=[];x=[];X=signx(p["lines"])
    for (ps,l),a in zip(p["lines"],X):
        if not ps: 
            for j in range(1,len(l)-1):
                if len(l[j])>1 and not bad(l[j]): w.append(l[j]);x.append(a[j])
    return w,np.array(x)
def cross(p,q):
    w,x=items(p);v,y=items(q)
    if len(w)<30 or len(v)<30: return None
    C=sim(w+v,"pairs")[:len(w),len(w):]; C=C-C.mean(1)[:,None]-C.mean(0)[None]+C.mean(); d=y[None]-x[:,None]; k=masks(d); return np.stack([(k*C).sum((1,2)),k.sum((1,2))],-1)
T=[];Z=[];G=[]
for g in GR:
    P=[p for p,_ in book(g)]
    for i,p in enumerate(P):
        a=page(p)
        if not a: continue
        o=[q for j,q in enumerate(P) if j!=i and q["name"][:-1]!=p["name"][:-1]]; c=[cross(p,o[j]) for j in rng.choice(len(o),6,False)]; c=[q for q in c if q is not None]; T.append(a);Z.append(np.sum(c,0));G.append(g)
S=np.array([t[0] for t in T]);Z=np.array(Z); W=S.copy(); W[:,9]=Z
show("one line down, control = other pages",W,far=(9,)); print("  curve of other pages alone",np.round(stat(np.array([Z]*10).transpose(1,0,2,3).sum(0),far=()),2)); show("5-9 lines apart, control = other pages",W,down=(5,6,7,8),far=(9,))
Q=np.array([t[2] for t in T]);G=np.array(G)
for g in GR:
    for d in (2,3,4):
        t=Q[G==g][:,d]; m=lambda t:100*t[...,0]/t[...,1]; r=np.random.default_rng(1); b=[np.subtract(*m(t[r.integers(0,len(t),len(t))].sum(0))[::-1]) for _ in range(1000)]; print(g,d,"lines apart: across a break, inside",np.round(m(t.sum(0)),2),"difference",np.round(np.nanpercentile(b,[2.5,97.5]),2),t.sum(0)[:,1])
for h in (0,1): show("pages "+("even","odd")[h],S[h::2])
