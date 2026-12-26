import json,re,math,random,sys,itertools; import numpy as np; from collections import Counter,OrderedDict,defaultdict
J=json.load(open("tinyai/zl.json",encoding="utf8")); M=J["meta"]; PG=OrderedDict(J["PG"])
def key(n):
    a=re.match(r"f(\d+)([rv])",n); return int(a[1]),a[2]
def groups():
    """name -> list of sheets; a sheet = list of pages (n, side, leaf 0/1, lines). Only pages of the same style, scribe and pictures"""
    G=defaultdict(lambda:defaultdict(list))
    for n,L in PG.items():
        m=M[n]
        if not re.match(r"f\d",n): continue
        k=(m.get("L"),m.get("H"),m.get("I"))
        if n=="f115r": k=("B","3","S")
        G[k][m["Q"]+m["B"]].append((n,[l for l,_,_ in L]))
    N={("A","1","H"):"plants A, scribe 1",("B","2","H"):"plants B, scribe 2",("B","2","B"):"bathing, scribe 2",("B","3","S"):"stars, scribe 3",("A","1","P"):"jars, scribe 1"}
    return {v:dict(G[k]) for k,v in N.items()}
def feats(lines,kind):
    c=Counter()
    for l in lines:
        for w in l:
            if kind=="words": c[w]+=1
            else:
                q="^"+w+"$"; n=2 if kind=="pairs" else 3; c.update(q[i:i+n] for i in range(len(q)-n+1))
    return c
def matrix(units,kind):
    """units: list of line lists -> likeness matrix (cosine, square roots of shares, group mean taken off, rare features down)"""
    C=[feats(u,kind) for u in units]; V={k:i for i,k in enumerate(sorted({k for c in C for k in c}))}; X=np.zeros((len(C),len(V)))
    for i,c in enumerate(C):
        for k,v in c.items(): X[i,V[k]]=v
    X=X[:,(X>0).sum(0)>1]; X=np.sqrt(X/np.maximum(X.sum(1,keepdims=True),1)); X-=X.mean(0); X/=np.linalg.norm(X,axis=1,keepdims=True)+1e-12; return X@X.T
def path(S,tries=30,seed=0):
    """order with the largest sum of neighbor likeness: exact up to 9 units, else restarts with 2-opt and moves"""
    n=len(S)
    if n<=9:
        best=max((p for p in itertools.permutations(range(n)) if p[0]<p[-1]),key=lambda p:sum(S[a,b] for a,b in zip(p,p[1:]))); return list(best)
    r=random.Random(seed); f=lambda p:S[p[:-1],p[1:]].sum(); B=None
    for _ in range(tries):
        p=np.array(r.sample(range(n),n)); v=f(p); go=True
        while go:
            go=False
            for i in range(n):
                for j in range(i+1,n):
                    for q in (np.r_[p[:i],p[i:j+1][::-1],p[j+1:]],np.insert(np.delete(p,i),j,p[i]),np.insert(np.delete(p,j),i,p[j])):
                        x=f(q)
                        if x>v+1e-12: p,v,go=q,x,True
        if B is None or v>B[0]: B=(v,p)
    return list(map(int,B[1]))
def line1(S):
    """order along the main direction of change"""
    w,U=np.linalg.eigh(S); return list(map(int,np.argsort(U[:,-1])))
def tau(a,b):
    ra=np.argsort(a); rb=np.argsort(b); n=len(a); i,j=np.triu_indices(n,1); return abs(float(np.mean(np.sign(ra[i]-ra[j])*np.sign(rb[i]-rb[j]))))
def near(a,b):
    e=lambda p:{frozenset(x) for x in zip(p,p[1:])}; return len(e(a)&e(b))/(len(a)-1)
