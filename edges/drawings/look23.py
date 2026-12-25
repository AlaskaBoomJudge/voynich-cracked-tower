"""Afterthought, chosen after the run: scribes 2/3 show SOME raw tie at drawings that is not the ordinary one. What is it?"""
from base2 import *
for src in FILES:
  P=pairs(read(src))
  for sc in("1","2","23"):
    g=[p for p in P if p[3]=="g" and p[2] in sc]
    def go(g,key,nm,show=False):
        a=code([p[8][-1] for p in g]);b=code([p[9][0] for p in g]);k=code([key(p) for p in g]);r=np.random.default_rng(1);na=a.max()+1
        cnt=lambda b:np.bincount(a*50+b,minlength=50*na).reshape(-1,50)
        def mi(b): N=cnt(b)/len(a);e=N.sum(1,keepdims=True)*N.sum(0);q=N>0;return (N[q]*np.log2(N[q]/e[q])).sum()
        o2=np.argsort(k,kind="stable");L=[];S=[]
        for _ in range(2000): c=b.copy();c[o2]=b[np.lexsort((r.random(len(k)),k))];L.append(mi(c));S.append(cnt(c))
        t=mi(b);print(f"{src} {sc:2s} {nm:34s} n {len(g)} {t:.3f} against {np.mean(L):.3f}+-{np.std(L):.3f}, shuffles as high {np.mean(np.array(L)>=t):.4f}")
        if show:
            m=np.mean(S,0);s=np.std(S,0);N=cnt(b);z=(N-m)/np.maximum(s,.6);ua=np.unique([p[8][-1] for p in g]);ub=np.unique([p[9][0] for p in g])
            for i in np.argsort(-abs(z).ravel())[:8]: x,y=divmod(i,50); print(f"      -{ua[x]} | {ub[y]}-  seen {N[x,y]} expected {m[x,y]:.1f}")
    go(g,lambda p:p[0],"within page",True);go(g,lambda p:(p[0],p[7]),"within page and top line or not");go([p for p in g if len(p[8])>1 and len(p[9])>1],lambda p:p[0],"no one-sign words");go([p for p in g if not p[7]],lambda p:p[0],"no top lines")
