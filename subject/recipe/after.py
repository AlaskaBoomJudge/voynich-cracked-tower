"""Looked at AFTER the result: how big a subject could hide, does the result depend on settings, what is the shift"""
from voynich import *
from practice import swap
from show import load
D=[d for d in load("fresh.jsonl") if "o" in d]
print("1. Practice texts with a total gain near the Voynich's: whole-word gain x1000 (10%, middle, 90%) and share at or below the Voynich's")
for g,(lo,hi,v) in {"s1":(.05,.15,-.014),"s2":(.08,.22,.001)}.items():
    for c in "SGBD":
        x=[d["o"][1] for d in D if d["g"]==g and d["c"]==c and lo<=d["o"][0]<=hi and not d["n"].startswith("real sp")]
        if x: print("  ",g,c,len(x),(1000*np.percentile(x,[10,50,90])).round(),"share <= Voynich %.2f"%np.mean(np.array(x)<=v))
print("2. Subject words planted on top of the real Voynich sections (k words up, k down; strength 1 = about 7 times, 1.8 = 37 times commoner in one section)")
for n,a,b,c in T[:2]:
    U=[u for _,u in a+b]; y=[0]*len(a)+[1]*len(b)
    for k,z in((3,1.),(6,1.),(12,1.),(6,1.8),(12,1.8)):
        L=Counter(); W=[]
        for r in range(20):
            rng=np.random.default_rng([r,k,int(10*z)]); o,_,p=run(swap(U,y,rng,k,z),y,c,rng,K=125,draws=2); L[label(o,p)]+=1; W.append(o[1])
        print("  ",n,k,"up",k,"down strength",z,dict(L),"whole-word gain x1000 %.0f"%(1000*np.mean(W)),flush=True)
print("3. Other settings"); 
for n,a,b,c in T[:2]:
    U=[u for _,u in a+b]; y=[0]*len(a)+[1]*len(b)
    for su,sf in((1,.3),(.6,.15),(2,.15),(1,.08)):
        o,z,p=run(U,y,c,np.random.default_rng(3),K=200,draws=5,su=su,sf=sf); print("  ",n,su,sf,(1000*o).round(),p.round(3),label(o,p))
    for i in range(len(U)):
        V=[u for j,u in enumerate(U) if j!=i]; q=[v for j,v in enumerate(y) if j!=i]; o,z,p=run(V,q,c,np.random.default_rng(3),K=100,draws=3); print("   without",(a+b)[i][0],(1000*o).round(),p.round(3),label(o,p))
print("4. Traits that differ most (per 1000 words, section 0 then 1) and common words")
for n,a,b,c in T[:2]:
    X=[Counter(w for _,u in s for w in u) for s in(a,b)]; N=[sum(x.values()) for x in X]; Tq=[Counter(),Counter()]
    for i in(0,1):
        for w,k in X[i].items():
            for t in traits(w): Tq[i][t]+=1000*k/N[i]
    K=sorted((t for t in set(Tq[0])|set(Tq[1]) if Tq[0][t]+Tq[1][t]>40),key=lambda t:-abs(np.log((Tq[0][t]+3)/(Tq[1][t]+3))))[:16]; print("  ",n,"; ".join(f"{t} {Tq[0][t]:.0f} v {Tq[1][t]:.0f}" for t in K))
    print("   words:","; ".join(f"{w} {1000*X[0][w]/N[0]:.0f} v {1000*X[1][w]/N[1]:.0f}" for w,_ in (X[0]+X[1]).most_common(18)))
