"""Own check of concept 4. Null: a smooth curve (kernel in log scale, bandwidth .18) fitted to the counts, whole numbers drawn from it.
Score: smallest upper tail p over totals (binomial, expected>=3) and multiples 2..30 (share of cases on a multiple, binomial)."""
import re,glob,sys,collections
import numpy as np
from scipy.stats import binom
Z={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}
def words(s,comma):
    s=re.sub(r"<!.*?>","",s); s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s); s=s.replace("<->",".").replace("<~>","."); s=re.sub(r"<[^>]*>","",s); s=re.sub(r"@\d+;?","*",s)
    s=s.replace(",","." if comma else ""); return [x for x in re.split(r"[.\s]+",s) if re.search(r"[\w?*]",x)]
def data(src,comma):
    D=collections.defaultdict(list);pg=None;W=None
    for l in open(Z[src],encoding="utf8",errors="replace"):
        m=re.match(r"<(f\w+)>\s*<!(.*?)>",l)
        if m: pg=m[1]; g=dict(re.findall(r"\$(\w)=(\S)",m[2])); H=g.get("H","0"); S=g.get("I")=="S"; cur=None; continue
        m=re.match(r"<f\w+\.\w+,(.)(\w\w)>\s*(.*)",l)
        if not m: continue
        w=len(words(m[3],comma))
        if m[2][0]=="C": D["ring"].append((w,pg))
        if m[2][0]!="P" or m[2]=="Pt": continue
        if "<%>" in m[3] or cur is None: cur=[0,0]; D["raw"].append((cur,H,S,pg))
        cur[0]+=w; cur[1]+=1
        if "<$>" in m[3]: cur=None
    o={}
    for h in "123":
        P=[x for x in D["raw"] if x[1]==h]
        o["words/par",h]=[x[0][0] for x in P]; o["lines/par",h]=[x[0][1] for x in P]
        q=collections.OrderedDict()
        for x in P: a=q.setdefault(x[3],[0,0,0]); a[0]+=x[0][0];a[1]+=x[0][1];a[2]+=1
        for i,k in enumerate(("words/page","lines/page","pars/page")): o[k,h]=[a[i] for a in q.values()]
    o["words/par","starred"]=[x[0][0] for x in D["raw"] if x[2]]
    o["words/ring","all"]=[w for w,_ in D["ring"]]
    return {k:np.array(v) for k,v in o.items()},D
MM=np.arange(2,31)
def curve(x,bw=.18):
    M=int(x.max()*1.6)+4; t=np.arange(1,M+1); e=np.log(np.arange(0,M+1)+.5); 
    from scipy.special import ndtr
    s=np.maximum(bw,.7/x)  # at least .7 of a unit
    c=ndtr((e[None,:]-np.log(x)[:,None])/s[:,None]); p=np.diff(c,axis=1).mean(0); return p/p.sum()
class G:
    def __init__(s,x):
        s.x=x;s.n=len(x);s.p=curve(x);s.M=len(s.p); t=np.arange(1,s.M+1)
        s.ok=s.p*s.n>=3; s.mu=x.mean(); s.D=((t[None,:]%MM[:,None])==0).astype(float); s.pm=s.D@s.p; s.okm=(MM<=max(3,1.2*x.mean()))&(s.pm*s.n>=2)
    def lp(s,C):
        a=binom.logsf(C[...,s.ok]-1,s.n,s.p[s.ok]); b=binom.logsf((C@s.D.T)[...,s.okm]-1,s.n,s.pm[s.okm]); return np.concatenate([a,b],-1)/np.log(10)
    def lab(s): return [f"total {i+1}" for i in np.where(s.ok)[0]]+[f"x{m}" for m in MM[s.okm]]
def judge(D,B=4000,seed=3):
    g=np.random.default_rng(seed); mn=np.zeros(B); L=[]; tries=0
    for k,x in D.items():
        if len(x)<15: continue
        q=G(x); C=np.bincount(x,minlength=q.M+1)[1:]; r=q.lp(C[None,:].astype(float))[0]
        S=g.multinomial(q.n,q.p,size=B)
        # refit effect: smooth curve is refitted on each draw for a fair chance case
        n=np.empty(B)
        for i in range(B):
            y=np.repeat(np.arange(1,q.M+1),S[i]); 
            if B<=500 or i<B: 
                qq=G(y); c=np.bincount(y,minlength=qq.M+1)[1:].astype(float); v=qq.lp(c[None,:])[0]; n[i]=v.min() if len(v) else 0
        mn=np.minimum(mn,n); tries+=len(r); l=q.lab(); L+=[(r[i],k,l[i],) for i in np.argsort(r)[:4]]
    L.sort(key=lambda a:a[0]); return tries,[(f"{a:.2f}",*k,l,round(float(((mn<=a+1e-9).sum()+1)/(B+1)),4)) for a,k,l in L[:5]]
if __name__=="__main__":
    B=1000
    if sys.argv[1]=="v":
        for src,c in(("ZL",1),("ZL",0),("IT",1)):
            D,_=data(src,c); print(src,c,{k:len(v) for k,v in D.items()} if c and src=="ZL" else "",*judge(D,B),flush=True)
    if sys.argv[1]=="p":
        g=np.random.default_rng(9); D,_=data("ZL",1); base={k:v for k,v in D.items()}
        def smooth(): return {k:g.choice(np.arange(1,len(curve(v))+1),len(v),p=curve(v)) for k,v in base.items()}
        for i in range(6): print("smooth",judge(smooth(),200)[1][:1],flush=True)
        for key in(("words/ring","all"),("words/page","3"),("words/page","1"),("lines/par","3"),("words/par","1")):
            for f in(.2,.4):
                for m in(7,12):
                    X=smooth(); x=X[key]; i=g.random(len(x))<f; x[i]=np.maximum(m,np.rint(x[i]/m)*m); t=judge({key:x},400); print("plant",key,f,m,t[1][:1],flush=True)
    if sys.argv[1]=="b":
        for f in sorted(glob.glob("data/raw/medieval_books/*.txt")):
            c=np.array([len(q.split()) for q in re.split(r"\n\s*\n",open(f,encoding="utf8",errors="replace").read())]); c=c[(c>0)&(c<1500)]
            if len(c)>=80: print(f[-40:],len(c),judge({("words/par","b"):c},300)[1][:2],flush=True)
    if sys.argv[1]=="r":
        D,d=data("ZL",1); print([x for x in d["ring"] if x[1]=="f57v"])
        for src in Z:
            for l in open(Z[src],encoding="utf8"):
                if l.startswith("<f57v.3,"):
                    s=re.sub(r"<[^>]*>","",l); s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s); w=[a for a in re.split(r"[.,\s]+",s) if a]; print(src,len(w),w)
                    for p in range(5,30): print(p,sum(a==b for a,b in zip(w,w[p:])),len(w)-p,end="; ")
                    print()
