"""Does any pen evidence favour the lineup as a chain of neighbours? Fixed before the first run:
PRIMARY = full fingerprint (7 measures, z-scored over the star pages), Euclid, all sides. All else counts as extra tries."""
import json,itertools,numpy as np
F=json.load(open("human/attack_pen_ruler/main.json")); R=json.load(open("human/attack_sheet_ruler/pages.json")); C=json.load(open("human/attack_sheet_causes/feats.json"))
LINE=[(105,114),(104,115),(106,113),(107,112),(108,111),(103,116)]; TODAY=[5,1,0,2,3,4] # lineup index of 103,104,105,106,107,108
N=["ang1","ang2","thick","width","dark","height","slant"]; K=["sharp","rb","br"]
def row(p):
    f,r,c=F.get(p),R.get(p),C.get(p)
    if not(f and r and c and f.get("text")): return None
    return [f["text"][0],r["edge"],np.log(f["text"][1]),f["ink"],f["dk"],f["H"],c["slant"]],[f["sharp"],c["rb"],c["br"]]
ALL={p:row(p) for p in F}; ALL={p:v for p,v in ALL.items() if v and np.isfinite(v[0]+v[1]).all()}
pg=[(i,j,s,f"f{l}{s}") for i,sh in enumerate(LINE) for j,l in enumerate(sh) for s in "rv" if f"f{l}{s}" in ALL]
X=np.array([ALL[p][0] for *_,p in pg]); Q=np.array([ALL[p][1] for *_,p in pg]); L=np.array([2*i+j for i,j,*_ in pg]); S=np.array([s for _,_,s,_ in pg])
z=lambda a:(a-a.mean(0))/a.std(0)
def resid(X,Q): A=np.c_[np.ones(len(Q)),z(Q)]; return X-A@np.linalg.lstsq(A,X,rcond=None)[0]
# correction slopes learned on the other pages of the book (non-star), sections ignored
o=[p for p in ALL if p not in {q[3] for q in pg}]; XO=np.array([ALL[p][0] for p in o]); QO=np.array([ALL[p][1] for p in o])
ok=(np.abs(XO[:,0]-45)<40)&(np.abs(XO[:,1]-45)<40); B=np.linalg.lstsq(np.c_[np.ones(ok.sum()),QO[ok]],XO[ok],rcond=None)[0]
leaf=lambda Z,m=None:np.array([Z[(L==k)&(m if m is not None else True)].mean(0) if ((L==k)&(m if m is not None else True)).any() else np.full(Z.shape[1],np.nan) for k in range(12)])
sheet=lambda M:np.nanmean(M.reshape(6,2,-1),1)
def D(M,q=2): d=np.abs(M[:,None]-M[None]); return (d**q).sum(-1)**(1/q)
PM=np.array([p for p in itertools.permutations(range(6)) if p[0]<p[-1]]) # 360
FULL=np.array(list(itertools.permutations(range(6))))
def tot(d,P): return d[P[:,:-1],P[:,1:]].sum(1)
def rank(d,o): return int((tot(d,PM)<=tot(d,np.array([o]))[0]+1e-9).sum())
def match(ids):
    if not ids: yield []; return
    for k in ids[1:]:
        for r in match([i for i in ids if i not in(ids[0],k)]): yield [(ids[0],k)]+r
