import sys,os,random,collections,glob,re,time
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")); sys.dont_write_bytecode=True
import numpy as np
from scipy.special import gammaln
import vparse as V
R=V.ROOT+"/"
# text = list of pages: dict(strat, sheet, lines=[(top,[words])])
def voy(src,h,comma=True):
    P=[]
    for p in V.load(src,comma):
        if p["H"]!=h: continue
        L=[]
        for q in V.paragraphs(p):
            for i,(w,_) in enumerate(q):
                w=[x for x in w if "?" not in x and "*" not in x]
                if w: L.append((i==0,w))
        if sum(len(w) for _,w in L)>=40: P.append(dict(name=p["name"],strat=p["L"]+p["I"],sheet=p["sheet"],lines=L))
    c=collections.Counter(p["strat"] for p in P); return [p for p in P if c[p["strat"]]>=4]
def pour(words,T):
    """other text poured into the layout of T, kinds of page kept together"""
    o=[];i=0
    for p in sorted(T,key=lambda p:p["strat"]):
        L=[]
        for t,w in p["lines"]:
            L.append((t,words[i:i+len(w)])); i+=len(w)
        o.append(dict(p,lines=L))
    if i>len(words): return None
    return o
def book(f): return re.findall(r"[^\W\d_]+",open(f,encoding="utf8",errors="replace").read().lower())
class Tab:
    G=np.arange(-9,5.01,.1); RHO=np.array([1e-4,.002,.005,.01,.018,.03,.05,.08,.13,.2,.32]); PI=np.array([.02,.05,.1,.15,.2,.3,.4,.55,.7])
    def __init__(s,ns):
        s.ns=np.array(ns); s.u,s.ix=np.unique(s.ns,return_inverse=True); M=s.u.max()+1
        p=1/(1+np.exp(-s.G)); k=1/s.RHO-1
        a=(p[:,None]*k)[:,:,None]; b=((1-p)[:,None]*k)[:,:,None]; kk=k[None,:,None]
        s.T=np.full((len(s.u),len(p),len(k),M),-50.,np.float32)
        for i,n in enumerate(s.u):
            c=np.arange(n+1); s.T[i,:,:,:n+1]=gammaln(n+1)-gammaln(c+1)-gammaln(n-c+1)+gammaln(c+a)+gammaln(n-c+b)-gammaln(n+kk)+gammaln(kk)-gammaln(a)-gammaln(b)
        s.sh=np.arange(-8,17)
    def lr(s,C,rate):
        """C counts (features,pages), rate (features,pages). returns LR per feature and best fit"""
        g=np.log(rate/(1-rate)); g=np.rint((g+9)/.1).astype(int); o=[];rh=[];P0=[]
        for c,gg in zip(C,g):
            l=s.T[s.ix[None,:],np.clip(gg[None,:]+s.sh[:,None],0,len(s.G)-1),:,c[None,:]] # shift,page,rho
            z=c==0; base=l.sum(1); best=base.max(); k=np.unravel_index(base.argmax(),base.shape)
            rh.append(s.RHO[k[1]]); P0.append(np.exp(s.T[s.ix,np.clip(gg+s.sh[k[0]],0,len(s.G)-1),k[1],0]))
            if z.any():
                nz=l[:,~z].sum(1); p0=np.exp(l[:,z]); m=(~z).sum()
                alt=max((np.log(pi+(1-pi)*p0).sum(1)+nz+m*np.log(1-pi)).max() for pi in s.PI)
                o.append(max(0,2*(alt-best)))
            else: o.append(0.)
        return np.array(o),np.array(rh),np.array(P0)
def feats(words,kind):
    c=collections.Counter()
    if kind=="w": c.update(words); return [x for x,_ in c.most_common(40)]
    for w,n in collections.Counter(words).items():
        for x in set(w)|{w[i:i+2] for i in range(len(w)-1)}: c[x]+=n
    return [x for x,_ in c.most_common(60)]
def counts(T,F,kind):
    C=np.zeros((len(F),len(T)),int); d={f:i for i,f in enumerate(F)}
    for j,p in enumerate(T):
        for w,n in collections.Counter(x for _,l in p["lines"] for x in l).items():
            if kind=="w":
                if w in d: C[d[w],j]+=n
            else:
                for x in set(w)|{w[i:i+2] for i in range(len(w)-1)}:
                    if x in d: C[d[x],j]+=n
    return C
