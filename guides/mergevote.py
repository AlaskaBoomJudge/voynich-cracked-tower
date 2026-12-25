from voyvote import *
from voymerge import ctx,fitconc,evidence,apply,ed1
from voymerge2 import like_
def anygreedy(s,mn=12,stop=8.):
    """combine words that keep the same company, whatever their spelling"""
    c=collections.Counter(w for _,x in s for w in x); names=[w for w,v in c.most_common() if v>=mn]; M=ctx(s,names).copy(); bg,cc=fitconc(M); n=len(names); E=np.full((n,n),-1e9)
    for a in range(n-1): E[a,a+1:]=evidence(M,[a]*(n-a-1),range(a+1,n),bg,cc)
    g={i:[i] for i in range(n)}; ME=[]
    while True:
        a,b=np.unravel_index(np.argmax(E),E.shape); a,b=int(a),int(b); e=E[a,b]
        if e<stop: break
        ME.append((names[a],names[b],round(float(e),1))); M[a]+=M[b]; g[a]+=g.pop(b); E[b,:]=-1e9; E[:,b]=-1e9; o=[x for x in g if x!=a]; v=evidence(M,[a]*len(o),o,bg,cc)
        for x,q in zip(o,v): E[min(a,x),max(a,x)]=q
    return names,[v for v in g.values() if len(v)>1],ME
def byspell(s): n,g,ME,_=greedy(s); return join(s,n,g),n,g,ME
def bycompany(s): n,g,ME=anygreedy(s); return join(s,n,g),n,g,ME
def randlike(s,n,g,seed=2): return join(s,n,like_(n,g,random.Random(seed)))
def synonyms(s,top=300,seed=5):
    r=random.Random(seed); c=collections.Counter(w for _,x in s for w in x); v={w:f"zz{i}" for i,(w,_) in enumerate(c.most_common(top))}; return [(i,[v[w] if w in v and r.random()<.5 else w for w in x]) for i,x in s],v
def voted(h,GS,AG,GLS,p,sd=1,n0=30):
    T=S(h,130); tot=[collections.Counter() for _ in T.names]
    for g in GLS:
        R=full(T,GS[g],p,seed=sd,islands=8,n0=n0)
        for a,b in zip(tot,votes(T,GS[g],R,AG[g])): a.update(b)
    base=collections.Counter()
    for c in tot: base.update(c)
    pl_=[max(c,key=lambda g:(c[g],g)) if c else None for c in tot]; ev=[max(c,key=lambda g:c[g]/(base[g]+1)**.5) if c else None for c in tot]; return T.names,pl_,ev
def mark(clean,h,names,pred,L):
    A0=[w for _,x in clean for w in x]; H=[w for _,x in h for w in x]; assert len(A0)==len(H); top=[w for w,_ in collections.Counter(A0).most_common(100) if w in L]; ti={w:i for i,w in enumerate(top)}; ui={w:i for i,w in enumerate(names)}; A=np.zeros((len(top),len(names)+1))
    for a,b in zip(A0,H):
        if a in ti: A[ti[a],ui.get(b,-1)]+=1
    A/=A.sum(1,keepdims=True); C=np.zeros_like(A); 
    for u,g in enumerate(pred): C[:,u]=[g in L[w] for w in top]
    f=lambda q:(A[:,:-1]*C[:,q]).sum(1).mean(); n=len(names); v=f(np.arange(n)); r=np.random.default_rng(0); z=[f(np.concatenate([r.permutation(np.arange(k,min(k+15,n))) for k in range(0,n,15)])) for _ in range(1000)]
    return f"{100*v:.0f}% (luck {100*np.mean(z):.0f}, 99th {100*np.quantile(z,.99):.0f}), {len(top)} words"
def both(s,GS,AG,p):
    A,B=halves(hide(s),500); a,b=groups_of(A,GS,AG,p,1),groups_of(B,GS,AG,p,2); W=[w for w in list(a)[:110] if w in b and a[w] and b[w]]; top=lambda c:max(c,key=c.get); f=lambda q:(np.mean([top(a[W[i]])==top(b[W[q[i]]]) for i in range(len(W))]),np.mean([cosd(a[W[i]],b[W[q[i]]]) for i in range(len(W))])); v=f(range(len(W))); r=np.random.default_rng(0); z=np.array([f(np.concatenate([r.permutation(np.arange(k,min(k+12,len(W)))) for k in range(0,len(W),12)])) for _ in range(300)])
    return f"{len(W)} words: same group in both halves {100*v[0]:.0f}% (luck {100*z[:,0].mean():.0f}, 99th {100*np.quantile(z[:,0],.99):.0f}) | likeness of votes {v[1]:.2f} (luck {z[:,1].mean():.2f}, z {(v[1]-z[:,1].mean())/z[:,1].std():+.1f})"
def show(n,g,ME): return f"{len(ME)} joins: "+"; ".join(" ".join(n[x] for x in sorted(q)) for q in sorted(g,key=min)[:14])
if __name__=="__main__":
    ALLG=["Latin","English","Spanish","Hungarian","Finnish","Italian","German"]; GS={l:S(old(l),220) for l in ALLG}; AG={l:autogroups(l) for l in ALLG}
    with Pool(int(sys.argv[1])) as p:
        if sys.argv[2]=="proof":
            for l in("German","Italian"):
                s=cut(books(bible(l),lambda b:b in NT),21700); d,_1=misspell(s); y,_2=synonyms(s); m1=byspell(d); m2=bycompany(d); m3=bycompany(y); m4=bycompany(s); G_=["Latin","English","Spanish","Finnish"]
                def tr(v,ME): q={frozenset(x) for x in v.items()}; h=sum(frozenset((a,b)) in q for a,b,_ in ME); return f"{h} true pairs, {len(ME)-h} other"
                print(f"\nhidden {l}, guides {G_}\n  misspelled by spelling: {tr(_1,m1[3])}, {show(*m1[1:])}\n  misspelled by company: {tr(_1,m2[3])}, {show(*m2[1:])}\n  made-up words by company: {tr(_2,m3[3])}\n  clean by company: {show(*m4[1:])}",flush=True)
                for nm,t in(("clean",s),("misspelled",d),("misspelled, combined by spelling",m1[0]),("misspelled, combined by company",m2[0]),("misspelled, random words combined",randlike(d,m1[1],m1[2])),("made-up second words",y),("made-up, combined by company",m3[0]),("clean, combined by company",m4[0])):
                    h=hide(t); n,a,b=voted(h,GS,AG,G_,p); print(f"  {nm:36s} evened {mark(s,h,n,b,LAB[l])} | plain {mark(s,h,n,a,LAB[l])}",flush=True)
        else:
            Z,I=vtext("ZL","23"),vtext("IT","23"); D=misspell(gospel("Spanish",21700))[0]; X=[("Spanish, misspelled",D),("Voynich ZL 23",Z),("Voynich IT 23",I)]+[(f"seam book {i}",vtext("ZL","23",i)) for i in(1,2,3)]+[("self-copying 1",made("data__controls__selfcitation__selfcite_seed1.txt",20000))]
            for how,f in(("company",bycompany),("spelling",byspell)):
                for nm,s in X:
                    if how=="spelling" and nm in("Voynich ZL 23","seam book 1"): continue
                    t,n,g,ME=f(s); print(f"{nm}, by {how}: {both(t,GS,AG,p)}\n      {show(n,g,ME)}",flush=True)
