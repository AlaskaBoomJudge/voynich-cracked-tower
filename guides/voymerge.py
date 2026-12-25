from own import *
from merge import ctx,fitconc,evidence,apply
def pairs1(names,cnt,mn=12):
    P_=[]
    for i,a in enumerate(names):
        for j in range(i+1,len(names)):
            if ed1(a,names[j]): P_.append((i,j))
    return P_
def change(a,b):
    if len(a)==len(b): x=[(p,q) for p,q in zip(a,b) if p!=q][0]; return "/".join(sorted(x))
    if len(a)>len(b): a,b=b,a
    i=next((i for i in range(len(a)) if a[i]!=b[i]),len(a)); return "+"+b[i]
def look(s,mn=12):
    c=collections.Counter(w for _,x in s for w in x); names=[w for w,v in c.most_common() if v>=mn]; M=ctx(s,names); bg,cc=fitconc(M); P_=pairs1(names,c); r=random.Random(0); D=[]
    for a,b in P_*2:
        q=min(max(b+r.randint(-6,6),0),len(names)-1)
        if q!=a and not ed1(names[a],names[q]): D.append((a,q))
    return names,c,P_,evidence(M,*zip(*P_),bg,cc),evidence(M,*zip(*D),bg,cc),cc
def randmerge(names,pick,r):
    out=[]
    for a,b in pick:
        q=b
        while q==b or q==a: q=min(max(b+r.randint(-8,8),0),len(names)-1)
        out.append((names[min(a,q)],names[max(a,q)]))
    return out
if __name__=="__main__":
    L=[("Voynich ZL 23",vtext("ZL","23")),("Voynich IT 23",vtext("IT","23"))]+[(f"seam book {i}",vtext("ZL","23",i)) for i in(1,2,3)]+[(f"self-copying {i}",made(f"data__controls__selfcitation__selfcite_seed{i}.txt",20000)) for i in(1,2)]+[("Columella",cut(P("columella*.tess"),21700)),("German gospels",gospel("German",21700))]
    for nm,s in L:
        names,c,P_,E,D,cc=look(s); pk=[(a,b) for (a,b),e in sorted(zip(P_,E),key=lambda z:-z[1]) if e>0]; pw=[(names[a],names[b]) for a,b in pk]; b0=decomp(s)[0]; b1=decomp(apply(s,pw))[0]; r=random.Random(1); z=[decomp(apply(s,randmerge(names,pk,r)))[0] for _ in range(10)]
        print(f"\n{nm}: words {len(names)}, pairs one sign apart {len(P_)}: same-company evidence > 0 bits {100*np.mean(E>0):.0f}% (other pairs {100*np.mean(D>0):.0f}%), > 5 bits {100*np.mean(E>5):.0f}% ({100*np.mean(D>5):.0f}%), median {np.median(E):+.1f} ({np.median(D):+.1f}) | own-half score {b0} -> merged {b1}; random merges {np.mean(z):.0f} (from {min(z)} to {max(z)})")
        g=collections.defaultdict(list)
        for (a,b),e in zip(P_,E): g[change(names[a],names[b])].append(e)
        print("    by change:"," ".join(f"{k}:{sum(x>0 for x in v)}/{len(v)}" for k,v in sorted(g.items(),key=lambda t:-len(t[1]))[:16])); print("    best:"," ".join(f"{a}={b}" for a,b in pw[:14]),flush=True)
