"""Stricter PREFERRED fake: line-first words are also drawn toward pages rich in the word itself and in its one-sign neighbours (local likeness), strength c set so untouched line-first words track their page as in the real text.
New second measure: X's page lift minus the lift of the OTHER one-sign neighbours of s+X (likeness alone lifts all; adding lifts X). Changed after seeing test.py, in the direction that hurts the 'added' story."""
import sys; sys.path[:0]=["path","pixels"]
src=open("pagetest/test.py",encoding="utf8").read(); exec(src.split('if __name__=="__main__":')[0].replace('exec(open("path/path.py"','exec(open("path/path.py"',1))
if len(sys.argv)>2 and sys.argv[2]=="IT": raise SystemExit
ABC=sorted({x for w in TOT for x in w})
@lru_cache(None)
def nb(w):
    o={w[:i]+w[i+1:] for i in range(len(w))}|{w[:i]+a+w[i+1:] for i in range(len(w)) for a in ABC}|{w[:i]+a+w[i:] for i in range(len(w)+1) for a in ABC}; return tuple(x for x in o if x in TOT and x!=w and len(x)>1)
def setlift(ws,n,T,k0=20):
    C,GC,N,GN=T;k=gp[n]; c=sum(C[n][x] for x in ws); g=(sum(GC[k][x] for x in ws)-c+.5)/(GN[k]-N[n]+50); return np.log2((c+k0*g)/(N[n]+k0)/g)
@lru_cache(None)
def near(w,n): return .5*lift(w,n,T0)+.5*setlift(nb(w)+(w,),n,T0)
PM={}
for n in FIR:
    P=POOL[gp[n]]; PM[n]=(np.array([spell(w,n) for w in P]),np.array([near(w,n) for w in P]))
def pref2(b,c):
    o={}
    for n,f in FIR.items(): P=POOL[gp[n]]; s=b*PM[n][0]+c*PM[n][1]; q=np.exp(s-s.max()); o[n]=[P[i] for i in rng.choice(len(P),size=len(f),p=q/q.sum())]
    return o
def stat2(F,T):
    r=stat(F,T); 
    for nm_,cl in (("diff_clean",True),("diff_wide",False)): r[nm_]=np.mean([lift(w[1:],n,T)-setlift(tuple(x for x in nb(w) if x!=w[1:]),n,T) for n,f in F.items() for w in f if is_sx(w,cl) and len(nb(w))>1])
    return r
real=stat2(FIR,T0); rs=sp(FIR)
# tune c on plain words' own lift, b on spelling, by alternation
b,c=.18,.3
for it in range(5):
    cs=[0,.2,.4,.6,.9,1.3]; v=[np.mean([stat(pref2(b,x),T0)["plain_own"] for _ in range(5)]) for x in cs]; c=float(np.interp(real["plain_own"],np.maximum.accumulate(v),cs)); bs=[-.6,-.3,-.1,0,.1,.2,.4]; u=[np.mean([sp(pref2(x,c)) for _ in range(4)]) for x in bs]; b=float(np.interp(rs,u,bs))
m=.42; print(f"b {b:.2f} c {c:.2f}")
A=[stat2(*add(m)) for _ in range(300)]; B=[stat2(pref2(b,c),T0) for _ in range(300)]
print("check, plain words' page lift: real %.3f, preferred %.3f, added %.3f"%(real["plain_own"],np.mean([x["plain_own"] for x in B]),np.mean([x["plain_own"] for x in A])))
for k in ("X_clean","X_wide","diff_clean","diff_wide"):
    a=np.array([x[k] for x in A]); p=np.array([x[k] for x in B]); print(f"{k:10s} real {real[k]:+.3f} | ADDED {a.mean():+.3f} [{np.percentile(a,2.5):+.3f},{np.percentile(a,97.5):+.3f}] real beats {100*np.mean(real[k]>a):.0f}% | PREFERRED {p.mean():+.3f} [{np.percentile(p,2.5):+.3f},{np.percentile(p,97.5):+.3f}] real beats {100*np.mean(real[k]>p):.1f}% | told apart {100*np.mean(a[:,None]>p[None]):.0f}%",flush=True)
