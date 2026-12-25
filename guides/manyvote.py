from fuzzy2 import *
def autogroups(l):
    """meaning groups of the 220 commonest words of a guide language, through Latin"""
    if l=="Latin": return {w:{g:1/len(v) for g in v} for w,v in GR.LA.items()}
    A,B=gbible(l),bible("Latin"); V=[k for k in A if k in B]; N=len(V); ga=set(S(old(l),220).names); ca=collections.Counter(); cb=collections.Counter(); j=collections.Counter(); lab=set(GR.LA)
    for k in V: x,y=set(A[k])&ga,set(B[k])&lab; ca.update(x); cb.update(y); j.update((p,q) for p in x for q in y)
    o=collections.defaultdict(list)
    for (x,y),n in j.items():
        if n*N>1.3*ca[x]*cb[y]: o[x].append((2*n/(ca[x]+cb[y]),y))
    out={}
    for x,l_ in o.items():
        c=collections.Counter()
        for v,y in sorted(l_,reverse=True)[:3]:
            for g in GR.LA[y]: c[g]+=v
        t=sum(c.values()); out[x]={g:v/t for g,v in c.items()}
    return out
def votes(T,G,R,gr):
    o=[]
    for i in range(len(T.names)):
        c=collections.Counter()
        for _,q in R[:8]:
            for g,v in gr.get(G.names[q[i]],{}).items(): c[g]+=v/8
        o.append(c)
    return o
def score(names,V,L):
    # correct for groups that are common among all votes
    base=collections.Counter()
    for c in V: base.update(c)
    pick=[max(c,key=lambda g:(c[g],g)) if c else None for c in V]; pick2=[max(c,key=lambda g:c[g]/(base[g]+1)**.5) if c else None for c in V]; ix=[i for i,w in enumerate(names) if w in L]; r=np.random.default_rng(0); out=[]
    for p in(pick,pick2):
        v=np.mean([p[i] in L[names[i]] for i in ix]); z=[]
        for _ in range(1000): q=np.concatenate([r.permutation(np.arange(k,min(k+15,len(names)))) for k in range(0,len(names),15)]); z.append(np.mean([p[q[i]] in L[names[i]] for i in ix]))
        out.append(f"{100*v:.0f}% (luck {100*np.mean(z):.0f}, 99th {100*np.quantile(z,.99):.0f})")
    lead=np.mean([max(c.values())/sum(c.values()) if c else 0 for c in V[:100]]); return f"right group {out[0]} | evened {out[1]} | lead {lead:.2f}"
ALL=["Latin","Italian","German","Spanish","English","Hungarian","Finnish","Turkish","Hebrew","Korean"]
if __name__=="__main__":
    GS={l:S(old(l),220) for l in ALL}; AG={l:autogroups(l) for l in ALL}
    print("words with a group:",{l:len(AG[l]) for l in ALL}); print({w:max(v,key=v.get) for w,v in list(AG["English"].items())[:25]},flush=True)
    with Pool(int(sys.argv[1])) as p:
        for l in("German","Italian"):
            for sh in(0,1):
                s=cut(books(bible(l),lambda b:b in NT),38000); s=shuf(s) if sh else s; s,k=disguise(s,7); T=S(s,130); names=[k[x] for x in T.names]; tot=[collections.Counter() for _ in names]
                print(f"\nhidden {l}{', words shuffled' if sh else ''}",flush=True)
                for g in ALL:
                    if g==l: continue
                    R=full(T,GS[g],p,islands=8,n0=40); V=votes(T,GS[g],R,AG[g]); print(f"  {g:10s} {score(names,V,LAB[l])}",flush=True)
                    for a,b in zip(tot,V): a.update(b)
                print(f"  ALL VOTING {score(names,tot,LAB[l])}"); print("    "," ".join(f"{w}:{max(c,key=c.get)}" for w,c in list(zip(names,tot))[:45] if c and w in LAB[l]),flush=True)
