from run import *
from collections import Counter,defaultdict
import glob
rng=np.random.default_rng(5)
V="latin_verse/"
def codes(x): d={}; return np.array([d.setdefault(a,len(d)) for a in x]),len(d)
def mi(a,na,b,nb):
    n=len(a); T=np.bincount(a*nb+b,minlength=na*nb).reshape(na,nb)/n; p=T.sum(1,keepdims=True)*T.sum(0,keepdims=True); m=T>0; return (T[m]*np.log2(T[m]/p[m])).sum()
def shuf(groups,n):
    k=rng.random(n)+groups; return np.argsort(k,kind="stable")
# A
def rhyme(P,K=300,two=False):
    ends=[l[0][-1] for p in P for l in p]; g=np.repeat(np.arange(len(P)),[len(p) for p in P]); n=len(ends); o=[]
    if two: ends=[e+("1" if rng.random()<.5 else "") for e in ends]; F=[lambda e:e[-1] if e[-1]!="1" else e[-2:],lambda e:e[-2:] if e[-1]!="1" else e[-3:]]
    else: F=[lambda e:e[-1],lambda e:e[-2:]]
    C=[codes([f(e) for e in ends]) for f in F]; idx=[np.flatnonzero(g[:-d]==g[d:]) for d in(1,2,3,4)]
    sc=lambda q:np.array([mi(c[q][i],k,c[q][i+d],k) for c,k in C for d,i in zip((1,2,3,4),idx)])
    t=sc(np.arange(n)); N=np.array([sc(shuf(g,n)) for _ in range(K)]); z=(t-N.mean(0))/N.std(0); zz=((N-N.mean(0))/N.std(0)).max(1); return (z.max()-zz.mean())/zz.std(),int(z.argmax())
def inner(P,K=60):
    w=[x[-2:] for p in P for l in p for x in l[0]]; c,k=codes(w); n=len(c); g=np.arange(n)//60; D=range(1,16); sc=lambda q:np.array([mi(c[q][:-d],k,c[q][d:],k) for d in D]); t=sc(np.arange(n)); N=np.array([sc(shuf(g,n)) for _ in range(K)]); z=(t-N.mean(0))/N.std(0); return z
# B
def groups(P):
    p=[(a[-1],b[0]) for q in P for l in q for a,b in zip(l[0],l[0][1:])]; ca=Counter(x for x,_ in p); cb=Counter(y for _,y in p); A=[x for x,c in ca.items() if c>40]; B_=[x for x,c in cb.items() if c>40]; T=np.zeros((len(A),len(B_)))
    for (x,y),v in Counter(p).items():
        if x in A and y in B_: T[A.index(x),B_.index(y)]=v
    def m(T): T=T/T.sum(); q=T.sum(1,keepdims=True)*T.sum(0,keepdims=True); i=T>0; return (T[i]*np.log2(T[i]/q[i])).sum()
    full=m(T); best=(0,)
    for s in range(40):
        a=rng.integers(0,2,len(A)); b=rng.integers(0,2,len(B_)); f=lambda a,b:m(np.array([[T[np.ix_(a==i,b==j)].sum() for j in(0,1)] for i in(0,1)])+1e-9); v=f(a,b); go=True
        while go:
            go=False
            for z in(a,b):
                for i in range(len(z)):
                    z[i]^=1; u=f(a,b)
                    if u>v+1e-12: v=u; go=True
                    else: z[i]^=1
        if v>best[0]: best=(v,a.copy(),b.copy())
    v,a,b=best; S=np.array([[T[np.ix_(a==i,b==j)].sum() for j in(0,1)] for i in(0,1)]); return v/full,["".join(x for x,k in zip(A,a) if k==i) for i in(0,1)],["".join(x for x,k in zip(B_,b) if k==i) for i in(0,1)],S/S.sum(1,keepdims=True)
# C
def key(P,K=300):
    L=[];g=0;G=[]
    for p in P:
        run=[]
        for l in p+[None]:
            if l is None or l[1]:
                for i in range(0,len(run),4):
                    if len(run[i:i+4])>1: L+=run[i:i+4]; G+=[g]*len(run[i:i+4]); g+=1
                run=[]
            elif len(l[0])>4: run.append(l[0])
    G=np.array(G); f,nf=codes([l[0][0] for l in L]); w,nw=codes([x[0]+x[-1] for l in L for x in l[2:]]); own=np.repeat(np.arange(len(L)),[len(l)-2 for l in L]); prev=own-1; ok=(prev>=0)&(G[np.maximum(prev,0)]==G[own])
    s=lambda q:(mi(f[q][own],nf,w,nw),mi(f[q][prev[ok]],nf,w[ok],nw)); t=np.array(s(np.arange(len(L)))); N=np.array([s(shuf(G,len(L))) for _ in range(K)]); return (t-N.mean(0))/N.std(0),len(L)
def plant(P,src,st):
    """src = join-only look-alike words; pour into P's lines; first sign picks a table of word replacements"""
    kinds=[w for w,_ in Counter(src).most_common()]; tab=[]
    for k in range(5):
        m={}
        for i in range(0,len(kinds),40): b=kinds[i:i+40]; m.update(zip(b,[b[j] for j in rng.permutation(len(b))]))
        tab.append(m)
    o=[];i=int(rng.integers(0,len(src)//3))
    for p in P:
        q=[]
        for l in p:
            w=[src[(i+j)%len(src)] for j in range(len(l[0]))]; i+=len(w); w[0]=l[0][0]; k=ord(w[0][0])%5
            if not l[1]: w=w[:2]+[tab[k][x] if rng.random()<st else x for x in w[2:]]
            q.append((w,)+l[1:])
        o.append(q)
    return o
# D
def column(cols,K=300):
    w=[x for c in cols for x in c]; g=np.repeat(np.arange(len(cols)),[len(c) for c in cols]); i=np.flatnonzero(g[:-1]==g[1:]); c,k=codes(w); e,ne=codes([x[-1] for x in w]); b,nb=codes([x[0] for x in w])
    def s(q): a=c[q]; v=a[i].astype(np.int64)*k+a[i+1]; u=np.unique(v[a[i]!=a[i+1]],return_counts=True)[1]; return (u*(u-1)//2).sum(),mi(e[q][i],ne,b[q][i+1],nb)
    t=np.array(s(np.arange(len(w)))); N=np.array([s(shuf(g,len(w))) for _ in range(K)]); return (t-N.mean(0))/N.std(0)
def hide(cols,txt,vw,letters=False):
    n=sum(map(len,cols)); u=[a for x in txt for a in x][:n] if letters else txt[:n]; k=[x for x,_ in Counter(u).most_common()]; m=dict(zip(k,vw)); i=0;o=[]
    for c in cols: o.append([m.get(x,x) for x in u[i:i+len(c)]]); i+=len(c)
    return [c for c in o if c]
