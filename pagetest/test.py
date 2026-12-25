"""ADDED or PREFERRED? Line-first s+X (s in d s y t p o; X an ordinary mid-line word). Does X's own mid-line rate ON THAT PAGE run high (page lift)?
Rule fixed before the real text is scored: fakes of both kinds are made on the real layout; the test counts only if their 95% ranges separate; the real value then falls in one, both or neither.
ADDED fake: line-first base words drawn from the page's own mid-line words (that token taken out of the count) or, with chance m, from the group; m set so that untouched line-first words (starting q, C, S, k, l) track their page as in the real text; then s put in front by the real rates given scribe and next sign.
PREFERRED fake: each line-first word replaced by a line-first word of the same scribe from any page of the group, picked by exp(b * page spelling score); b set so the spelling likeness to the page is as in the real text."""
import sys; sys.path[:0]=["path","pixels"]
exec(open("path/path.py",encoding="utf8").read().split('if __name__')[0])
import copy
seed=int(sys.argv[1]) if len(sys.argv)>1 else 1; rng=np.random.default_rng(seed); ADDS="dsytpo"; ok=lambda w:"?" not in w and len(w)>1
grp=lambda n:(meta[n].get("H"),meta[n].get("I"),meta[n].get("L"))
MID={};FIR={}
for n,L in PG:
    if (meta.get(n) or {}).get("H") not in("1","2","3"): continue
    m=[w for l,t,e in L for w in (l[1:-1]) if ok(w) and not t]; f=[l[0] for l,t,e in L if not t and len(l)>3 and ok(l[0])]
    if len(m)>=40 and len(f)>=4: MID[n]=m;FIR[n]=f
G={}; [G.setdefault(grp(n),[]).append(n) for n in MID]; G={k:v for k,v in G.items() if len(v)>=6}; MID={n:MID[n] for v in G.values() for n in v}; FIR={n:FIR[n] for n in MID}; gp={n:k for k,v in G.items() for n in v}
TOT=Counter(w for m in MID.values() for w in m)
def tables(MID):
    C={n:Counter(m) for n,m in MID.items()}; GC={k:sum((C[n] for n in v),Counter()) for k,v in G.items()}; return C,GC,{n:len(m) for n,m in MID.items()},{k:sum(len(MID[n]) for n in v) for k,v in G.items()}
def lift(w,n,T,k0=20):
    C,GC,N,GN=T; k=gp[n]; g=(GC[k][w]-C[n][w]+.5)/(GN[k]-N[n]+50); return np.log2((C[n][w]+k0*g)/(N[n]+k0)/g)
def is_sx(w,clean): 
    X=w[1:]; 
    if len(X)<2 or w[0] not in ADDS or TOT[X]<8: return False
    return (X[0] in "CS" and TOT[w]<=.15*TOT[X]) if clean else TOT[w]<=.5*TOT[X]
plainw=lambda w:w[0] in "qCSkl" and TOT[w]>=8
def stat(FIR,T):
    a=[lift(w[1:],n,T) for n,f in FIR.items() for w in f if is_sx(w,True)]; b=[lift(w[1:],n,T) for n,f in FIR.items() for w in f if is_sx(w,False)]; c=[lift(w,n,T) for n,f in FIR.items() for w in f if plainw(w)]; d=[lift(w,n,T) for n,f in FIR.items() for w in f if is_sx(w,True)]; return dict(X_clean=np.mean(a),X_wide=np.mean(b),plain_own=np.mean(c),sX_own=np.mean(d),n=len(a),nw=len(b))
# spelling score: page trigram model against group
tri=lambda w:[("^^"+w+"$")[i:i+3] for i in range(len(w)+1)]
TR={n:Counter(t for w in m for t in tri(w)) for n,m in MID.items()}; HH={n:Counter() for n in MID}
for n in MID:
    for t,v in TR[n].items(): HH[n][t[:2]]+=v
GT={k:sum((TR[n] for n in v),Counter()) for k,v in G.items()}; GH={k:sum((HH[n] for n in v),Counter()) for k,v in G.items()}
from functools import lru_cache
@lru_cache(None)
def spell(w,n):
    s=0;k=gp[n]
    for t in tri(w): g=(GT[k][t]-TR[n][t]+.5)/(GH[k][t[:2]]-HH[n][t[:2]]+12); s+=np.log((TR[n][t]+10*g)/(HH[n][t[:2]]+10)/g)
    return s