def rates(C,N,S):
    tot=C.sum(1)/N.sum(); r=np.zeros(C.shape)
    for s in set(S):
        k=np.array([x==s for x in S]); r[:,k]=((C[:,k].sum(1)+30*tot)/(N[k].sum()+30))[:,None]
    return np.clip(r,2e-4,.99)
def burst(C,N,S):
    r=rates(C,N,S); e=r*N; return np.mean(((C-e)**2).sum(1)/(e*(1-r)).sum(1))
def stat(T,tab,det=False):
    N=np.array([sum(len(l) for _,l in p["lines"]) for p in T]); S=[p["strat"] for p in T]; W=[x for p in T for _,l in p["lines"] for x in l]
    o=[];D={}
    for k in "ws":
        F=feats(W,k); C=counts(T,F,k); l,rh,p0=tab.lr(C,rates(C,N,S)); o.append(l.sum()); D[k]=(F,C,l,rh,p0)
    return (np.array(o),D) if det else np.array(o)
def slots(T):
    """pools keyed (group, top, place, last sign before)"""
    pool=collections.defaultdict(list)
    for p in T:
        for t,l in p["lines"]:
            for i,w in enumerate(l):
                pl=0 if i==0 else 2 if i==len(l)-1 else 1; a=l[i-1][-1] if i else ""
                for g in(p["strat"],(p["strat"],p["sheet"])):
                    pool[g,t,pl,a].append(w); pool[g,t,pl,None].append(w)
    return pool
def fake(T,pool,c,r):
    o=[]
    for p in T:
        by=collections.defaultdict(list); L=[]
        for t,l in p["lines"]:
            n=[]
            for i in range(len(l)):
                pl=0 if i==0 else 2 if i==len(l)-1 else 1; a=n[-1][-1] if i else ""
                g=(p["strat"],p["sheet"]) if r.random()<.3 else p["strat"]
                q=pool.get((g,t,pl,a)) or pool.get((p["strat"],t,pl,a)) or pool.get((p["strat"],t,pl,None)) or pool[p["strat"],False,1,None]
                w=r.choice(q)
                if r.random()<c and by[w[0]]: w=r.choice(by[w[0]])
                by[w[0]].append(w); n.append(w)
            L.append((t,n))
        o.append(dict(p,lines=L))
    return o
def tune(T,pool,seed=5):
    N=np.array([sum(len(l) for _,l in p["lines"]) for p in T]); S=[p["strat"] for p in T]
    def b(X):
        W=[x for p in X for _,l in p["lines"] for x in l]; F=feats(W,"w"); return burst(counts(X,F,"w"),N,S)
    t=b(T); cs=[0,.1,.2,.3,.4,.5,.6,.7,.8]; r=random.Random(seed); v=[np.mean([b(fake(T,pool,c,r)) for _ in range(4)]) for c in cs]
    v=np.maximum.accumulate(v); return float(np.interp(t,v,cs)),t
def judge(T,tab,K,seed=1,det=False):
    pool=slots(T); c,t=tune(T,pool); r=random.Random(seed); s,D=stat(T,tab,True)
    N=np.array([stat(fake(T,pool,c,r),tab) for _ in range(K)])
    z=(s-N.mean(0))/N.std(0); p=((N>=s).sum(0)+1)/(K+1)
    out=dict(c=c,burst=t,s=s,z=z,p=p,mean=N.mean(0))
    return (out,D) if det else out
def plantw(T,q,r):
    F=feats([x for p in T for _,l in p["lines"] for x in l],"w"); o=[]
    for p in T:
        ban={f for f in F if r.random()<q}; ok=[x for _,l in p["lines"] for x in l if x not in ban]
        o.append(dict(p,lines=[(t,[r.choice(ok) if x in ban else x for x in l]) for t,l in p["lines"]]) if ok else p)
    return o
def plants(T,k,r):
    W=[x for p in T for _,l in p["lines"] for x in l]; F=[x for x in feats(W,"s") if len(x)==1][:12]; o=[]
    for p in T:
        for _ in range(50):
            ban=set(r.sample(F,k)); ok=[x for _,l in p["lines"] for x in l if not ban&set(x)]
            if len(ok)>=8: break
        o.append(dict(p,lines=[(t,[r.choice(ok) if ban&set(x) else x for x in l]) for t,l in p["lines"]]))
    return o
