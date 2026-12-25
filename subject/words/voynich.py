from words import *; from score import report
from itertools import combinations; from math import comb
def shuf(A,B,K=1000):
    ob=feats(A,B); al=A+B; n=len(A); m=min(n,len(B)); rng=np.random.default_rng(3)
    S=list(combinations(range(len(al)),m)) if comb(len(al),m)<=3000 else [rng.permutation(len(al))[:m] for _ in range(K)]; exact=comb(len(al),m)<=3000
    if len(S)>K: S=[S[i] for i in rng.permutation(len(S))[:K]]; exact=False
    R=[]
    for s in S: s=set(s); u=[al[i] for i in s]; v=[al[i] for i in range(len(al)) if i not in s]; R.append(feats(v,u) if n>len(B) else feats(u,v))
    R=np.array(R); return ob,((R>=ob-1e-12).sum(0)+(0 if exact else 1))/(len(R)+(0 if exact else 1)),np.median(R,0),len(R)
D={t:voy(t) for t in("ZL","IT")}
def get(t,g): return {k:x for k,x in D[t][g].items() if len(x)>=20}
for row,(a,b) in ROWS.items():
    F,y,bk=loadp(row); C=Clf(F,y); Z=tr(F); vb=np.array([x.startswith(FAKE) for x in bk]); m,ic=Z.mean(0),np.linalg.inv(np.cov(Z.T)); d2=((Z-m)@ic*(Z-m)).sum(1)
    for t in("ZL","IT"):
        A,B=get(t,a),get(t,b); print(f"\n######## {row} [{t}] sheets {len(A)} v {len(B)}, words {sum(map(len,A.values()))} v {sum(map(len,B.values()))}, sheets holding both kinds: {sorted(set(A)&set(B))}")
        A,B=list(A.values()),list(B.values()); ob,p,md,n=shuf(A,B)
        for i,f in enumerate(FN): print(f"  {f:16s} {ob[i]:7.3f}   shuffled sheets: middle {md[i]:7.3f}, share as high {p[i]:.3f}   practice pct "+" ".join(f"{c}:{100*np.mean(F[y==j][:,i]<ob[i]):.0f}" for j,c in enumerate(CL)))
        q=C.p(ob[None])[0]; z=tr(ob[None])[0]-m; print("  classifier:",dict(zip(CL,q.round(2).tolist())),f"subject present {q[1]+q[3]:.2f}, shift present {q[2]+q[3]:.2f}; cloud: farther out than {100*np.mean(d2<z@ic@z):.0f}% of practice")
        F0,y0,b0,P,k=report(row,ob[8]/2,ob[8]*2,quiet=True); S=P[:,1]+P[:,3]; H_=P[:,2]+P[:,3]; h=P.argmax(1)
        for nm,mm in(("all",k),("Voynich-like",k&vb)):
            print(f"  similar size, {nm} (n {mm.sum()}): right {np.mean(h[mm]==y0[mm]):.2f};",end=" ")
            for lab,s,tt in(("subject",S,(y0==1)|(y0==3)),("shift",H_,(y0==2)|(y0==3))):
                u=mm&(s>=.8); v=mm&(s<=.2); print(f"{lab}: yes>=.8 right {np.mean(tt[u]):.2f} (n {u.sum()}), no right {np.mean(~tt[v]):.2f} (n {v.sum()});",end=" ")
            print("\n     label at .8:",{CL[c]:(round(float(np.mean(y0[mm&(P[:,c]>=.8)]==c)),2),int((mm&(P[:,c]>=.8)).sum())) for c in range(4) if (mm&(P[:,c]>=.8)).any()})
        _,top,rw,dd,rel,ra,rb=feats(A,B,True); 
        if t=="ZL":
            print("  commonest 25 (per 1000 in first, second section):"," ".join(f"{w} {1000*ra[i]:.0f}/{1000*rb[i]:.0f}" for i,w in enumerate(top[:25])))
            o=np.argsort(-dd)[:25]; print("  biggest movers:"," ".join(f"{top[i]}(#{i+1}) {1000*ra[i]:.0f}/{1000*rb[i]:.0f}" for i in o))
print("\n#### side looks (no classifier; not in the rules)")
for nm,a,b in(("plants: scribe 1 A v scribe 2 B",("1","A","H"),("2","B","H")),("scribe 2 bathing v scribe 3 star list",("2","B","B"),("3","B","S")),("scribe 2 bathing v text-only",("2","B","B"),("2","B","T"))):
    A,B=[list(get("ZL",g).values()) for g in(a,b)]; ob,p,md,n=shuf(A,B,300); print(nm,len(A),len(B),{f:(round(float(o),3),round(float(q),3)) for f,o,q in zip(FN,ob,p)})
