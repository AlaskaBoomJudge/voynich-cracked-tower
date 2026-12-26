"""Only the last sign: plain pair counts learned on the same training pages (no AI)."""
import json,os,numpy as np,sys; os.environ.update(TXT="zl",D="80",LAY="3",HEADS="4",CTX="384"); sys.path.insert(0,"tinyai"); import gpt2 as g
f=g.folds(); N=len(g.V)
for k in(0,3,5):
    C=np.zeros((N,N))
    for n,s,_ in g.P:
        if f[n] not in(k,(k+1)%8): x=g.seq(n,s,False); np.add.at(C,(x[1:-1],x[2:]),1)
    u=(C.sum(0)+.1)/(C.sum()+.1*N); p=(C+2*u)/(C.sum(1,keepdims=True)+2); r=[-np.log2(p[x[1:-1],x[2:]]) for n,s,_ in g.P if f[n]==k for x in[g.seq(n,s,False)]]; print("group",k,round(np.concatenate(r).mean(),3))
