"""Follow-up, chosen AFTER seeing chain.txt: where does the lineup's good rank come from?"""
from chain import *
def rk(M,o=None): # rank among all orders of the sheets given
    n=len(M); d=D(M); P=np.array([p for p in itertools.permutations(range(n)) if p[0]<p[-1]]); t=tot(d,P); t0=tot(d,np.array([o or list(range(n))]))[0]; r=int((t<=t0+1e-9).sum()); return f"{r}/{len(P)} p {r/len(P):.3f}"
SETS={"full":Z,"angle":Z[:,:2],"no angle":Z[:,2:]}
print("1 independent halves: outer-first leaves (103-108) alone, partner leaves (111-116) alone")
for n,A in SETS.items(): l=leaf(A); print(f"  {n:9s} first {rk(l[::2])} | partner {rk(l[1::2])}")
lf=leaf(Z)
print("  do the two leaves of a sheet agree, per measure (r over 6 sheets):",*[f"{N[i]} {np.corrcoef(lf[::2,i],lf[1::2,i])[0,1]:+.2f}" for i in range(7)])
print("  lineup neighbours, distance only ACROSS (a leaf to the other kind of leaf of the next sheet)")
for n,A in SETS.items():
    l=leaf(A); d=np.sqrt(((l[::2][:,None]-l[1::2][None])**2).sum(-1)); d=(d+d.T)/2; print(f"  {n:9s} {rank(d,list(range(6)))}/360")
print("2 ends or middle?")
for n,A in SETS.items():
    d=D(sheet(leaf(A))); t=tot(d,PM); e=[tuple(sorted((p[0],p[-1]))) for p in PM]; inn=np.array([x==(0,5) for x in e]); t0=tot(d,np.arange(6)[None])[0]
    best={k:min(t[i] for i in range(360) if e[i]==k) for k in set(e)}; print(f"  {n:9s} middle four given the ends {int((t[inn]<=t0+1e-9).sum())}/24 | this choice of ends {sorted(best,key=best.get).index((0,5))+1}/15")
print("3 drop one measure"); print("  ",*[f"-{N[i]} {rk(sheet(np.delete(lf,i,1)))};" for i in range(7)])
print("  drop one sheet"); sm=sheet(lf); print("  ",*[f"-{LINE[i][0]} {rk(np.delete(sm,i,0))} (no angle {rk(np.delete(sm[:,2:],i,0))});" for i in range(6)])
print("4 letters: the lineup came from the words, so does letter mix alone make it?")
P=[p for *_,p in pg]; MX=np.array([C[p]["mix"] for p in P]); fk=np.array([[C[p]["fake"][0],np.log(C[p]["fake"][1])] for p in P]); bal=np.array([np.log(C[p]["bal"][1]) for p in P])
print("  letter mix",rk(sheet(leaf(z(MX)))),"| made-up page, same words, pen held still",rk(sheet(leaf(z(fk)))),"| its thick-thin only",rk(sheet(leaf(z(fk[:,1:])))))
Z2=z(np.c_[X[:,0],X[:,1],bal,X[:,3:]]); print("  thick-thin with equal letters: full",rk(sheet(leaf(Z2))),"no angle",rk(sheet(leaf(Z2[:,2:]))))
oi=[p for p,k in zip(o,ok) if k and "mix" in C[p]]; MO=np.array([C[p]["mix"] for p in oi]); XX=np.array([ALL[p][0] for p in oi]); mu,sd=MO.mean(0),MO.std(0)+1e-9
A=(MO-mu)/sd; W=np.linalg.solve(A.T@A+10*np.eye(A.shape[1]),A.T@(XX-XX.mean(0))); Z3=z(X-(MX-mu)/sd@W)
print("  letter mix taken out (slopes from other pages): full",rk(sheet(leaf(Z3))),"no angle",rk(sheet(leaf(Z3[:,2:]))),"| pairs p",end=" ")
for a in (Z3,Z3[:,:2]): d=D(leaf(a)); t=d[MM[:,:,0],MM[:,:,1]].sum(1); print(round(float(np.mean(t<=d[REAL[:,0],REAL[:,1]].sum()+1e-9)),4),end=" ")
print("\n5 pairs, second book check: angle pairing vs book closeness: correlation of angle distance with leaf-number distance, non-partner leaves",end=" ")
nm=np.array([l for s in LINE for l in s]); d=D(leaf(Z[:,:2])); iu=[(i,j) for i in range(12) for j in range(i) if i//2!=j//2]; print(round(np.corrcoef([d[i,j] for i,j in iu],[abs(nm[i]-nm[j]) for i,j in iu])[0,1],2))
g=np.random.default_rng(5)
print("6 same best-of-54 bar, false alarms: see corrected p in chain.txt. Page-level shake: drop one page at a time, full rank:",*[rank(D(sheet(np.array([Z[(L==k)&(np.arange(len(Z))!=i)].mean(0) if ((L==k)&(np.arange(len(Z))!=i)).any() else np.full(7,np.nan) for k in range(12)]))),list(range(6))) for i in range(len(Z))])
