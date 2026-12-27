from lib import *
F=json.load(open("human/attack_pen_ruler/main.json")); P=[p for p in ALL if F[p].get("text")]; g=np.random.default_rng(9)
# shuffle labels over sheets, plant pages
for nm,A in (("published, clear>=1.25",{p:F[p]["full"][0] for p in ALL if F[p]["full"][1]>=1.25}),("words only",{p:F[p]["text"][0] for p in P}),("words only, no f54r",{p:F[p]["text"][0] for p in P if p!="f54r"})):
    q=[p for p in A if K(p) in (("1","H"),("2","H"))]; u=sorted({(S(p),I[p]["H"]) for p in q}); D=lambda l:cm([A[p] for p in q if l[S(p),I[p]["H"]]=="1"])-cm([A[p] for p in q if l[S(p),I[p]["H"]]=="2"]); o=D({s:s[1] for s in u}); v=[]
    for _ in range(5000): v.append(D(dict(zip(u,g.permutation([s[1] for s in u])))))
    M={s:cm([A[p] for p in q if (S(p),I[p]["H"])==s]) for s in u}; a=[M[s] for s in u if s[1]=="1"]; b=[M[s] for s in u if s[1]=="2"]; print(f"{nm}: {o:+.1f}; shuffled sheets reach it (either sign) {np.mean(np.abs(v)>=abs(o)):.3f}; shuffled 95% range [{np.percentile(v,2.5):+.1f}, {np.percentile(v,97.5):+.1f}]; sheet means label 1 {np.round(sorted(a),0).tolist()} label 2 {np.round(sorted(b),0).tolist()}")
print("\nTop and bottom, cut at the SAME height as published (middle of all marks), tilt as published, clear>=1.25 published")
PP=[p for p in P if F[p]["full"][1]>=1.25 and None not in R0[p]["half"]]; W={}; A={}; X={}
for p in PP:
    q=z(p); t=(q["inb"]>.5)&(q["box"]>=0); m=np.median(q["y"]); r=[]; r2=[]
    for s in (q["y"]<m,q["y"]>=m):
        for u,R in ((t,r),(~t,r2)):
            u=u&s; R.append(fitw(q["th"][u]-q["tilt"],q["ink"][u],np.ones(u.sum()),8) if u.sum()>800 else None)
    A[p]=gap(R0[p]["half"][1],R0[p]["half"][0]); X[p]=(q["inb"][q["y"]>=m]<=.5).mean()-(q["inb"][q["y"]<m]<=.5).mean()
    if None not in r: W[p]=gap(r[1][0],r[0][0])
f=lambda D:(lambda q:cm([D[p] for p in q])); print(f"published, all {len(A)} pages {f(A)(list(A)):+.1f} {ci(boots(list(A),f(A)))}")
q=list(W); print(f"same {len(q)} pages with words enough in both halves: published {f(A)(q):+.1f} {ci(boots(q,f(A)))}; words only {f(W)(q):+.1f} {ci(boots(q,f(W)))}"); print("extra share of non-word marks in the bottom half: %.2f"%np.mean(list(X.values())))
for lo,hi in ((-1,.05),(.05,.25),(.25,1)): v=[p for p in A if lo<=X[p]<hi]; print(f"   bottom has {lo} to {hi} more non-word marks: published step {f(A)(v):+.1f} {ci(boots(v,f(A)))} ({len(v)} pages)")
for n,k in GR.items(): v=[p for p in A if K(p)==k]; print(f"   published step, {n}: {f(A)(v):+.1f} {ci(boots(v,f(A)))} {len(v)} pages")
h=np.array([[gap(a[0],a[1]) for a in F[p]["half"]] for p in P]); off=[gap(h[:,i],cm(h[:,i])) for i in (0,1)]; print("\nwords-only halves: typical gap %.1f, correlation %.2f"%(np.median(abs(gap(h[:,0],h[:,1]))),np.corrcoef(*off)[0,1]))
A={p:F[p]["text"][0] for p in P}; r=[gap(A[a],A[b]) for a in P for b in P if a<b and I[a]["H"]==I[b]["H"] and S(a)!=S(b)]; print("words only: two pages of one label on other sheets differ by %.1f"%np.median(np.abs(r)))
# show-through and paint: words near paint against words away; tilt inside the page left/right
E={};LR={};BL={}
for p in P:
    q=z(p); t=(q["inb"]>.5)&(q["box"]>=0); l=F[p]["lt"]; m=np.median(q["x"][t]); r=[]; r3=[]
    for s in (q["x"]<m,q["x"]>=m):
        s=s&t; r3.append(lt(q["x"][s],q["y"][s])); r.append(fitw(q["th"][s],q["ink"][s],np.ones(s.sum()),8))
    if None not in r: LR[p]=gap(r[1][0],r[0][0]); BL[p]=r3[1]-r3[0]
q=list(LR); q=[p for p in q if abs(LR[p])<40]; print(f"right half minus left half: angle {f(LR)(q):+.1f} {ci(boots(q,f(LR)))}, line tilt {np.mean([BL[p] for p in q]):+.1f} {ci(boots(q,lambda v:np.mean([BL[p] for p in v])))}; page-by-page correlation of the two {np.corrcoef([LR[p] for p in q],[BL[p] for p in q])[0,1]:.2f}")