MM=np.array(list(match(list(range(12))))); REAL=np.arange(12).reshape(6,2)
hits=(np.abs(MM[:,:,0]//2-MM[:,:,1]//2)==0).sum(1)
Z=z(X); white=lambda A:(lambda U,s:U[:,:4]*np.sqrt(len(A)))(*np.linalg.svd(A,full_matrices=False)[:2])
V={"FULL (primary)":Z,"angle only":Z[:,:2],"no angle":Z[:,2:],"no ink/width":Z[:,[0,1,2,5,6]],"angle counted once":np.c_[Z[:,:2].mean(1),Z[:,2:]],"4 main axes, equal":white(Z),
 "FULL minus photo (star pages)":z(resid(X,Q)),"FULL minus photo (other pages)":z(X-Q@B[1:]),"angle minus photo (star pages)":z(resid(X,Q))[:,:2]}
if __name__=="__main__":
    print(len(pg),"pages; missing:",[f"f{l}{s}" for sh in LINE for l in sh for s in "rv" if f"f{l}{s}" not in ALL],"; other pages",ok.sum())
    print("correlation of each measure (pages) with sharp, skin colour, brightness"); 
    for i,n in enumerate(N): print(f"  {n:7s}",*[f"{np.corrcoef(X[:,i],Q[:,j])[0,1]:+.2f}" for j in range(3)])
    print("sheet means (z)"); 
    for s,r in zip(LINE,sheet(leaf(Z))): print(" ",s,r.round(2))
    print("\nCHAIN: rank among 360 (18 = .05); link = rank of 108/111~103/116 among 15 sheet pairs, 1 closest")
    allT=[]; pr=None
    for q in (2,1):
        for sd,m in (("both",None),("fronts",S=="r"),("backs",S=="v")):
            for n,A in V.items():
                d=D(sheet(leaf(A,m)),q)
                if np.isnan(d).any(): print(n,sd,"missing"); continue
                rl,rt=rank(d,list(range(6))),rank(d,TODAY); u=d[np.triu_indices(6,1)]; k=int((u<=d[4,5]+1e-9).sum())
                t=tot(d,FULL); r=t.argsort().argsort()  # rank of each relabelling, for the correction
                from_scipy=np.searchsorted(np.sort(t),t+1e-9,side="right")/720; allT.append(from_scipy)
                b=PM[tot(d,PM).argmin()]; print(f"  L{q} {sd:6s} {n:32s} lineup {rl:3d}/360 p {rl/360:.3f} | today {rt:3d}/360 | link {k:2d}/15 | best {'-'.join(str(LINE[i][0]) for i in b)}")
    T=np.array(allT); mn=T.min(0); me=mn[0]; ti=int(np.where((FULL==TODAY).all(1))[0][0])
    print(f"tries {len(T)}: lineup best p {me:.3f}, corrected (all relabellings, same best-of) {np.mean(mn<=me+1e-9):.3f}; today's best p {mn[ti]:.3f}, corrected {np.mean(mn<=mn[ti]+1e-9):.3f}")
    print("single measures and confounds, lineup / today / link")
    for n,a in [(n,Z[:,[i]]) for i,n in enumerate(N)]+[(k,z(Q)[:,[i]]) for i,k in enumerate(K)]+[("photo all 3",z(Q))]:
        d=D(sheet(leaf(a))); print(f"  {n:12s} {rank(d,list(range(6))):3d}/360 {rank(d,TODAY):3d}/360 link {int((d[np.triu_indices(6,1)]<=d[4,5]+1e-9).sum())}/15")
    print("\nPAIRS: real pairing among 10,395 (both sides)")
    ntry=0
    for n,a in list(V.items())+[(n,Z[:,[i]]) for i,n in enumerate(N)]+[("PHOTO "+k,z(Q)[:,[i]]) for i,k in enumerate(K)]+[("PHOTO all 3",z(Q))]:
        d=D(leaf(a)); t=d[MM[:,:,0],MM[:,:,1]].sum(1); t0=d[REAL[:,0],REAL[:,1]].sum(); r=int((t<=t0+1e-9).sum()); ntry+=1
        print(f"  {n:32s} rank {r:5d} p {r/10395:.4f} | real pairs in best pairing {hits[t.argmin()]}/6")
    print("  tries",ntry,"; Bonferroni bar",round(.05/ntry,4))
    # controls
    g=np.random.default_rng(1); lf=leaf(Z); dd=lf[::2]-lf[1::2]; nl=np.sqrt((dd**2).mean(0)/2); sm=sheet(lf); vs=np.maximum(sm.var(0,ddof=1)-nl**2/2,0); print("\nleaf noise (z)",nl.round(2)," true sheet spread sd (z)",np.sqrt(vs).round(2)," angle z unit in deg",X[:,:2].std(0).round(2))
    def power(gen,cols,n=600):
        c=np.array(cols); return np.mean([rank(D(gen(c)),list(range(6)))<=18 for _ in range(n)])
    noise=lambda c:g.normal(0,nl[c]/2**.5,(6,len(c)))
    def walk(share):
        def f(c):
            w=np.cumsum(g.normal(size=(6,len(c))),0); w/=np.sqrt(35/12); return np.sqrt(vs[c])*(np.sqrt(share)*w+np.sqrt(1-share)*g.normal(size=(6,len(c))))+noise(c)
        return f
    def slide(e,w):
        def f(c): return np.outer(np.arange(6)/5,e*g.choice([-1,1],len(c)))+g.normal(size=(6,len(c)))*np.sqrt(vs[c])*w+noise(c)
        return f
    print("CONTROL A: wander (random walk along lineup) makes this share of the real sheet spread -> share of runs in best 5%")
    for s in (0,.25,.5,.75,1): print(f"  {s:.2f}  full {power(walk(s),range(7)):.2f}  angle only {power(walk(s),[0,1]):.2f}")
    print("CONTROL B: steady slide end to end, in page sd (x), every measure; sheet wobble 0 / half / as real")
    for e in (0,.5,1,1.5,2,3,4): print(f"  {e:.1f}  full",*[f"{power(slide(e,w),range(7)):.2f}" for w in(0,.5,1)]," angle only",*[f"{power(slide(e,w),[0,1]):.2f}" for w in(0,.5,1)])
    print("CONTROL C: slide added to the REAL sheets re-dealt at random, full / angle only")
    for e in (0,1,2,3,4,6): print(f"  {e}",*[f"{np.mean([rank(D(sm[g.permutation(6)][:,c]+np.outer(np.arange(6)/5,e*g.choice([-1,1],len(c)))),list(range(6)))<=18 for _ in range(600)]):.2f}" for c in(list(range(7)),[0,1])])
