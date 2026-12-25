"""Step 5: does the same sign habit show inside lines, after drawings, in labels, in rings?"""
from base import *
rng=np.random.default_rng(2)
for src in ("ZL","IT"):
    D={k:[] for k in ("line start (ordinary)","paragraph start","second word","inside, 3rd word on","after a drawing gap","before a drawing gap","last word","labels","rings and rays")}
    for n,L in load(src):
        for l in L:
            N=len(l["w"])
            for j,w in enumerate(l["w"]):
                k="paragraph start" if l["top"] and j==0 else "line start (ordinary)" if j==0 else "after a drawing gap" if j in l["gap"] else "before a drawing gap" if j+1 in l["gap"] else "last word" if j==N-1 else "second word" if j==1 else "inside, 3rd word on"
                if not(l["top"] and j): D[k].append((n,w))
    for loc,k in (("L","labels"),("[CR]","rings and rays")):
        for n,L in load(src,loc):
            for l in L: D[k]+=[(n,w) for w in (l["w"] if loc!="L" else l["w"][:1])]
    print(f"\n{src}. Among words made of [one sign +] ch/sh...: share with y d s t o p in front; which one (percent); 95% range over pages")
    T={}
    def core(w):
        if "?" in w[:3] or len(w)<2: return None
        if w[0] in "CS": return "-",w[0]
        if len(w)>2 and w[0] in A and w[1] in "CS": return w[0],w[1]
    for k,v in D.items():
        c=[(n,)+core(w) for n,w in v if core(w)]; pg=sorted({x[0] for x in c}); a=Counter(x[0] for x in c if x[1]!="-"); b=Counter(x[0] for x in c); a=np.array([a[p] for p in pg]); b=np.array([b[p] for p in pg]); i=rng.integers(len(pg),size=(2000,len(pg))); r=a[i].sum(1)/b[i].sum(1)
        t=Counter(x[1:] for x in c if x[1]!="-"); T[k]=t; m=sum(t.values()); s=Counter(); [s.update({x:n}) for (x,_),n in t.items()]
        byH=" ".join(f"{h}:{100*np.mean([x[1]!='-' for x in c if META[x[0]]['H']==h] or [np.nan]):.0f}" for h in "123")
        print(f"  {k:24s} n {len(c):5d}  {100*a.sum()/b.sum():5.1f}% [{100*np.percentile(r,2.5):.0f}, {100*np.percentile(r,97.5):.0f}] scribes {byH:16s}| of {m}: "+" ".join(f"{x} {100*s[x]/max(m,1):.0f}" for x in A)+" | before ch / sh: "+" ".join(f"{x} {t[x,'C']}/{t[x,'S']}" for x in A))
    print("  Is the mix of signs elsewhere foretold by the line-start mix? bits per sign: own shares / line-start table(sign given ch or sh) / inside table / even odds")
    def tab(t): return {(x,y):(t[x,y]+.5)/(sum(t[z,y] for z in A)+3) for x in A for y in "CS"}
    for k in ("second word","after a drawing gap","labels","rings and rays","last word","paragraph start","line start (ordinary)"):
        t=T[k]; m=sum(t.values())
        if m<8: print("   ",k,"too few",m); continue
        e=lambda q:-sum(n*np.log2(q[x]) for x,n in t.items())/m; own={(x,y):(sum(t[x,z] for z in "CS")+.5)/(m+3) for x in A for y in "CS"}
        print(f"    {k:24s} {m:4d} signs: own {e(own):.2f} line-start {e(tab(T['line start (ordinary)'])):.2f} inside {e(tab(T['inside, 3rd word on'])):.2f} even {np.log2(6):.2f}")
