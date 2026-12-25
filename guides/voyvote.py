from manyvote import *
from voymerge2 import greedy,join,misspell
from voyrun import vtext,made
from loose import split
GL=["Latin","Italian","German","English","Hungarian"]
def merged(s): n,g,_,_2=greedy(s); return join(s,n,g)
def groups_of(h,GS,AG,p,sd):
    T=S(h,130); tot=[collections.Counter() for _ in T.names]
    for g in GL:
        R=full(T,GS[g],p,seed=sd,islands=8,n0=25)
        for a,b in zip(tot,votes(T,GS[g],R,AG[g])): a.update(b)
    base=collections.Counter()
    for c in tot: base.update(c)
    return {w:({g:v/(base[g]+1)**.5 for g,v in c.items()}) for w,c in zip(T.names,tot)}
def cosd(a,b): k=set(a)|set(b); x=np.array([a.get(i,0) for i in k]); y=np.array([b.get(i,0) for i in k]); return x@y/(np.linalg.norm(x)*np.linalg.norm(y)+1e-12)
if __name__=="__main__":
    GS={l:S(old(l),220) for l in GL}; AG={l:autogroups(l) for l in GL}; Z=vtext("ZL","23"); B1=vtext("ZL","23",1)
    TX_=[("Spanish gospels",gospel("Spanish",21700)),("Turkish gospels",gospel("Turkish",21700)),("Korean gospels",gospel("Korean",21700)),("Columella (Latin)",cut(P("columella*.tess"),21700)),("Turkish, shuffled",shuf(gospel("Turkish",21700))),("Columella, 2 spellings",split(cut(P("columella*.tess"),21700),300,2)),("Voynich ZL 23",Z),("Voynich IT 23",vtext("IT","23")),("Voynich ZL 23, merged",merged(Z)),("seam book 1",B1),("seam book 2",vtext("ZL","23",2)),("seam book 1, merged",merged(B1)),("self-copying 1",made("data__controls__selfcitation__selfcite_seed1.txt",20000))]
    with Pool(int(sys.argv[1])) as p:
        for nm,s in TX_:
            A,B=halves(hide(s),500); a,b=groups_of(A,GS,AG,p,1),groups_of(B,GS,AG,p,2); W=[w for w in list(a)[:110] if w in b and a[w] and b[w]]; top=lambda c:max(c,key=c.get); f=lambda q:(np.mean([top(a[W[i]])==top(b[W[q[i]]]) for i in range(len(W))]),np.mean([cosd(a[W[i]],b[W[q[i]]]) for i in range(len(W))])); v=f(range(len(W))); r=np.random.default_rng(0); z=np.array([f(np.concatenate([r.permutation(np.arange(k,min(k+12,len(W)))) for k in range(0,len(W),12)])) for _ in range(300)]); print(f"{nm:26s} {len(W)} words: same group in both halves {100*v[0]:.0f}% (luck {100*z[:,0].mean():.0f}, 99th {100*np.quantile(z[:,0],.99):.0f}) | likeness of votes {v[1]:.2f} (luck {z[:,1].mean():.2f}, z {(v[1]-z[:,1].mean())/z[:,1].std():+.1f})",flush=True)
