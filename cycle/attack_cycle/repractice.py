import sys; sys.path.insert(0,"../order")
import pages_practice as pp
from pages_practice import *
# planted difference scaled so the finished texts match the book; new seeds; cycles on the other clocks too
SC={"1":1/1.36,"2":1/1.24,"3":1/1.17}; pp.TOT=TOT*np.array([SC[h] for h in hh])
def same(X,Xa,Xb,ix):
    a=D.cen(Xa);b=D.cen(Xb); w=D.w[ix]; return float(((a[ix]*b[ix]).sum(1)*w).sum()/w.sum())
REAL={"1":.353,"2":.184,"3":.146}
sheet_rank={s:i for i,s in enumerate(sorted({(p["q"],p["b"]) for p in pg}))}
CK={"pos":pos,"leaf":np.array([p["leaf"] for p in pg]),"own":np.array([p["own"] for p in pg]),"sh":np.array([p["sh"] for p in pg]),"sheetstep":np.array([sheet_rank[p["q"],p["b"]] for p in pg]),"quirestep":np.array([sorted({p["q"] for p in pg}).index(p["q"]) for p in pg])}
def go(a):
    kind,s=a; rng=np.random.default_rng([770000+s]+[ord(c) for c in kind]); k=kind.split()
    if k[0]=="clock": x=CK[k[1]]; c=float(k[3])/100; u=np.sqrt(pp.TOT)[:,None]*(np.sqrt(c)*cyc(rng,int(k[2]),x,"regular")+np.sqrt(1-c)*nuis(rng)); t=draw(rng,st,g,N,u)
    else: t=make(kind,rng)
    p,z,_=D.test(t,rng,500); x=feats(t)[:3]; return kind,p,"/".join(map(str,D.names[int(z.argmax())])),[same(*x,np.flatnonzero(hh==h))/REAL[h] for h in "123"]
KN=["fitted levels","straight drift","wandering","page random","two styles","real books","copy text","letter chain"]
PL=[f"cycle {T} {c} book regular" for T in(7,12,28) for c in(50,25)]+[f"cycle {T} 100 quire regular" for T in(12,28)]+["cycle 12 100 book irregular","cycle 28 100 book irregular"]+[f"clock {c} {T} {s}" for c,T in(("leaf",7),("leaf",12),("own",12),("sh",12),("sheetstep",7),("sheetstep",4)) for s in(100,50,25)]
if __name__=="__main__":
    f=open("repractice.txt","w",encoding="utf8"); res=defaultdict(list)
    J=[(k,s) for k in KN for s in range(30)]+[(k,s) for k in PL for s in range(40)]; need={k:30 if k in KN else 40 for k in KN+PL}
    with Pool(3) as P:
        for k,p,b,r in P.imap(go,J):
            res[k].append((p,b,r))
            if len(res[k])==need[k]: q=np.array([x[0] for x in res[k]]); print(f"{k:30s} n {len(q)} p<=.05 {np.mean(q<=.05):.2f} p<=.01 {np.mean(q<=.01):.2f} median p {np.median(q):.2f} size x real {np.mean([x[2] for x in res[k]],0).round(2)} {Counter(x[1] for x in res[k]).most_common(2)}",file=f,flush=True)
