"""own parser and own scores; shares no code with ../common.py"""
import re,os,numpy as np
from collections import Counter,defaultdict
R=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..",".."))
def load(f,hands,comma="space"):
    """list of dict(sheet,par,page,loc,words); comma: 'space','join','unread'"""
    o=[];hd=None;par=0
    for l in open(os.path.join(R,f),encoding="utf8",errors="replace"):
        l=l.rstrip("\n")
        if l.startswith("<f") and "<!" in l and "." not in l.split(">")[0]:
            v=dict(re.findall(r"\$(\w)=(\S)",l)); pg=l[1:l.index(">")]; hd=v.get("H");sh=v.get("Q","?")+v.get("B","?");par+=1;continue
        m=re.match(r"<(f\w+\.\w+),(.)(..)>\s*(.*)",l)
        if not m or m[3][0]!="P" or hd not in hands: continue
        s=m[4]
        if m[2]=="*" or "<%>" in s: par+=1
        s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s); s=s.replace("<->","."); s=re.sub(r"<[^>]*>","",s); s=re.sub(r"[{}']","",s)
        if comma=="join": s=s.replace(",","")
        if comma=="space": s=s.replace(",",".")
        w=[None if re.search(r"[?@]",x) else x.replace("ch","C").replace("sh","S") for x in re.split(r"[.\s]+",s) if x]
        if comma=="unread": pass
        if w: o.append(dict(sheet=sh,par=par,page=pg,loc=m[1],w=w))
        if "<$>" in m[4]: par+=1
    return o
def vecs(L,keep=40):
    """whitened word features"""
    c=Counter(x for l in L for x in l["w"] if x); V=sorted(c); n=np.array([c[x] for x in V],float); p=n/n.sum(); D=defaultdict(list)
    for i,x in enumerate(V):
        for k in {"a"+x[:1],"b"+x[:2],"c"+x[-1:],"d"+x[-2:],"w"+x,"l%d"%min(8,len(x))}|{"h"+q for q in x}: D[k].append(i)
    M=[]
    for v in D.values():
        s=p[v].sum()
        if .008<s<.95: a=np.zeros(len(V));a[v]=1;M.append(a-s)
    X=np.array(M).T; e,U=np.linalg.eigh((X*p[:,None]).T@X); o=np.argsort(-e)[:keep]; X=X@U[:,o]/np.sqrt(e[o])
    return {x:X[i] for i,x in enumerate(V)},keep
def twoplayers(L,K=4999,seed=1):
    """null: whole-line flip of the odd/even label. Nothing in the text moves, so every habit stays exactly."""
    X,F=vecs(L); sk={}; N=len(L); v=np.zeros((N,F)); sh=np.array([sk.setdefault(l["sheet"],len(sk)) for l in L]); run=np.zeros(N,int); par=np.array([l["par"] for l in L]);t=0
    for i,l in enumerate(L):
        if i==0 or par[i]!=par[i-1]: t=0
        run[i]=t%2; t+=len(l["w"]); n=len(l["w"]); ps=[q for q in range(2,n-2) if l["w"][q]]
        if len(ps)>=2:
            Y=np.array([X[l["w"][q]] for q in ps]); s=np.array([1-2*(q%2) for q in ps],float); v[i]=((s-s.mean())[:,None]*Y).sum(0)
    S=len(sk); rng=np.random.default_rng(seed); eps=rng.choice([-1.,1.],(K+1,N)); eps[0]=1
    G=np.zeros((K+1,S,F))
    for q in range(S): G[:,q]=eps[:,sh==q]@v[sh==q]
    r=(G.sum(1)**2).sum(1)-(G**2).sum((1,2))
    # carry-on: neighbouring lines of a paragraph, running count; direction learnt on half the sheets
    j=np.where((par[1:]==par[:-1]))[0]; j2=np.where((par[2:]==par[:-2]))[0]
    I=np.r_[j,j2];J=np.r_[j+1,j2+2]; sg=(1-2*((run[I]+run[J])%2)).astype(float)
    sp=np.array([rng.permutation(S)<S//2 for _ in range(20)]); KC=min(K,999); c=np.zeros(KC+1)
    for k in range(KC+1):
        u=sg*eps[k,I]*eps[k,J]; M=np.zeros((S,F,F))
        for q in range(S):
            z=sh[I]==q; M[q]=(v[I[z]]*u[z,None]).T@v[J[z]]
        M=(M+M.transpose(0,2,1))/2; T=M.sum(0); A=np.einsum("ks,sab->kab",sp.astype(float),M); B=T-A; o=0
        for P,Q in((A,B),(B,A)):
            e,U=np.linalg.eigh(P); a=U[:,:,-1]; o+=np.einsum("ka,kab,kb->k",a,Q,a).mean()
        c[k]=o
    f=lambda x:((x[0]-x[1:].mean())/x[1:].std(),(x>=x[0]).mean())
    return f(r),f(c)
def plant(L,A,B,own=1.,lapse=.1,restart=True,seed=0):
    r=np.random.default_rng(seed);t=0;pp=None;o=[]
    for l in L:
        if restart or l["par"]!=pp: t=0
        pp=l["par"];w=[]
        for _ in l["w"]:
            s=t if r.random()<.5+own/2 else 1-t; S=(A,B)[s]; w.append(S[r.integers(len(S))])
            if r.random()>=lapse: t=1-t
        o.append(dict(l,w=w))
    return o
def flat(L): return [x for l in L for x in l["w"] if x]
Z,I="data/raw/zl/ZL3b-n.txt","replication/IT2a-n.txt"