def tabfor(T): return Tab([sum(len(l) for _,l in p["lines"]) for p in T])
def show(n,o): print(f"{n:42s} c={o['c']:.2f} burst={o['burst']:.2f} | words S={o['s'][0]:6.1f} (made {o['mean'][0]:5.1f}) z={o['z'][0]:+.1f} p={o['p'][0]:.3f} | signs S={o['s'][1]:6.1f} (made {o['mean'][1]:5.1f}) z={o['z'][1]:+.1f} p={o['p'][1]:.3f}",flush=True)
def books():
    B=sorted(glob.glob(R+"data/raw/medieval_books/*.txt"))+[R+"recut/texts/italian_clean.txt",R+"recut/texts/german_clean.txt"]
    B+=[f for f in sorted(glob.glob(R+"recut/texts3/*.txt")) if "seam" not in f and "voynich" not in f]+[R+"data/raw/latin_verse/"+x for x in("ovid_metamorphoses1_2.txt","vergil_georgics.txt")]
    return [f for f in B if "SOURCE" not in f]
if __name__=="__main__":
    m,h=sys.argv[1:3]; t0=time.time()
    if m=="looks":
        T=voy("ZL",h); tab=tabfor(T)
        for f in ["selfcopy_1","selfcopy_2","naibbe"]+[f"seam_ZL_{'1' if h=='1' else '23'}_{i}" for i in(1,2,3,4)]:
            X=pour(open(R+f"recut/texts/{f}.txt",encoding="utf8").read().split(),T)
            if X: show(f,judge(X,tab,100))
    if m=="practice": # layout taken from the Voynich, its own words only inside made books
        T=voy("ZL",h); tab=tabfor(T); print("scribe",h,"layout:",len(T),"pages",sum(len(l) for p in T for _,l in p["lines"]),"words"); K=100
        r=random.Random(7); pool=slots(T); c,_=tune(T,pool); print("reuse chance",c)
        # one shared chance set for plants on made books, for speed
        N=np.array([stat(fake(T,pool,c,r),tab) for _ in range(200)]); mu,sd=N.mean(0),N.std(0)
        for nm,f in(("made book, nothing planted",lambda X:X),("words banned 0.25",lambda X:plantw(X,.25,r)),("words banned 0.12",lambda X:plantw(X,.12,r)),("one sign banned per page",lambda X:plants(X,1,r)),("two signs banned per page",lambda X:plants(X,2,r))):
            z=np.array([(stat(f(fake(T,pool,c,r)),tab)-mu)/sd for _ in range(10)]); print(f"{nm:28s} z words",np.round(np.sort(z[:,0]),1),"| z signs",np.round(np.sort(z[:,1]),1),flush=True)
        for f in ["selfcopy_1","selfcopy_2","naibbe"]+[f"seam_ZL_{'1' if h=='1' else '23'}_{i}" for i in(1,2)]:
            X=pour(open(R+f"recut/texts/{f}.txt",encoding="utf8").read().split(),T); 
            if X: show(f,judge(X,tab,K))
    if m=="books":
        T=voy("ZL",h); tab=tabfor(T)
        for f in books():
            w=book(f); X=pour(w,T)
            if X: show(os.path.basename(f)[:40],judge(X,tab,60))
            if time.time()-t0>520: print("time"); break
    if m=="voynich":
        for src in("ZL","IT"):
            T=voy(src,h); tab=tabfor(T); o,D=judge(T,tab,500,det=True); show(f"Voynich {src} scribe {h} ({len(T)} pages)",o)
            for k in "ws":
                F,C,l,rh,p0=D[k]; print("  items with most gain:",", ".join(f"{F[i]} {l[i]:.1f} ({int((C[i]==0).sum())} empty, {p0[i].sum():.1f} expected)" for i in np.argsort(-l)[:6]))
                q=np.where(C==0,p0,1); a=np.argsort(q.ravel())[:6]; print("  sharpest holes:",", ".join(f"{F[i//len(T)]} on {T[i%len(T)]['name']} ({q.ravel()[i]:.4f})" for i in a))
