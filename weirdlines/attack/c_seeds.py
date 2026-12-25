import sys; sys.path.insert(0,"weirdlines"); from core import *; import pickle
TG={"f111v.33":4,"f113v.22":2,"f114r.14":5,"f75r.38":2,"f102r2.3":4}
f=sys.argv[1]; L=load(f); s=Txt(L); ids=[x["id"] for x in L]; T=s.score(); 
if f=="ZL": print("their loader: opd words",sum("opd" in w for x in L for w in x["words"]),"| 3S words",sum(len(x["words"]) for x in L if x["g"]=="3S"),"-an",sum(w.endswith("an") for x in L if x["g"]=="3S" for w in x["words"]))
def run(tag,B,seeds):
    H=[]
    for sd in seeds:
        rng=np.random.default_rng(sd); s.R=np.array([s.score(s.perm(rng),g=False) for _ in range(B)]); s.B=s.Bg=B; E=s.E(T); H.append([E[ids.index(t),k] for t,k in TG.items()]); last=E
    H=np.array(H); print(f,tag,"books",B,"seeds",len(H)); 
    for (t,k),c in zip(TG.items(),H.T): print("   ",t,"E median %.4f range %.4f to %.4f, at or under 0.1 in %d of %d"%(np.median(c),c.min(),c.max(),(c<=.1).sum(),len(c)))
    np.save(f"weirdlines/attack/seeds_{f}_{tag}.npy",H); return last
def full(tag,B,seed):
    E=run(tag,B,[seed]); strat=s.strat
    # direct: share of books with a line in the same group at least as high, scaled to the book as the study does
    for t,k in TG.items(): i=ids.index(t); m=strat==strat[i]; c=(s.R[:,m,k]>=T[i,k]-1e-9).sum(); print("    direct",t,"hits",c,"in",B,"books, whole-book rate",round(c/B*s.n/m.sum(),4))
    NE=np.array([s.E(s.R[b])[:,:6] for b in range(min(B,300))]); n1=(NE<=1).sum(1); nf=(NE<=.1).any(2).sum(1)
    print("   lines E<=1 real",(E[:,:6]<=1).sum(0),"lucky mean",n1.mean(0).round(2),"max",n1.max(0),"share of books as many",[(n1[:,k]>=(E[:,k]<=1).sum()).mean().round(3) for k in range(6)])
    print("   lines at E<=.1 any of six kinds: real",(E[:,:6]<=.1).any(1).sum(),"lucky mean",nf.mean().round(2),"share with 5+",(nf>=5).mean(),"max",nf.max(),flush=True)
    print("   top now",[(ids[i],KINDS[E[i,:6].argmin()],round(E[i,:6].min(),3)) for i in np.argsort(E[:,:6].min(1))[:12]],flush=True); np.save(f"weirdlines/attack/E_{f}_{tag}.npy",E)
run("theirs",100,range(100,110)); full("theirs1000",1000,500)
# page-only shuffle
u={}; s.cls=np.array([u.setdefault((L[i]["page"],s.ttop[k] and s.role[k]==1,s.role[k]),len(u)) for k,i in enumerate(s.li)])
rng=np.random.default_rng(5); lam=np.zeros(s.n)
full("page",600,501)