T0=tables(MID); sp=lambda FIR:np.mean([spell(w,n) for n,f in FIR.items() for w in f])
POOL={k:[w for n in v for w in FIR[n]] for k,v in G.items()}
def pref(b):
    o={}
    for n,f in FIR.items():
        P=POOL[gp[n]]; s=np.array([spell(w,n) for w in P]); q=np.exp(b*(s-s.max())); o[n]=[P[i] for i in rng.choice(len(P),size=len(f),p=q/q.sum())]
    return o
# add rates given scribe and next sign, from surplus over mid-line first signs
def rates():
    R={}
    for H in "123":
        F=[w for n in FIR if gp[n][0]==H for w in FIR[n]]; I=[w for n in MID if gp[n][0]==H for w in MID[n]]; cf=Counter(w[:2] for w in F); ci=Counter(w[:2] for w in I)
        for x in "CSaoktyd":
            sur={s:max(0,cf[s+x]/len(F)-ci[s+x]/len(I)) for s in ADDS}; bare=sum(v for k_,v in cf.items() if k_[0]==x)/len(F); tot=sum(sur.values())+min(bare,sum(v for k_,v in ci.items() if k_[0]==x)/len(I)); R[H,x]={s:v/tot for s,v in sur.items()} if tot else {}
    return R
RT=rates(); GP={k:[w for n in v for w in MID[n]] for k,v in G.items()}
def add(m):
    o={};M2={}
    for n,f in FIR.items():
        pg=list(MID[n]); idx=list(rng.permutation(len(pg))); used=set(); q=[]
        for _ in f:
            if rng.random()<m: w=GP[gp[n]][rng.integers(len(GP[gp[n]]))]
            else: i=idx.pop(); used.add(i); w=pg[i]
            r=RT.get((gp[n][0],w[0]),{}); u=rng.random(); c=0
            for s,v in r.items():
                c+=v
                if u<c: w=s+w; break
            q.append(w)
        o[n]=q; M2[n]=[w for i,w in enumerate(pg) if i not in used]
    return o,tables(M2)
if __name__=="__main__":
    real=stat(FIR,T0); rs=sp(FIR); print("pages",len(MID),"line-first words",sum(map(len,FIR.values())),"usable s+X: clean",real["n"],"wide",real["nw"])
    bs=[0,.25,.5,.75,1,1.5]; v=[np.mean([sp(pref(b)) for _ in range(4)]) for b in bs]; b=float(np.interp(rs,v,bs)); ms=[0,.2,.4,.6,.8,1]; u=[np.mean([stat(*add(m))["plain_own"] for _ in range(6)]) for m in ms]; m=float(np.interp(-real["plain_own"],[-x for x in u],ms))
    print(f"tuning: spelling likeness real {rs:.3f}, preferred fakes by b {np.round(v,3)} -> b {b:.2f}; plain words' own page lift real {real['plain_own']:.3f}, added fakes by m {np.round(u,3)} -> m {m:.2f}",flush=True)
    A=[stat(*add(m)) for _ in range(200)]; B=[stat(pref(b),T0) for _ in range(200)]
    for k in ("X_clean","X_wide","sX_own","plain_own"):
        a=[x[k] for x in A]; p=[x[k] for x in B]; print(f"{k:10s} ADDED {np.mean(a):+.3f} [{np.percentile(a,2.5):+.3f},{np.percentile(a,97.5):+.3f}] | PREFERRED {np.mean(p):+.3f} [{np.percentile(p,2.5):+.3f},{np.percentile(p,97.5):+.3f}] | told apart {100*np.mean(np.array(a)[:,None]>np.array(p)[None]):.0f}%")
    print("words counted: added",round(np.mean([x['n'] for x in A])),"preferred",round(np.mean([x['n'] for x in B])))
    print("REAL",{k:round(float(v),3) for k,v in real.items()})
    # same thing for mid-line words s+X: what local likeness alone gives
    MM={n:[w for w in q if is_sx(w,False)] for n,q in MID.items()}; print("mid-line s+X words (wide): X page lift",round(np.mean([lift(w[1:],n,T0) for n,q in MM.items() for w in q]),3),"n",sum(map(len,MM.values())))
    for H in "123":
        F={n:f for n,f in FIR.items() if gp[n][0]==H}; r=stat(F,T0); a=[];p=[]
        for _ in range(60): x,t=add(m); a.append(stat({n:x[n] for n in F},t)["X_clean"]); y=pref(b); p.append(stat({n:y[n] for n in F},T0)["X_clean"])
        print(f"scribe {H}: real {r['X_clean']:+.3f} (n {r['n']}) added {np.mean(a):+.3f} [{np.percentile(a,2.5):+.3f},{np.percentile(a,97.5):+.3f}] preferred {np.mean(p):+.3f} [{np.percentile(p,2.5):+.3f},{np.percentile(p,97.5):+.3f}]")
