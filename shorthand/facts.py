"""The 21 facts, measured on a sample: list of lines (words, paragraph-top flag, paragraph-end flag), 5,000 words."""
import sys,importlib.util
from collections import Counter,defaultdict
import numpy as np
sys.path[:0]=["pixels","shorthand"]
sp=importlib.util.spec_from_file_location("inflib","middles/inflection/lib.py"); inf=importlib.util.module_from_spec(sp); sp.loader.exec_module(inf)
NAMES=["next-sign entropy","signs locked to place","word length","length spread","kinds of word","used once","ten commonest","lookalike neighbours","identical neighbours","start x end pairs used","start-end tie","rare near common","join tie","word pairs repeat","pairs repeat, join held","pairs two apart","ending families","odd line starts","odd line ends","word drift","sign drift"]
def H(c): c=c[c>0]; p=c/c.sum(); return -(p*np.log2(p)).sum()
def mi(a,b):
    a=np.unique(a,return_inverse=True)[1]; b=np.unique(b,return_inverse=True)[1]; nb=b.max()+1; return H(np.bincount(a))+H(np.bincount(b))-H(np.bincount(a*nb+b))
def near1(K):
    """kinds one sign apart (change, add or drop)"""
    ix={w:i for i,w in enumerate(K)}; N=np.zeros((len(K),)*2,bool); B=defaultdict(list)
    for w,i in ix.items():
        for j in range(len(w)):
            B[w[:j]+"\0"+w[j+1:]].append(i); d=ix.get(w[:j]+w[j+1:])
            if d is not None and d!=i: N[i,d]=N[d,i]=True
    for g in B.values():
        if len(g)>1: g=np.array(g); N[np.ix_(g,g)]=True
    np.fill_diagonal(N,False); return N
