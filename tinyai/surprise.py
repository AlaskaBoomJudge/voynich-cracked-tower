"""Surprise of every word, from the copy that never saw its sheet. Writes tinyai/surprise.json; then the planted-word check."""
import os; os.environ.update(D="80",LAY="3",HEADS="4",CTX="384",DROP="0.1")
import sys;sys.path.insert(0,'tinyai')
import gpt2 as G, torch, json, numpy as np
from gpt2 import *
SEEDS=[int(x) for x in sys.argv[1].split(",")]; f=folds(); END=[ix[c] for c in " \n="]
M={}
for k in range(8):
    for s in SEEDS:
        m=GPT(0).to(DEV); m.load_state_dict(torch.load(f"tinyai/gpu/f{k}_s{s}.pt",map_location=DEV)); m.eval(); M[k,s]=m
@torch.no_grad()
def logp(m,x):
    """log2 odds table row before each sign, up to CTX signs of page context"""
    n=len(x)-1; out=np.zeros((n,len(V)),np.float32); a=0
    while a<n:
        b=min(n,a+(CTX if a==0 else 64)); st=max(0,b-CTX); out[a:b]=m(torch.tensor(x[st:b],device=DEV)[None])[0].float().cpu().numpy()[a-st:]; a=b
    return out
def soft(L,T=1.):
    z=L/T; z=z-z.max(1,keepdims=True); p=np.exp(z); return p/p.sum(1,keepdims=True)
def table(n,x,T=1.,ks=None): return np.mean([soft(logp(M[(f[n] if ks is None else ks),s],x),T) for s in SEEDS],0)
def bits(p,x):
    t=x[1:]; q=p[np.arange(len(t)),t].copy(); e=np.isin(t,END); q[e]=p[e][:,END].sum(1); return -np.log2(np.maximum(q,1e-12))[1:]   # word end counts once, whatever kind
if __name__=="__main__":
    # honest confidence: best temperature on validation pages, gain on test pages
    for T in(.8,.9,1.,1.1,1.2):
        va=[];te=[]
        for n,s,W in P[::2]:
            x=seq(n,s,False); i=np.arange(1,len(x)-1)
            for ks,o in(((f[n]-1)%8,va),(f[n],te)):
                p=table(n,x,T,ks); o+=list(-np.log2(p[i,x[i+1]]))
        print("T",T,"val",round(np.mean(va),4),"test",round(np.mean(te),4),flush=True)
    R={}
    for n,s,W in P:
        x=seq(n,s,False); b=bits(table(n,x),x); R[n]=[[i,j,w if isinstance(w,str) else "".join(w),[round(float(v),2) for v in b[a:e]]] for i,j,w,a,e in W]
    json.dump(R,open("tinyai/surprise.json","w"))
    # planted words: swap 1 word in 25 on every page
    rng=np.random.default_rng(3); allw=[(n,s[a:e-1]) for n,s,W in P for _,_,_,a,e in W]; cnt={}
    for _,w in allw: cnt[tuple(w)]=cnt.get(tuple(w),0)+1
    sg=[c for _,w in allw for c in w]; by={}
    for _,w in allw: by.setdefault(len(w),[]).append(w)
    def plant(kind,w,n):
        w=list(w)
        if kind=="random letters": return [sg[rng.integers(len(sg))] for _ in w]
        if kind=="letters scrambled": return [w[i] for i in rng.permutation(len(w))]
        if kind=="one letter changed": i=rng.integers(len(w)); w[i]=sg[rng.integers(len(sg))]; return w
        L=meta[n].get("L"); 
        for _ in range(200):
            m,z=allw[rng.integers(len(allw))]
            if len(z)==len(w) and (meta[m].get("L")!=L if kind=="real word, other style" else (m!=n and meta[m].get("L")==L)): return list(z)
        return w
    for kind in("random letters","letters scrambled","one letter changed","real word, other style","real word, same style"):
        y=[];per=[];tot=[]
        for n,s,W in P:
            if len(W)<25: continue
            pick=set(rng.choice(len(W),len(W)//25,replace=False)); t=[];S2=[]
            for q,(i,j,w,a,e) in enumerate(W):
                o=list(s[a:e-1]); z=plant(kind,o,n) if q in pick and len(o)>2 else o; S2.append((len(t),z!=o,q in pick,tuple(o))); t+=z+[s[e-1]]
            x=seq(n,t,False); b=bits(table(n,x),x)
            for (a,ch,pk,o),nx in zip(S2,[u[0] for u in S2[1:]]+[len(t)]):
                if pk and not ch: continue
                if nx-a-1<3: continue
                y.append(ch); per.append(b[a:nx].mean()); tot.append(b[a:nx].sum())
        y=np.array(y); from_=lambda v:(np.argsort(np.argsort(v))+1)
        auc=lambda v:(from_(np.array(v))[y].sum()-y.sum()*(y.sum()+1)/2)/(y.sum()*(~y).sum())
        th=np.quantile(np.array(per)[~y],.95); print(f"{kind:26s} planted {y.sum():5d}  picks planted over real: {100*auc(per):.0f}%   caught in the top 5%: {100*(np.array(per)[y]>th).mean():.0f}%",flush=True)
