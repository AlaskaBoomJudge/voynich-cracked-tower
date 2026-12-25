"""Is the closeness only due to shared word ends? (a) made-up books with only the end-to-start tie; (b) other pairs with the same first and last sign."""
from embed import *
def pairs_same_ends(words,line,page,parse,seed=2,reps=4):
    rng=np.random.default_rng(seed); G=collections.defaultdict(list)
    for _ in range(reps):
        ty,c,E=halves_map(words,line,page,rng); S=E[::2]@E[1::2].T; S=(S+S.T)/2; lc=np.log2(c); so=np.diag(S); K=len(ty); iu=np.triu_indices(K,1); mean=(lc[iu[0]]+lc[iu[1]])/2; co=np.polyfit(mean,S[iu],1); cs=np.polyfit(lc,so,1); u=[parse(t) for t in ty]
        for a in range(K):
            for b in range(a+1,K):
                x,y=u[a],u[b]; m=(lc[a]+lc[b])/2; v=(S[a,b]-np.polyval(co,m),np.polyval(cs,m)-np.polyval(co,m)); one=len(x)==len(y) and sum(p!=q for p,q in zip(x,y))==1
                e=x[0]==y[0] and x[-1]==y[-1]
                if one:
                    i=next(i for i in range(len(x)) if x[i]!=y[i]); k="/".join(sorted((x[i],y[i]))); G["inner "+k if 0<i<len(x)-1 else "edge "+k].append(v); G["one sign, inner" if 0<i<len(x)-1 else "one sign, at an end"].append(v)
                elif e: G["same ends, differ by more"].append(v)
                elif x[-1]==y[-1] or x[0]==y[0]: G["one end the same"].append(v)
                else: G["no end the same"].append(v)
    return {k:(score_(v),len(v)//reps) for k,v in G.items()},float(np.mean(so)-np.mean(S[iu]))
def jobE(a):
    e,h,b=a; f={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}[e]; W=[];L=[];P=[];o=0
    for q in h:
        t=voy(f,q)
        if b: t=seambook(t,np.random.default_rng(b*10+int(q)))
        W+=[str(t.types[i]) for i in t.w]; L+=[int(x)+o for x in t.piece]; P+=[q+str(x) for x in t.page]; o=max(L)+10
    _,p=np.unique(P,return_inverse=True); par=lambda w:tuple(u if u!="p" else s for u,s in core(w)); r=analyse(W,np.array(L),p,par,reps=3); G,gap=pairs_same_ends(W,np.array(L),p,par); return a,r["top"],r["self"]-r["other"],G
if __name__=="__main__":
    J=[(e,"23",b) for e in("ZL","IT") for b in range(0,6)]
    with Pool(4) as p: R=p.map(jobE,J,chunksize=1)
    for e in("ZL","IT"):
        A=[r for r in R if r[0][0]==e]; real=A[0]; print(f"\n{e} scribes 2+3: own half found {100*real[1]:.0f}% (seam books {[round(100*r[1]) for r in A[1:]]}); self minus other {real[2]:.2f} (seam {[round(r[2],2) for r in A[1:]]})")
        for k,(s,n) in sorted(real[3].items(),key=lambda t:-t[1][1]):
            if n>=6: print(f"  {k:28s} n {n:5d} score {s:+.2f} | seam books {[round(r[3].get(k,(float('nan'),0))[0],2) for r in A[1:]]}")
