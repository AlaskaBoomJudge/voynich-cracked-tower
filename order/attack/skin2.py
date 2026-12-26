"""Pelling's four sheets: all fours counted exactly, 10 measures, 2 readings, equal length, one out, quire-matched, same-pair prize."""
from core import *
rng=np.random.default_rng(5); PI=("9|16","10|15","35|38","36|37")
R={"ZL":groups(),"IT2a":it2a()}
def ev(S,ix,q):
    n=len(S); F=np.array(list(itertools.combinations(range(n),4))); m=lambda F:np.mean([S[F[:,a],F[:,b]] for a,b in itertools.combinations(range(4),2)],axis=0)
    a=m(F); v=m(np.array([ix]))[0]; pall=np.mean(a>=v-1e-12)
    by=defaultdict(list); [by[x].append(i) for i,x in enumerate(q)]; D=np.array([x+y for A,B in itertools.combinations([b for b in by.values() if len(b)>1],2) for x in itertools.combinations(A,2) for y in itertools.combinations(B,2)])
    d=m(D); cr=lambda F:(S[F[:,0],F[:,2]]+S[F[:,0],F[:,3]]+S[F[:,1],F[:,2]]+S[F[:,1],F[:,3]])/4
    c=cr(D); cv=cr(np.array([ix]))[0]; T=np.array(list(itertools.combinations(range(n),3))); mt=lambda T:(S[T[:,0],T[:,1]]+S[T[:,0],T[:,2]]+S[T[:,1],T[:,2]])/3; t=mt(T)
    out=[float(np.mean(t>=mt(np.array([[i for i in ix if i!=x]]))[0]-1e-12)) for x in ix]
    return pall,float(np.mean(d>=v-1e-12)),float(np.mean(c>=cv-1e-12)),out,a,F
for rd,G in R.items():
    s=G["plants A, scribe 1"]; ks=list(s); N=[nm(s[k]) for k in ks]; q=[k[0] for k in ks]; U=[[l for _,p in s[k] for l in p] for k in ks]; ix=[N.index(x) for x in PI]; ln=[sum(map(len,u)) for u in U]
    print(f"\n== {rd}: words per sheet {[(x,ln[i],q[i]) for x,i in zip(PI,ix)]}, all sheets {sorted(ln)}; sheets by quire {Counter(q)}")
    print("columns: all six links against any four | against two+two from two quires | only the four cross-quire links, against the same | leaving out 9|16, 10|15, 35|38, 36|37 (threes of sheets)")
    SS=sims(U); Rk=[]
    for k,S in SS.items():
        a,b,c,o,al,F=ev(S,ix,q); Rk.append((-al).argsort().argsort()/len(al)); print(f"  {k:24s}{a:.4f} | {b:.4f} | {c:.4f} | {np.round(o,3).tolist()}  best partner of 9|16 {N[np.argsort(-S[ix[0]])[1] if np.argsort(-S[ix[0]])[0]==ix[0] else np.argsort(-S[ix[0]])[0]]}, of 10|15 {N[[j for j in np.argsort(-S[ix[1]]) if j!=ix[1]][0]]}; sheets whose best partner is 36|37: {sum([j for j in np.argsort(-S[i]) if j!=i][0]==ix[3] for i in range(len(N)) if i!=ix[3])}")
    Rk=np.array(Rk); me=[i for i,f in enumerate(F) if set(f)==set(ix)][0]
    for lab,w in(("three measures used",[0,1,2]),("all ten",list(range(len(Rk))))): 
        mi=Rk[w].min(0); av=Rk[w].mean(0); print(f"  {lab}: best of them corrected for picking {np.mean(mi<=mi[me]):.4f}; average rank {np.mean(av<=av[me]):.4f}")
    for kd in("words","pairs","threes"):
        n=int(sorted(ln)[2]*.95); keep=[i for i in range(len(U)) if ln[i]>=n]; print(f"  {kd}, sheets cut to {n} words (median of 60 draws), {len(keep)} sheets:",end=" ")
        z=[ev(matrix(thin([U[i] for i in keep],n,rng),kd),[keep.index(i) for i in ix],[q[i] for i in keep])[:3] for _ in range(60)] if all(i in keep for i in ix) else None; print(np.median(z,axis=0).round(3) if z else "a Pelling sheet is too short")
        A=matrix(U,kd); L=np.log(ln); iu=np.triu_indices(len(U),1); Z=np.c_[np.ones(len(iu[0])),L[iu[0]]+L[iu[1]],abs(L[iu[0]]-L[iu[1]])]; y=A[iu]; r=y-Z@np.linalg.lstsq(Z,y,rcond=None)[0]; S=np.zeros_like(A); S[iu]=r; S+=S.T; print("     length taken out by regression",[round(x,4) for x in ev(S,ix,q)[:3]])
        V=[[l for _,p in s[k] for l in p[1:]] for k in ks]; print("     without first lines",[round(x,4) for x in ev(matrix(V,kd),ix,q)[:3]])
print("\nthree of the four sheets side by side in a random order of 24 sheets:")
r=random.Random(1); c=0
for _ in range(200000):
    p=r.sample(range(24),24); f=[x<4 for x in p]; c+=any(f[i] and f[i+1] and f[i+2] for i in range(22))
print(c/200000)
