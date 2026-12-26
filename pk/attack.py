"""After the main run (exploratory): try to break it."""
from pk import *
import pk
f=lambda x:round(100*float(x))
def ci(S,fn,B=2000):
    rg=np.random.default_rng(1); n=len(S.sh); X=[fn(np.bincount(rg.integers(0,n,n),minlength=n)[S.six].astype(float)) for _ in range(B)]; X=np.array(X)
    a=np.atleast_1d(fn(np.ones(len(S.G)))); X=X.reshape(B,-1); return "  ".join(f"{v:.2f}[{np.percentile(X[:,i],2.5):.2f},{np.percentile(X[:,i],97.5):.2f}]" for i,v in enumerate(a))
def low(S,c): return np.array([vec(l,c) for l in S.L])
def ch_ratio(S):
    def g(w):
        k=w@S.O["k"]; p=w@S.p; t=w@S.O["t"]; ek=w@S.E["k"]; et=w@S.E["t"]
        top=(k+p)[CS].sum()/ek[CS].sum(); tt=t[CS].sum()/et[CS].sum(); nk=(k+p)[~CS].sum()/ek[~CS].sum(); nt=t[~CS].sum()/et[~CS].sum()
        spare=((p+k)[CS].sum()-ek[CS].sum()*max(tt,1))/p[CS].sum()
        return np.array([top,tt,top/tt,nk,nt,nk/nt,spare,(k+p)[CS].sum()/(k+p).sum(),ek[CS].sum()/ek.sum(),t[CS].sum()/t.sum(),et[CS].sum()/et.sum()])
    return g
for src in("ZL","IT"):
    G=load(src,"1"); S=Set(G); o=S.sh
    print(src,"scribe 1. before ch/sh: (k+p)/expected k, t/expected t, ratio | not before ch/sh: same three | p+ch left over even with t's own taste | share before ch/sh: k+p top, k low, t top, t low")
    for nm,Q in(("all",S),("even",Set([g for g in G if o.index(g["s"])%2] if set(g["s"] for g in G)<=set(o) else G)),("herbal",Set([g for g in G if META[g["n"]]["I"]=="H"]))): print("  ",nm,ci(Q,ch_ratio(Q)))
    # plants, same ratios
    for kd in("K","Ks","Ms","N"):
        X=[]
        for q in range(40): g,_=plant(G,kd,q,S); s=Set(g); X.append(ch_ratio(s)(np.ones(len(s.G))))
        X=np.array(X); print("   planted",kd,"  ".join(f"{np.median(X[:,i]):.2f}[{np.percentile(X[:,i],2.5):.2f},{np.percentile(X[:,i],97.5):.2f}]" for i in(2,5,6)))
    # words with no tall sign: how much room comes from each kind
    NT=lambda l:sum(not set(w)&set("ktpfTKPF") for w in l)
    en=np.array([len(t)*NT(l)/len(l) for t,l in zip(S.T,S.L)]); sn=np.array([NT(t) for t in S.T]); print("   words with no tall sign expected",round(en.sum()),"seen",sn.sum(),"| p words",len(S.pw),"| cph,cfh top",sum(c in "PF" for t in S.T for w in t for c in w),"cth,ckh expected/seen",[(round(sum(len(t)*sum(z in w for w in l)/len(l) for t,l in zip(S.T,S.L))),sum(z in w for t in S.T for w in t)) for z in "TK"])
    # rewrite p+ch -> z+x known on other sheets, scribe 1
    X=[(i,w,j) for i,w,j in S.pw if w[j+1:j+2] in("C","S")]; Y=[(i,w,j) for i,w,j in S.pw if w[j+1:j+2] not in("C","S")]
    print("   p+ch words",len(X),{r:f(np.mean([S.known(w[:j]+r+(w[j+1:] if r in("k","t","") else w[j+2:]),S.six[i]) for i,w,j in X])) for r in("k","t","","ke","te","kee","ko","to","Ce")},"front dropped",f(np.mean([S.known(w[j+1:],S.six[i]) for i,w,j in X])))
    print("   other p words",len(Y),{r or "-":f(np.mean([S.known(w[:j]+r+w[j+1:],S.six[i]) for i,w,j in Y])) for r in("k","t","","d","l","r","s","C")})
    for nm,fl in(("p+ch",True),("other",False)):
        def g(w,W=[(i,S.known(w[:j]+"k"+w[j+1:],S.six[i]),S.known(w[:j]+"t"+w[j+1:],S.six[i])) for i,w,j in (X if fl else Y)]): return np.array([sum(w[i]*a for i,a,b in W),sum(w[i]*b for i,a,b in W)])/max(sum(w[i] for i,_,_ in W),1)
        print("   ",nm,"k, t:",ci(S,g))
    # top line's own page part: first top line on page against later ones
    for nm,sel in(("first top line of page",lambda i:i==0),("later top lines",lambda i:i>0)):
        q=Set([{**g,"top":[l for i,l in enumerate(g["top"]) if sel(i)]} for g in G]); r=q.m(); print("   ",nm,"p",int(r["P"]),{k:f(r[k]) for k in("room_k","as_k","hid_k","as_t","miss_k","miss_t","missC_k","missX_k")})
    # chance: which lines are called top, reshuffled by page: random low lines called top (p kept as is)
    rg=np.random.default_rng(3); Z=[]
    for _ in range(200):
        H=[]
        for g in G:
            L=g["low"]; n=min(len(g["top"]),len(L)//2); ix=set(rg.choice(len(L),n,replace=False)) if n else set(); H.append({**g,"top":[L[i] for i in ix],"low":[L[i] for i in range(len(L)) if i not in ix]})
        q=Set(H); Z.append([(q.E[c]-q.O[c]).sum()/q.E[c].sum() for c in "kt"])
    print("   shortage as share of expected, k and t: real",[f((S.E[c]-S.O[c]).sum()/S.E[c].sum()) for c in "kt"],"random low lines 2.5/97.5",np.round(100*np.percentile(Z,[2.5,97.5],0).T).tolist())
