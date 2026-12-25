"""How much likeness of words two apart can the word between create by itself?  First-order chain at whole-word level:
given the middle word m, left and right neighbours are independent.  So pair the left neighbour of m here with right neighbours of m on OTHER leaves."""
from lib import *
u=units
for nm in ("ZL","IT"):
    S=[s for s in stretches(nm) if s.lang in "AB"]; V,ix,K=simmat([w for s in S for w in s.w]); K=K.astype(float)
    T=[(s.page,s.leaf,s.lang,a,m,b) for s in S for a,m,b in zip(s.w,s.w[1:],s.w[2:])]; print(nm,len(T),"triples",len({t[4] for t in T}),"middle words")
    a=np.array([ix[t[3]] for t in T]); b=np.array([ix[t[5]] for t in T]); leaf=np.array([t[1] for t in T]); lang=np.array([t[2]=="B" for t in T]); pages=sorted({t[0] for t in T}); pi={p:i for i,p in enumerate(pages)}; pg=np.array([pi[t[0]] for t in T])
    # doubly centred likeness per language (word main effects taken out)
    Kc=[]
    for L in (0,1):
        f=np.zeros(len(V)); np.add.at(f,a[lang==L],1); np.add.at(f,b[lang==L],1); f/=f.sum(); r=K@f; Kc.append(K-r[:,None]-r[None]+f@r)
    cls={"whole word":lambda w:w,"first2+last2":lambda w:u(w)[:2]+"."+u(w)[-2:],"last2":lambda w:u(w)[-2:],"first2":lambda w:u(w)[:2],"first+last":lambda w:u(w)[0]+u(w)[-1]}
    lv=np.unique(leaf); est={}
    def run(key):
        k=np.array([key(t[4])+("B" if t[2]=="B" else "A") for t in T]); s=np.full(len(T),np.nan); n0=np.zeros(len(T))
        for c in np.unique(k):
            I=np.where(k==c)[0]
            if len(I)<2: continue
            L=int(lang[I[0]]); X=Kc[L][np.ix_(a[I],b[I])]; Mk=leaf[I][:,None]!=leaf[I][None]; Y=Kc[L][np.ix_(b[I],a[I])]
            n=Mk.sum(1); g=n>0; s[I[g]]=(((X+Y)/2*Mk).sum(1)[g])/n[g]; n0[I]=n
        return s,n0
    real=np.where(lang,Kc[1][a,b],Kc[0][a,b])
    # baseline = general pair, other leaves, any middle -> ~0 by centring; compute
    back=np.full(len(T),np.nan)
    def boot(x,g):
        num=np.bincount(pg[g],x[g],len(pages)); d=np.bincount(pg[g],minlength=len(pages)); W=np.random.default_rng(0).multinomial(len(pages),[1/len(pages)]*len(pages),size=3000); B=100*(W@num)/(W@d); return f"{100*x[g].mean():+.2f} [{np.quantile(B,.025):+.2f},{np.quantile(B,.975):+.2f}]"
    print("  observed centred likeness two apart, all triples",boot(real,np.ones(len(T),bool)))
    for n,f in cls.items():
        s,n0=run(f); g=~np.isnan(s); print(f"  middle fixed as {n:13s}: share of triples usable {g.mean():.2f}  made by the middle word {boot(s,g)}   observed on the same triples {boot(real,g)}")
        if n in("whole word","first2+last2","first+last"): back=np.where(np.isnan(back)&(n0>=3),s,back)
    g=~np.isnan(back); print(f"  finest class with 3+ outside cases: usable {g.mean():.2f} made by middle {boot(back,g)}  observed {boot(real,g)}")
    # the most frequent middle words
    s,_=run(cls["whole word"]); k=np.array([t[4] for t in T])
    for w,c in collections.Counter(k).most_common(8): g=(k==w)&~np.isnan(s); print(f"     {w:8s} {c:4d} made {100*s[g].mean():+.2f} observed {100*real[g].mean():+.2f}")
