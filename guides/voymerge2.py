from voymerge import *
def misspell(s,top=300,seed=5):
    r=random.Random(seed); c=collections.Counter(w for _,x in s for w in x); al="abcdefghilmnopqrstu"; v={}; have=set(c)
    for w,_ in c.most_common(top):
        while True:
            i=r.randrange(len(w)+1); k=r.random(); q=w[:i]+r.choice(al)+w[i+(k<.5):]
            if q not in have and q!=w and ed1(w,q): break
        have.add(q); v[w]=q
    return [(i,[v[w] if w in v and r.random()<.5 else w for w in x]) for i,x in s],v
def greedy(s,mn=12,stop=3.):
    c=collections.Counter(w for _,x in s for w in x); names=[w for w,v in c.most_common() if v>=mn]; M=ctx(s,names); bg,cc=fitconc(M); P_=pairs1(names,c); adj=collections.defaultdict(set)
    for a,b in P_: adj[a].add(b); adj[b].add(a)
    M=M.copy(); g={i:[i] for i in range(len(names))}; E={}
    ev=lambda a,b:float(evidence(M,[a],[b],bg,cc)[0])
    for a,b in P_: E[a,b]=ev(a,b)
    ME=[]
    while E:
        (a,b),e=max(E.items(),key=lambda t:t[1])
        if e<stop: break
        ME.append((names[a],names[b],round(e,1))); M[a]+=M[b]; g[a]+=g.pop(b); nb=(adj[a]|adj[b])-{a,b}
        for k in [k for k in E if a in k or b in k]: del E[k]
        for x in adj[b]: adj[x].discard(b)
        adj[a]=nb
        for x in nb: adj[x].add(a); E[min(a,x),max(a,x)]=ev(min(a,x),max(a,x))
        adj.pop(b,None)
    return names,[v for v in g.values() if len(v)>1],ME,len(P_)
def join(s,names,gr): return apply(s,[(names[v[0]],names[x]) for v in gr for x in v[1:]])
def like_(names,gr,r):
    used=set(); out=[]
    for v in gr:
        w=[]
        for x in v:
            for _ in range(200):
                q=min(max(x+r.randint(-8,8),0),len(names)-1)
                if q not in used and all(not ed1(names[q],names[y]) for y in w): used.add(q); w.append(q); break
        if len(w)>1: out.append(w)
    return out
if __name__=="__main__":
    C=cut(P("columella*.tess"),21700); D=gospel("German",21700); C2,vc=misspell(C); D2,vd=misspell(D)
    L=[("Columella, half misspelled",C2,vc),("German, half misspelled",D2,vd),("Columella",C,0),("German",D,0),("Voynich ZL 23",vtext("ZL","23"),0),("Voynich IT 23",vtext("IT","23"),0),("Voynich ZL 1",vtext("ZL","1"),0)]+[(f"seam book {i}",vtext("ZL","23",i),0) for i in(1,2,3)]+[(f"self-copying {i}",made(f"data__controls__selfcitation__selfcite_seed{i}.txt",20000),0) for i in(1,2)]
    for nm,s,v in L:
        names,gr,ME,n=greedy(s); b0=decomp(s)[0]; b1=decomp(join(s,names,gr))[0]; r=random.Random(2); z=[decomp(join(s,names,like_(names,gr,r)))[0] for _ in range(10)]; t=""
        if v: pr={(a,b) for a,b in v.items()}; in_=[(a,b) for a,b in pr if a in names and b in names]; hit=sum(((a,b) in pr) or ((b,a) in pr) for a,b,_ in ME); t=f" | true pairs joined {hit} of {len(in_)} possible, {len(ME)-hit} false"
        print(f"\n{nm}: {len(ME)} merges from {n} candidate pairs{t} | own-half score {b0} -> {b1}; same-size random groups {np.mean(z):.0f} ({min(z)} to {max(z)})\n    groups: "+"; ".join(" ".join(names[x] for x in sorted(q)) for q in sorted(gr,key=lambda q:min(q))[:18]),flush=True)
