"""Corrected vote on the Voynich: a row without word order for every text, combining chosen on one half only, share of agreed groups that are right."""
from mergevote import *
from scipy.optimize import linear_sum_assignment as LS
def grp(h,GS,AG,p,sd,order):
    if order: return groups_of(h,GS,AG,p,sd)
    T=S(h,130); tot=[collections.Counter() for _ in T.names]
    for g in GL:
        q=LS(-linear(T,GS[g]))[1]
        for a,b in zip(tot,votes(T,GS[g],[(0,q)]*8,AG[g])): a.update(b)
    base=collections.Counter()
    for c in tot: base.update(c)
    return {w:{g:v/(base[g]+1)**.5 for g,v in c.items()} for w,c in zip(T.names,tot)}
top=lambda c:max(c,key=c.get)
def cmp(A,B,GS,AG,p,order,key=None,K=None):
    a,b=grp(A,GS,AG,p,1,order),grp(B,GS,AG,p,2,order); W=[w for w in list(a)[:110] if w in b and a[w] and b[w]]; x=[top(a[w]) for w in W]; y=[top(b[w]) for w in W]; n=len(W); r=np.random.default_rng(0)
    z=[np.mean([x[i]==y[q[i]] for i in range(n)]) for q in (np.concatenate([r.permutation(np.arange(k,min(k+12,n))) for k in range(0,n,12)]) for _ in range(1000))]; v=np.mean([i==j for i,j in zip(x,y)]); t=""
    if key:
        ok=[(i==j,i in key[K[w]]) for w,i,j in zip(W,x,y) if key.get(K[w])]; ag=[o for e,o in ok if e]; t=f" | agreed and has a key {len(ag)}, right {sum(ag)}; all keyed {len(ok)}, right {sum(o for _,o in ok)}"
    return v,np.mean(z),np.quantile(z,.99),n,t
P_=lambda v:f"{100*v[0]:.0f}% (luck {100*v[1]:.0f}, 99th {100*v[2]:.0f}, {v[3]} words){v[4]}"
def crossed(s,GS,AG,p,order):
    H=halves(hide(s),500); out=[]; nj=[]
    for k in(0,1):
        n,g,ME=anygreedy(H[k]); nj.append(len(ME)); out.append(cmp(join(H[0],n,g),join(H[1],n,g),GS,AG,p,order))
    return tuple(np.mean([o[i] for o in out]) for i in range(3))+(round(np.mean([o[3] for o in out])),""),nj
if __name__=="__main__":
    GS={l:S(old(l),220) for l in GL}; AG={l:autogroups(l) for l in GL}; sc=lambda i:made(f"data__controls__selfcitation__selfcite_seed{i}.txt",20000)
    Sp=gospel("Spanish",21700); V=[("Voynich ZL 23",vtext("ZL","23")),("Voynich IT 23",vtext("IT","23"))]; SB=[(f"seam book {i} ({e})",vtext(e,"23",i)) for e in("ZL","IT") for i in range(1,5)]; SC=[(f"self-copying {i}",sc(i)) for i in(1,2)]
    with Pool(int(sys.argv[1])) as p:
        print("== without word order",flush=True)
        for nm,s in [("Spanish gospels",Sp),("Turkish gospels",gospel("Turkish",21700)),("Korean gospels",gospel("Korean",21700)),("Columella",cut(P("columella*.tess"),21700))]+V+SB+SC: A,B=halves(hide(s),500); print(f"{nm:24s} {P_(cmp(A,B,GS,AG,p,0))}",flush=True)
        print("== agreed groups that are right, full vote",flush=True)
        for l in("Spanish","Turkish","Korean"): s,K=disguise(gospel(l,21700),7); A,B=halves(s,500); print(f"{l:24s} {P_(cmp(A,B,GS,AG,p,1,autogroups(l),K))}",flush=True)
        print("== combined by company, chosen on one half",flush=True)
        for nm,s in [("Spanish, misspelled",misspell(Sp)[0])]+V+[SB[0],SB[1],SB[4],SC[0]]:
            a,nj=crossed(s,GS,AG,p,0); b,_=crossed(s,GS,AG,p,1); print(f"{nm:24s} joins {nj} | full {P_(b)} | without word order {P_(a)}",flush=True)
