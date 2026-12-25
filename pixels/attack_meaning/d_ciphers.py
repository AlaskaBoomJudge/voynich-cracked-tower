import os; ROOT=os.getcwd()
from carry import *; import build as bd, random
from functools import lru_cache
PMc=lru_cache(None)(bd.PM); CV=bd.CV; N=NW; r0=np.random.default_rng(3); VW=[p for p in {w:0 for w in CV}]
pr3={w:parts(w) for w in VW}
def lay(T): return [[l[0] for l in L] for _,L in T]
def back(T,O): return [(nm,[(o,)+l[1:] for o,l in zip(q,L)]) for (nm,L),q in zip(T,O)]
def fixed(u,seed,pref=None,sig=0.,tau=0,jump=0.,st=1):
    """one table for the whole book. pref: word = each word gets a page factor, part = each start/middle/end gets one. tau>0: factors also wander, forgetting over tau words; jump = share renewed at the page turn"""
    r=random.Random(seed); g=np.random.default_rng(seed); c=Counter(u); n=len(u); tot=sum(CV.values()); have=dict.fromkeys(c,0.); own={k:[] for k in c}
    for w in bd.TV: k=r.choices(list(c),[max(c[k]/n-have[k],1e-9) for k in c])[0]; own[k].append(w); have[k]+=CV[w]/tot
    for k in own:
        if not own[k]: own[k].append(own[max(own,key=lambda z:len(own[z]))].pop())
    if pref=="word": keys={w:[i] for i,w in enumerate(VW)}; nk=len(VW)
    else:
        ix={}; keys={w:[ix.setdefault((j,p),len(ix)) for j,p in enumerate(pr3[w])] for w in VW}; nk=len(ix)
    KI={k:np.array([keys[w] for w in v]) for k,v in own.items() if v}; base={k:np.array([CV[w] for w in v],float) for k,v in own.items()}; f=g.normal(size=nk); it=iter(u); O=[]
    for _,L in Q:
        f=np.sqrt(1-jump)*f+np.sqrt(jump)*g.normal(size=nk) if pref else f; q=[]
        for l in L:
            o=[]
            for _ in l[0]:
                k=next(it); v=own[k]; wt=base[k].copy()
                if o: wt*=np.array([PMc(o[-1],z)**st for z in v])
                if pref: wt*=np.exp(sig*f[KI[k]].sum(1))
                o.append(v[np.searchsorted(np.cumsum(wt),g.random()*wt.sum())])
            if tau and pref: a=np.exp(-len(o)/tau); f=a*f+np.sqrt(1-a*a)*g.normal(size=nk)
            q.append(o)
        O.append(q)
    return back(Q,O)
def pagetable(u,seed):
    O=[];a=0
    for i,(_,L) in enumerate(Q):
        n=sum(len(l[0]) for l in L); O.append(bd.cipher(u[a:a+n],1,seed*1000+i,lay=[l[0] for l in L])); a+=n
    return back(Q,O)
def signs(T,seed):
    """signs swapped by page"""
    g=random.Random(seed); A=sorted({s for _,L in T for l in L for w in l[0] for s in w}); o=[]
    for nm,L in T: b=A[:]; g.shuffle(b); m=dict(zip(A,b)); o.append((nm,[(["".join(m[s] for s in w) for w in l[0]],)+l[1:] for l in L]))
    return o
def copier(seed,back_=40,p=.35,page=True):
    """nonsense: with chance p repeat a word written up to back_ words ago (page=True: on this page only), else a word from the whole stock"""
    g=np.random.default_rng(seed); al=[w for _,L in Q for l in L for w in l[0]]; h=[]; o=[]
    for nm,L in Q:
        if page: h=[]
        q=[]
        for l in L:
            t=[]
            for _ in l[0]: w=h[-g.integers(1,min(back_,len(h))+1)] if h and g.random()<p else al[g.integers(len(al))]; t.append(w); h.append(w)
            q.append((t,)+l[1:])
        o.append((nm,q))
    return o
if __name__=="__main__":
    import os; which=os.environ["WHICH"]; un=[("latin",bd.units("latin","L",N)),("italian",bd.units("italian","L",N)),("german",bd.units("german","L",N))]; jobs=[(u,s) for s in(1,2) for _,u in un]; k0=lambda **k:[fixed(u,s*10+i,**k) for i,(u,s) in enumerate(jobs)]
    if which=="1":
        show("fixed table, no preference",k0()); show("(a) new table every page",[pagetable(u,s*10+i) for i,(u,s) in enumerate(jobs)])
        w=rd(ROOT+"/recut/texts/latin_clean.txt"); show("(b) signs swapped by page, Latin",[signs(pour2(Q,w,None,3000*i),i) for i in range(6)]); show("(b) signs swapped by page, Voynich words",[signs(Q,i) for i in range(6)])
        for p in(.2,.35): show(f"nonsense, copies inside page only, {p}",[copier(i,p=p) for i in range(6)]); show(f"nonsense, copies across the turn, {p}",[copier(i,p=p,page=False) for i in range(6)])
    elif which=="3":
        for tau,j in((300,0.),(300,1.),(300,.5)): show(f"(c) taste by part .4 wanders {tau}, jump {j}",k0(pref="part",sig=.4,tau=tau,jump=j)[:4])
    else:
        for pf,sg in(("word",.7),("word",1.2),("part",.25),("part",.4)): show(f"(c) page taste by {pf} {sg}, held",k0(pref=pf,sig=sg,jump=1.))
        for tau,j in((150,0.),(300,0.),(150,1.),(300,1.),(300,.5)): show(f"(c) taste by part .4 wanders {tau}, jump {j}",k0(pref="part",sig=.4,tau=tau,jump=j))
