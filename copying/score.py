"""Score texts. Usage: score.py home | groups | verify"""
from base import *; from outside import *; import re,pickle
from collections import Counter,defaultdict
from concurrent.futures import ProcessPoolExecutor
def leaves(text):
    o=[]
    for b in text:
        d={}
        for p in b["pages"]: d.setdefault(re.match(r"f\d+",p["name"])[0],[]).append(p)
        o+=[dict(key=(b["key"],k),pages=v) for k,v in d.items()]
    return o
same=lambda t:t
def m19(t,seed,sh=6):
    try: return vs.Metrics.whole_text_metrics(t,random.Random(seed),shuffles=sh)
    except ZeroDivisionError: return {}
def both(t,ref,seed=0,sh=6): return {**m19(t,seed,sh),**outside(t,ref,seed)}
def se(o,k):
    v=np.array([x.get(k,np.nan) for x in o]); v=v[~np.isnan(v)]; n=len(v); return math.sqrt((n-1)/n*((v-v.mean())**2).sum()) if n>1 else float("nan")
def jk(t,ref,seed=0):
    f=both(t,ref,seed,12); o=[both(t[:i]+t[i+1:],ref,seed+i+1) for i in range(len(t))]; return f,{k:se(o,k) for k in f}
class Chain:
    """older kind of fake: two signs of memory, spaces included, restart at each line"""
    def __init__(s,src):
        s.c=defaultdict(Counter)
        for b in src:
            for p in b["pages"]:
                for _,l in p["lines"]:
                    x=["^","^"]+[u for w in l for u in list(w)+[" "]]
                    for a,b_,c in zip(x,x[1:],x[2:]): s.c[a,b_][c]+=1
        s.t={k:(list(v),list(v.values())) for k,v in s.c.items()}
    def write(s,lay,rng):
        o=[]
        for b in lay:
            P=[]
            for p in b["pages"]:
                L=[]
                for t,l in p["lines"]:
                    q=("^","^"); W=[];w=[]
                    while len(W)<len(l):
                        k,v=s.t.get(q) or s.t["^","^"]; c=rng.choices(k,v)[0]
                        if c==" ":
                            if not w: q=("^","^"); continue
                            W.append(tuple(w)); w=[]
                        else: w.append(c)
                        q=(q[1],c)
                    L.append((t,W))
                P.append(dict(name=p["name"],lines=L))
            o.append(dict(key=b["key"],pages=P))
        return o
def make(kind,arg,lay,seed):
    r=random.Random(seed)
    if kind=="shuffle": w=T.words_of(lay); r.shuffle(w); return T.lay_out(w,lay)
    if kind=="chain": return Chain(arg).write(lay,r)
    ex,par,cls,lsw=arg
    if lsw: vs.Scribe.LINE_START_WEIGHTS=lsw
    return (CLS.get(cls) or vs.Scribe)(ex,par,r).write(lay)
CLS={}
def job(a):
    kind,arg,lay,seed,ref,unit,jack_=a; t=make(kind,arg,lay,seed); t=leaves(t) if unit=="leaf" else t
    return jk(t,ref,seed) if jack_ else both(t,ref,seed)
def runs(pool,kind,arg,lay,ref,n=100,base=9000,unit="sheet",jack_=False): return list(pool.map(job,[(kind,arg,lay,base+i,ref,unit,jack_) for i in range(n)],chunksize=5))
def table(real,err,R,mult=1.):
    o={}
    for k in real:
        v=np.array([x.get(k,np.nan) for x in R]); v=v[~np.isnan(v)]
        if len(v)<10 or math.isnan(real[k]) or math.isnan(err[k]): continue
        o[k]=(real[k],err[k]*mult,v.mean(),v.std(ddof=1),(v.mean()-real[k])/math.sqrt((err[k]*mult)**2+v.std(ddof=1)**2+1e-12))
    return o
