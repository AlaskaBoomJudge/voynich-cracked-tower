import sys,os,re,collections,random
for _v in("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"): os.environ[_v]="1"
import numpy as np
HE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(HE,"..",x) for x in("alphabets","units","fillers","spellings","assumptions","oddwords","lists")]
from fill import *
from alph import core
def halves_map(words,line,page,rng,mn=20,feat=400,dim=60,shuffle=False):
    types,w=np.unique(np.array(words,dtype=object).astype(str),return_inverse=True); w=w.copy()
    if shuffle:
        for p in np.unique(page): i=np.flatnonzero(page==p); w[i]=w[rng.permutation(i)]
    c=np.bincount(w); T_=np.flatnonzero(c>=mn); idx={t:i for i,t in enumerate(T_)}; F=np.argsort(-c)[:feat]; fi=np.full(len(c),-1); fi[F]=np.arange(len(F)); nF=len(F)
    half=np.zeros(len(w),int)
    for t in T_: i=np.flatnonzero(w==t); half[rng.permutation(i)[:len(i)//2]]=1
    M=np.zeros((2*len(T_),3*nF)); n=len(w)
    for d in(-3,-2,-1,1,2,3):
        a=np.arange(max(0,-d),min(n,n-d)); b=a+d; ok=line[a]==line[b]; a,b=a[ok],b[ok]; f=fi[w[b]]; r=np.array([idx.get(x,-1) for x in w[a]]); ok=(f>=0)&(r>=0); a,f,r=a[ok],f[ok],r[ok]
        np.add.at(M,(2*r+half[a],2*nF+f),1)
        if abs(d)==1: np.add.at(M,(2*r+half[a],(0 if d<0 else nF)+f),1)
    for k in range(3):
        X=M[:,k*nF:(k+1)*nF]; s=X.sum(); e=X.sum(1,keepdims=True)@X.sum(0,keepdims=True)/max(s,1); M[:,k*nF:(k+1)*nF]=np.log1p(X)-np.log1p(e)
    U,S,_=np.linalg.svd(M,full_matrices=False); E=U[:,:dim]*S[:dim]; E/=np.linalg.norm(E,axis=1,keepdims=True)+1e-9; return types[T_],c[T_],E
def analyse(words,line,page,parse,seed=1,reps=6,shuffle=False):
    """parse(word)-> tuple of units"""
    rng=np.random.default_rng(seed); top=[]; P=collections.defaultdict(list); selfs=[];oth=[]
    for _ in range(reps):
        ty,c,E=halves_map(words,line,page,rng,shuffle=shuffle); K=len(ty); A,B=E[::2],E[1::2]; S=(A@B.T); S=(S+S.T)/2; top.append((( A@B.T).argmax(1)==np.arange(K)).mean()); lc=np.log2(c); u=[parse(t) for t in ty]
        so=np.diag(S); pred_o=[]; X=[];Y=[]
        iu=np.triu_indices(K,1); mean=(lc[iu[0]]+lc[iu[1]])/2; co=np.polyfit(mean,S[iu],1); cs=np.polyfit(lc,so,1); selfs.append(so.mean()); oth.append(S[iu].mean())
        by=collections.defaultdict(list)
        for i in range(K):
            for j in range(len(u[i])): by[len(u[i]),j,u[i][:j]+u[i][j+1:]].append(i)
        for (L,j,_),v in by.items():
            for a in range(len(v)):
                for b in range(a+1,len(v)):
                    x,y=v[a],v[b]; m=(lc[x]+lc[y])/2; o=np.polyval(co,m); s=np.polyval(cs,m); k=tuple(sorted((u[x][j],u[y][j]))); P[k,ty[x],ty[y]].append((S[x,y]-o,s-o))
    return dict(K=K,top=float(np.mean(top)),self=float(np.mean(selfs)),other=float(np.mean(oth)),pairs={k:tuple(np.mean(v,0)) for k,v in P.items()})
def score_(v): v=np.array(v); return float(v[:,0].sum()/max(1e-9,v[:,1].sum()))
def show(name,r,s,special=None):
    allp=list(r["pairs"].values()); print(f"{name}: words {r['K']}, own half found {100*r['top']:.0f}% (page-shuffled {100*s['top']:.0f}%, guessing {100/r['K']:.1f}%), closeness self {r['self']:.2f} other {r['other']:.2f}; one-sign pairs {len(allp)} score {score_(allp):+.2f} (shuffled {score_(list(s['pairs'].values())):+.2f})",flush=True)
    g=collections.defaultdict(list); gs=collections.defaultdict(list)
    for (k,_,_),v in r["pairs"].items(): g[k].append(v)
    for (k,_,_),v in s["pairs"].items(): gs[k].append(v)
    if special: a=g.get(tuple(sorted(special)),[]); print("    planted swap:",len(a),"pairs, score",round(score_(a),2) if a else None,"| other swaps",round(score_([v for k,q in g.items() if k!=tuple(sorted(special)) for v in q]),2))
    else: print("   ",", ".join(f"{a}/{b} {score_(v):+.2f} (n {len(v)}, sh {score_(gs[a,b]) if gs.get((a,b)) else 0:+.2f})" for (a,b),v in sorted(g.items(),key=lambda t:-len(t[1]))[:14] if len(v)>=3))
def lang(a):
    n,N,kind=a; w=controls.words(LF[n])[:N]; r=random.Random(3); L=[x for x,_ in collections.Counter("".join(w)).most_common(12)]; x=r.choice(L[:8]) if kind else None
    if kind=="free": w=["".join("#" if c==x and r.random()<.4 else c for c in q) for q in w]
    if kind=="page": w=["".join("#" if c==x and r.random()<(.75 if (i//225)%2 else .15) else c for c in q) for i,q in enumerate(w)]
    i=np.arange(len(w)); z=(w,i//9,i//225,tuple); return f"{n} {len(w)} {kind or 'as is'} {x or ''}",analyse(*z),analyse(*z,shuffle=True),(x,"#") if kind else None
def voyj(a):
    e,h=a; f={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}[e]; W=[];L=[];P=[]; o=0
    for q in h:
        t=voy(f,q); W+=t.words; L+=[int(x)+o for x in t.piece]; P+=[q+str(x) for x in t.page]; o=max(L)+10
    _,p=np.unique(P,return_inverse=True); z=(W,np.array(L),p,lambda w:tuple(u if u!="p" else s for u,s in core(w))); return f"{e} scribes {h} {len(W)}",analyse(*z),analyse(*z,shuffle=True),None
LF={"Pliny":"data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess","Italian":"data__voynich-units__italian__26166.txt","German":"lm_german.txt"}
def run_(a): return lang(a[1:]) if a[0]=="L" else voyj(a[1:])
if __name__=="__main__":
    J=[("L",n,N,k) for N in(30000,10500) for n in LF for k in("","free","page")] if sys.argv[1]=="proof" else [("V",e,h) for e in("ZL","IT") for h in("1","2","3","23")]
    with Pool(3) as p:
        for r in p.imap(run_,J): show(*r)
