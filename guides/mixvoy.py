"""The Voynich against a big mixed Latin guide. Rule: FUZZY_PROTOCOL.md"""
from votecheck import *
def row(nm,s,G,p,key=False):
    h,K=disguise(s,7); o=[]
    for k,H in enumerate(halves(h,500)): T=S(H,130); R=full(T,G,p,seed=k+1,islands=8,n0=40); o.append({w:G.names[j] for w,j in zip(T.names,R[0][1])})
    a,b=o; W=[w for w in list(a)[:110] if w in b]; n=len(W); r=np.random.default_rng(0); f=lambda q:np.mean([a[W[x]]==b[W[q[x]]] for x in range(n)]); z=[f(np.concatenate([r.permutation(np.arange(k,min(k+12,n))) for k in range(0,n,12)])) for _ in range(1000)]; ag=[w for w in W if a[w]==b[w]]
    print(f"{nm:28s} {n} words | same word in both halves {100*f(range(n)):.0f}% (luck {100*np.mean(z):.0f}, 99th {100*np.quantile(z,.99):.0f})"+(f" | of {len(ag)} agreed, {sum(K[w]==a[w] for w in ag)} right" if key else ""),flush=True)
if __name__=="__main__":
    A={"Pliny":pl(),"Celsus":P("celsus*.tess")+ISI(),"Columella":P("columella*.tess"),"Livy":P("exam/livy*.tess"),"Jerome":P("exam/jerome*.tess")}; mk=lambda h:S([x for a,v in A.items() if a!=h for x in v],220); G=mk("")
    with Pool(int(sys.argv[1])) as p:
        for h in("Columella","Livy","Jerome"): row("hidden "+h,cut(A[h],21700),mk(h),p,True)
        for nm,s in [(l+" gospels",gospel(l,21700)) for l in("Spanish","German")]+[("Voynich ZL 23",vtext("ZL","23")),("Voynich IT 23",vtext("IT","23")),("Voynich ZL scribe 1",vtext("ZL","1")),("Voynich IT scribe 1",vtext("IT","1"))]+[(f"seam book {i} ({e})",vtext(e,"23",i)) for e,i in(("ZL",1),("ZL",2),("IT",1))]+[(f"self-copying {i}",made(f"data__controls__selfcitation__selfcite_seed{i}.txt",20000)) for i in(1,2)]: row(nm,s,G,p)