def summary(t):
    s=[]
    for n,K in (("his",[k for k in t if k not in KEYS]),("outside",[k for k in t if k in KEYS]),("  of which could arise",[n[0] for n in NAMES if n[3] and n[0] in t]),("  of which no rule",[n[0] for n in NAMES if not n[3] and n[0] in t])):
        z=np.array([abs(t[k][4]) for k in K]); s.append(f"{n}: match {(z<2).sum()} near {((z>=2)&(z<3)).sum()} miss {(z>=3).sum()} of {len(z)}, sum {(z**2).sum():.1f}")
    return " | ".join(s)
def show(cols):
    ks=list(next(iter(cols.values())))
    print(f"{'':46s}{'real':>9s}{'err':>7s} "+"".join(f"{c[:15]:>22s}" for c in cols)); pn={n[0]:n[1] for n in NAMES}
    for k in ks:
        r=next(c[k] for c in cols.values() if k in c); print(f"{pn.get(k,'* '+k):46s}{r[0]:9.3f}{r[1]:7.3f} "+"".join(f"{c[k][2]:9.2f} ({c[k][3]:.2f}) {c[k][4]:+5.1f}"  if k in c else f"{'-':>22s}" for c in cols.values()))
def save(name,d): pickle.dump(d,open(HERE/f"{name}.pkl","wb"))
def load(name): return pickle.load(open(HERE/f"{name}.pkl","rb"))
if __name__=="__main__":
    h=sheets("home"); tr,te=h[0::2],h[1::2]; ex=T.words_of(tr[:1]); ref=reference(tr); arg=(ex,HIS,None,None)
    with ProcessPoolExecutor(2) as pool:
        if sys.argv[1]=="home":
            r,e=jk(te,ref); fr,fe=jk(tr[1:],reference(te))
            P=runs(pool,"scribe",arg,te,ref); C=runs(pool,"chain",tr,te,ref); X=runs(pool,"shuffle",None,te,ref)
            cols={"program":table(r,e,P),"letter chain":table(r,e,C),"shuffled":table(r,e,X)}
            r2,e2=jk(te,ref); cols["book's other half"]={k:(r[k],e[k],fr[k],fe[k],(fr[k]-r[k])/math.hypot(e[k],fe[k])) for k in r}
            save("home",dict(cols=cols,real=r,err=e,P=P)); show(cols); [print(n,"\n   ",summary(t)) for n,t in cols.items()]
            rl,el=jk(leaves(te),ref); q=lambda K:float(np.median([e[k]/el[k] for k in K])); print("sheet error : leaf error, median, outside %.2f, his %.2f"%(q(KEYS),q([k for k in r if k not in KEYS])))
        if sys.argv[1]=="global":
            d=load("home"); r,e=d["real"],d["err"]; m={k:(np.nanmean([x[k] for x in d["P"]]),np.nanstd([x[k] for x in d["P"]],ddof=1)) for k in r}
            tot=lambda f,g,K:sum((f[k]-m[k][0])**2/(g[k]**2+m[k][1]**2) for k in K); Q=runs(pool,"scribe",arg,te,ref,100,50000,jack_=True)
            for n,K in (("his 19",[k for k in r if k not in KEYS]),("outside 21",KEYS),("outside, could arise",[n[0] for n in NAMES if n[3]]),("outside, no rule",[n[0] for n in NAMES if not n[3]])):
                a=tot(r,e,K); b=[tot(f,g,K) for f,g in Q]; print(f"{n}: real {a:.1f}; program's own texts median {np.median(b):.1f}, 95% below {np.percentile(b,95):.1f}; at least as far as the book: {sum(x>=a for x in b)} of 100",flush=True)
            for k in KEYS: # how often does a program text itself get called near or miss
                pass
            z=np.array([[abs(f[k]-m[k][0])/math.sqrt(g[k]**2+m[k][1]**2) for k in KEYS] for f,g in Q]); print("program's own texts fail a test (2 or more): mean %.1f of 21; 3 or more: %.1f"%((z>=2).sum(1).mean(),(z>=3).sum(1).mean()))
