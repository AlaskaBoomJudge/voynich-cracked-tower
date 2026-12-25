"""Train on equal amounts of bathing and scribe 1 plant pages only; other sheets held out. args: group seed mode(eq|full)"""
import os,sys
os.environ.update(CUDA_VISIBLE_DEVICES="",D="80",LAY="3",HEADS="4",CTX="384",DROP="0.1",TXT="zl",STEPS="5000")
from gpt2 import *; torch.set_num_threads(3)
k=int(sys.argv[1]); seed=int(sys.argv[2]); mode=sys.argv[3]; f=folds(); va=(k+1)%8
kd=lambda n:"b" if meta[n]["I"]=="B" else "a" if (meta[n]["I"],meta[n].get("L"),meta[n].get("H"))==("H","A","1") else None
if mode=="full": TR=[seq(n,s,False) for n,s,_ in P if f[n] not in(k,va)]; VA=[seq(n,s,False) for n,s,_ in P if f[n]==va]
else:
    r=np.random.default_rng(seed); pick=lambda c,t:[(n,s) for n,s,_ in P if kd(n)==c and t(f[n])]
    b=pick("b",lambda i:i!=k); a=pick("a",lambda i:i!=k); sh=sorted({sheet(n) for n,_ in b}); v=sh[seed%len(sh)]   # one bathing sheet and as many plant pages stop the training
    vb=[(n,s) for n,s in b if sheet(n)==v]; b=[x for x in b if sheet(x[0])!=v]; S=sorted({sheet(n) for n,_ in a}); r.shuffle(S); S=[tuple(x) for x in S]
    N=sum(len(s) for _,s in vb); vs=[];t=0
    while t<N*.6: h=S.pop(); vs.append(h); t+=sum(len(s) for n,s in a if sheet(n)==h)
    va_=[(n,s) for n,s in a if sheet(n) in vs]; a=[x for x in a if sheet(x[0]) not in vs]; NA=sum(len(s) for _,s in a); NB=sum(len(s) for _,s in b); m=min(NA,NB)
    def cut(X):
        X=list(X); r.shuffle(X); o=[];t=0
        for n,s in X:
            s=s[:m-t]
            if len(s)>1: o.append(seq(n,s,False)); t+=len(s)
        return o,t
    ta,ca=cut(a); tb,cb=cut(b); TR=ta+tb; VA=[seq(n,s,False) for n,s in vb+va_]; print("training signs plants",ca,"bathing",cb,flush=True)
M,v,st=train(TR,VA,seed,log=lambda *a,**q:None,limit=1500)
R={n:rate(M,seq(n,s,False))[1:] for n,s,_ in P if f[n]==k}; np.savez(f"tinyai/attack/{mode}_{k}_{seed}.npz",**R)
g=lambda c:sum(R[n].sum() for n in R if kd(n)==c)/max(1,sum(len(R[n]) for n in R if kd(n)==c))
o={n:x for n,x in np.load(f"tinyai/gpu/f{k}_s1.npz").items()}; h=lambda c:sum(o[n].sum() for n in o if kd(n)==c)/max(1,sum(len(o[n]) for n in o if kd(n)==c))
print(mode,"group",k,"step",st,"val",round(v,3),"| bathing",round(g("b"),3),"plants A1",round(g("a"),3),"gap",round(g("a")-g("b"),3),"| published copy: bathing",round(h("b"),3),"plants",round(h("a"),3),"gap",round(h("a")-h("b"),3),flush=True)
