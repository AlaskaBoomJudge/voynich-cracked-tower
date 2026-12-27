"""Real pages: does the letter mix move the angle? Words of the same page (same nib), then every plant page reweighted to one letter mix."""
from lib import *; from scipy.optimize import minimize
F=json.load(open("human/attack_pen_ruler/main.json")); P=[p for p in ALL if F[p].get("text") and p in BX]; g=np.random.default_rng(3)
FE=[("gallows",r"[tkpf]"),("ch/sh",r"ch|sh"),("e",r"(?<!c)(?<!s)e"),("d",r"d"),("y",r"y"),("o",r"o"),("a",r"a"),("i-strokes",r"i"),("l",r"l"),("r",r"r"),("s alone",r"s(?!h)"),("q",r"q"),("edy",r"edy"),("n/m",r"[nm]")]
def pts(p):
    q=z(p); t=(q["inb"]>.5)&(q["box"]>=0); return q["th"][t]-F[p]["lt"],q["ink"][t],q["box"][t],q
print("1. SAME PAGE, words with the sign minus words without it (degrees; clear pages, sheets redrawn)")
for n,rx in FE:
    D={}; C={}
    for p in P:
        th,ink,b,_=pts(p); has=np.array([bool(re.search(rx,w[0])) for w in BX[p]])[b]
        if min(has.sum(),(~has).sum())<2000: continue
        u=fitw(th[has],ink[has],np.ones(has.sum()),8); v=fitw(th[~has],ink[~has],np.ones((~has).sum()),8)
        if u and v and min(u[1],v[1])>=1.15: D[p]=gap(u[0],v[0]); C[p]=u[1]-v[1]
    if len(D)>9: k=list(D); f=lambda q:cm([D[p] for p in q]); print(f"   {n:10s}{f(k):+5.1f} {ci(boots(k,f))}  thick/thin {np.median(list(C.values())):+.2f}  {len(k)} pages",flush=True)
# letters per word -> page mix
def X(p): return np.array([[len(re.findall(rx,w[0])) for _,rx in FE] for w in BX[p]],float)
def balance(XX,w0,target,sd,lam=.003):
    Y=(XX-target)/sd; f=lambda l:(lambda e:(np.log((w0*np.exp(e-e.max())).sum())+e.max()+lam*len(l)*(l@l),(w0*np.exp(e-e.max()))@Y/(w0*np.exp(e-e.max())).sum()+2*lam*len(l)*l))(Y@l); r=minimize(f,np.zeros(Y.shape[1]),jac=True,method="L-BFGS-B"); e=Y@r.x; w=np.exp(e-e.max()); return w
Q={k:[p for p in P if K(p)==v] for k,v in GR.items()}; M={k:np.mean([X(p).mean(0) for p in v],0) for k,v in Q.items()}; sd=np.concatenate([X(p) for p in P]).std(0)
print("\nletters per word by group:"); [print("  ",k,dict(zip([a for a,_ in FE],np.round(v,2).tolist()))) for k,v in M.items()]
def rew(p,tar):
    th,ink,b,_=pts(p); XX=X(p); w=balance(XX,np.ones(len(XX)),tar,sd); r=fitw(th,ink,w[b]); ess=w.sum()**2/(w@w)/len(w); got=(w[:,None]*XX).sum(0)/w.sum(); return r and r[0],ess,abs((got-tar)/sd).mean(),abs((XX.mean(0)-tar)/sd).mean()
for tn in ("L1 plants","L2 plants","L2 bathing"):
    A={}; q=[]
    for p in P:
        if K(p) in GR.values():
            r=rew(p,M[tn]); 
            if r[0] is not None: A[p]=r[0]; q.append(r[1:])
    print(f"\n2. every page reweighted to the letter mix of {tn}; mismatch {np.mean([a[2] for a in q]):.3f} -> {np.mean([a[1] for a in q]):.3f} sd, effective share of words {np.mean([a[0] for a in q]):.2f}"); table(A," ")
    for k,v in Q.items(): v=[p for p in v if p in A]; f=lambda q:cm([gap(A[p],F[p]['text'][0]) for p in q]); print("   shift from reweighting,",k,"%+.1f"%f(v),ci(boots(v,f)))
print("\n3. cuts, words only")
def cut(tag,f):
    A={}
    for p in P:
        if K(p) not in GR.values(): continue
        th,ink,b,q=pts(p); t=(q["inb"]>.5)&(q["box"]>=0); m=f(th,ink,{k:q[k][t] for k in ("H","dk","sharp","lab")})
        if m.sum()<1000: continue
        r=fitw(th[m],ink[m],np.ones(m.sum()),8)
        if r and r[1]>=1.15: A[p]=r[0]
    table(A,tag)
cut("blobs under 21 px high (no gallows, no tails)",lambda a,b,q:q["H"]<21); cut("blobs 21 px and up",lambda a,b,q:q["H"]>=21); cut("darkest half of the strokes on the page",lambda a,b,q:q["dk"]>=np.median(q["dk"])); cut("palest half",lambda a,b,q:q["dk"]<np.median(q["dk"])); cut("no very heavy points (ink under 90th percentile; joins and blots)",lambda a,b,q:b<np.percentile(b,90))
