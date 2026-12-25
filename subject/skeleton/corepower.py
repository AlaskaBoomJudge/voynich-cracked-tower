"""added after the Voynich core result: how often do four Latin books on four subjects reach the preset 6 of 12, clean and messy? And how steady are core words' rates?"""
import sys;sys.path.insert(0,"subject/skeleton")
from core import *
r=np.random.default_rng(11);D={k:(tok(v[0]),v[2]) for k,v in T12.items() if v[1]=="LA"};SS=("1A plants","2B plants","2B baths","3B stars")
# one spelling scheme per book set: messy text is made from the four stretches joined, so spellings are shared
for h,b,s,m in (("egerton","viterbo","scot","trotula"),("macerLA","viterbo","torrella","platearius"),("egerton","viterbo","torrella","platearius"),("macerLA","viterbo","scot","trotula")):
    V={c:cut(D[k][0],SH[c],r) for k,c in zip((h,m,b,s),SS)}
    M,_=messy([p for P in V.values() for p in P],r); # shapes keep page counts only roughly after joins
    W=flat(M);i=0;V2={}
    for c in SS: n=nw(V[c]);q=int(n*len(W)/sum(nw(x) for x in V.values()));V2[c]=pour(shape_of(V[c]),W[i:i+q]);i+=q
    for tag,U in(("clean",V),("messy",V2)):
        FA={c:(behave(P,50,r,perm=False),[(g,behave(g,50,r,perm=False)) for g in (seam(P,r,.4) for _ in range(40))]) for c,P in U.items()};hit=0
        for x,z in [(a,b_) for p in PAIRS for a,b_ in(p,p[::-1])]:
            d,G=FA[x];hit+=pair(U[x],U[z],r,d)["aucf"]>np.nanpercentile([pair(g,U[z],r,dg)["aucf"] for g,dg in G],95)
        C={c:Counter(flat(P)) for c,P in U.items()};T=[{w for w,_ in C[c].most_common(50)} for c in SS];al=set.intersection(*T);f=[max(q)/min(q) for q in([C[c][w]/sum(C[c].values()) for c in SS] for w in al)]
        print(h,b,s,m,tag,"pairs above the 95th",hit,"of 12; words in all four top 50s",len(al),"median highest/lowest rate",round(np.median(f),1) if f else None,flush=True)