def facts(L,seed=0,reps=60,fam=True):
    rng=np.random.default_rng(seed); W=[w for l in L for w in l[0]]; n=len(W); C=Counter(W); K=list(C); ix={w:i for i,w in enumerate(K)}; w=np.array([ix[x] for x in W]); o={}
    # signs
    t=" ".join(W)[:12000]; s=np.unique(np.array(list(t)),return_inverse=True)[1]; m=s.max()+1; o[1]=H(np.bincount(s[:-1]*m+s[1:]))-H(np.bincount(s[:-1]))
    g=[(c,0 if i==0 else 2 if i==len(x)-1 else 1) for x in W if len(x)>1 for i,c in enumerate(x)]; o[2]=mi(np.array([a for a,_ in g]),np.array([b for _,b in g]))
    ln=np.array([len(x) for x in W]); o[3]=ln.mean(); o[4]=ln.std(); o[5]=len(K); o[6]=sum(c==1 for c in C.values())/len(K); o[7]=sum(c for _,c in C.most_common(10))/n
    # places
    line=np.repeat(np.arange(len(L)),[len(l[0]) for l in L]); first=np.r_[True,line[1:]!=line[:-1]]; last=np.r_[line[1:]!=line[:-1],True]; edge=np.where(first,0,np.where(last,1,2)); blk=np.minimum(np.arange(n)//250,n//250-1)
    fs=np.unique(np.array([x[0] for x in W]),return_inverse=True)[1]; ls=np.unique(np.array([x[-1] for x in W]),return_inverse=True)[1]
    p1=np.where(line[1:]==line[:-1])[0]; p2=np.where(line[2:]==line[:-2])[0]; NK=near1(K); k=len(K)
    st1=blk*3+edge; F=fs*(ls.max()+1)+ls; st2=((np.arange(n)//1000)*3+edge)*(F.max()+1)+F
    def shuf(st):
        a=np.lexsort((rng.random(n),st)); b=np.argsort(st,kind="stable"); q=np.empty(n,int); q[b]=a; return q
    rep=lambda a,b:(lambda c:(c*(c-1)/2).sum())(np.unique(a*k+b,return_counts=True)[1])
    obs=[NK[w[p1],w[p1+1]].sum(),(w[p1]==w[p1+1]).sum(),mi(ls[p1],fs[p1+1]),rep(w[p1],w[p1+1]),rep(w[p2],w[p2+2])]; S=[];T=[]
    for _ in range(reps):
        q=shuf(st1); x=w[q]; S.append([NK[x[p1],x[p1+1]].sum(),(x[p1]==x[p1+1]).sum(),mi(ls[q][p1],fs[q][p1+1]),rep(x[p1],x[p1+1]),rep(x[p2],x[p2+2])]); x=w[shuf(st2)]; T.append(rep(x[p1],x[p1+1]))
    S=np.mean(S,0); r=lambda a,b:float(np.log2((a+1)/(b+1)))
    o[8]=r(obs[0],S[0]); o[9]=r(obs[1],S[1]); o[13]=obs[2]-S[2]; o[14]=r(obs[3],S[3]); o[16]=r(obs[4],S[4])
    u=np.unique(st2,return_inverse=True)[1]; mn=np.full(u.max()+1,k); mx=np.zeros(u.max()+1,int); np.minimum.at(mn,u,w); np.maximum.at(mx,u,w); mov=(mn!=mx)[u].mean(); o[15]=r(obs[3],np.mean(T)) if mov>=.3 else np.nan
    # starts and ends inside words
    G=[x for x in W if len(x)>1]; a=Counter(x[0] for x in G); b=Counter(x[-1] for x in G)
    def cover(c):
        q=0; z=[]
        for s_,v in c.most_common(): z.append(s_); q+=v; 
        z=[];q=0
        for s_,v in c.most_common():
            z.append(s_); q+=v
            if q>=.9*len(G): break
        return z
    A,B=cover(a),cover(b); E={(x[0],x[-1]) for x in G}; o[10]=sum((i,j) in E for i in A for j in B)/(len(A)*len(B))
    X=[x for x in K if len(x)>1]; a=np.array([x[0] for x in X]); b=np.array([x[-1] for x in X]); o[11]=mi(a,b)-np.mean([mi(a,rng.permutation(b)) for _ in range(30)])
    cnt=np.array([C[x] for x in K]); one=cnt==1; o[12]=(NK[one][:,cnt>=5].any(1)).mean() if one.any() else np.nan
    if fam:
        bl=[]; cur=[]; c=0
        for l in L:
            if not l[1]: cur.append(l[0]); c+=len(l[0])
            if c>=500: bl.append(("b%d"%len(bl),"x","x",cur)); cur=[];c=0
        if cur: bl.append(("b%d"%len(bl),"x","x",cur))
        try: o[17]=float(inf.testB(inf.Tok(bl,"blunt"),sims=60,seed=seed)["score"])
        except Exception: o[17]=np.nan
    else: o[17]=np.nan
    # line edges, top lines and one-word lines out
    top=np.repeat([bool(l[1]) for l in L],[len(l[0]) for l in L]); lng=np.repeat([len(l[0])>=3 for l in L],[len(l[0]) for l in L]); ok=~top&lng; mid=~first&~last&ok
    def odd(v,e):
        e=e&ok; x=np.r_[v[e],v[mid]]; m=v.max()+1; ne=e.sum()
        d=lambda y:np.abs(np.bincount(y[:ne],minlength=m)/ne-np.bincount(y[ne:],minlength=m)/(len(y)-ne)).sum()/2
        return d(x)-np.mean([d(rng.permutation(x)) for _ in range(40)])
    o[18]=odd(fs,first); o[19]=odd(ls,last)
    cw={ix[x]:i for i,(x,_) in enumerate(C.most_common(40))}; v=np.array([cw.get(i,40) for i in w]); o[20]=mi(v,blk)-np.mean([mi(rng.permutation(v),blk) for _ in range(40)]); o[21]=mi(F,blk)-np.mean([mi(rng.permutation(F),blk) for _ in range(40)])
    return np.array([o[i] for i in range(1,22)],float),mov
