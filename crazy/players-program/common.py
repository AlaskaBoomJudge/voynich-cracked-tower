import re,os,sys,numpy as np
from collections import Counter,defaultdict
ROOT=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
def voy(f,hands,comma=True):
    """list of (sheet, paragraph, segments); line = list of segments; word None = unread"""
    out=[];h=None;sh=None;par=0
    for l in open(os.path.join(ROOT,f),encoding="utf8",errors="replace"):
        if m:=re.match(r"<(f\w+)>\s*<!(.*)>",l):
            g=lambda k:(re.search(r"\$%s=(\S)"%k,m[2]) or [0,"0"])[1]
            h=g("H"); sh=g("Q")+g("B"); par+=1; continue
        m=re.match(r"<f\w+\.\w+,(.)P(.)>\s*(.*)",l)
        if not m or h not in hands: continue
        s=m[3]
        if "<%>" in s or m[1] in "*": par+=1
        end="<$>" in s
        s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s); segs=[]
        for q in s.split("<->"):
            q=re.sub(r"<[^>]*>|[{}']","",q)
            if not comma: q=q.replace(",","")
            w=[None if ("?" in x or "@" in x) else x.replace("ch","C").replace("sh","S") for x in re.split(r"[.,\s]+",q) if x]
            if w: segs.append(w)
        if segs: out.append((sh,par,segs))
        if end: par+=1
    return out
def plain(path,perpar=8,persheet=40,maxw=21700):
    L=[re.findall(r"[^\W\d_]+",l.lower()) for l in open(os.path.join(ROOT,path),encoding="utf8",errors="replace")]
    L=[l for l in L if l]; o=[];n=0
    if np.median([len(l) for l in L])>14:      # prose without lines: cut in eights
        w=[x for l in L for x in l]; L=[w[i:i+8] for i in range(0,len(w),8)]
    for i,l in enumerate(L):
        o.append((i//persheet,i//perpar,[l])); n+=len(l)
        if n>maxw: break
    return o
class Text:
    def __init__(s,lines):
        W=[];s.line=[];s.seg=[];s.par=[];s.sheet=[];s.pos=[];s.n=[];k=0;sk={}
        for li,(sh,p,segs) in enumerate(lines):
            N=sum(map(len,segs));q=0
            for g in segs:
                for x in g: W.append(x);s.line.append(li);s.seg.append(k);s.par.append(p);s.sheet.append(sk.setdefault(sh,len(sk)));s.pos.append(q);s.n.append(N);q+=1
                k+=1
        s.V=[None]+sorted({x for x in W if x}); ix={x:i for i,x in enumerate(s.V)}
        s.w0=np.array([ix[x] for x in W])
        for a in("line","seg","par","sheet","pos","n"): setattr(s,a,np.array(getattr(s,a)))
        # sheets must be contiguous for speed: order stays, so give index lists instead
        s.N=len(W); V=s.V
        A=sorted({c for x in V if x for c in(x[0],x[-1])}); a={c:i+1 for i,c in enumerate(A)}; s.nA=len(A)+1
        s.F=np.array([0]+[a[x[0]] for x in V[1:]]); s.L=np.array([0]+[a[x[-1]] for x in V[1:]])
        nb=[set() for _ in V]; d=defaultdict(set)
        for i,x in enumerate(V):
            if x:
                for j in range(len(x)): d[x[:j]+"*"+x[j+1:]].add(i)
                for j in range(len(x)+1): d[x[:j]+"*"+x[j:]].add(i)
        s.near=np.zeros((len(V),len(V)),np.int8)
        for v in d.values():
            v=list(v)
            if len(v)>1: s.near[np.ix_(v,v)]=1
        np.fill_diagonal(s.near,2); s.near[0]=0; s.near[:,0]=0
        b=s.seg[1:]!=s.seg[:-1]
        s.hasP=np.r_[False,~b]; s.hasN=np.r_[~b,False]
        s.first=~s.hasP; s.last=~s.hasN
        s.inner=s.hasP&s.hasN&(s.w0>0)
        s.pc=np.zeros(s.N,int); s.pc[1:][s.first[:-1]]=1; s.pc[:-1][s.last[1:]&(s.pc[:-1]==0)]=2
        s.pc[~s.inner]=0
        s.li=np.arange(s.N)[s.hasN]   # left members of joins
        s.T=dict(LF=np.zeros((s.nA,)*2),FF=np.zeros((s.nA,)*2),LL=np.zeros((s.nA,)*2),S=np.zeros(3),PF=np.zeros((s.nA,3)),PL=np.zeros((s.nA,3)))
    def E(s,a,b):
        T=s.T;F,L=s.F,s.L
        return T["LF"][L[a],F[b]]+T["FF"][F[a],F[b]]+T["LL"][L[a],L[b]]+T["S"][s.near[a,b]]
    def count(s,w):
        a=w[s.li];b=w[s.li+1];k=(a>0)&(b>0);a=a[k];b=b[k];n=s.nA;F,L=s.F,s.L
        q=lambda x,y,m:np.bincount(x*m+y,minlength=n*m).reshape(n,m).astype(float)
        i=np.where(s.inner)[0]
        return dict(LF=q(L[a],F[b],n),FF=q(F[a],F[b],n),LL=q(L[a],L[b],n),S=np.bincount(s.near[a,b],minlength=3).astype(float),PF=q(F[w[i]],s.pc[i],3),PL=q(L[w[i]],s.pc[i],3))
    def sweep(s,w,group,rng,steps):
        """swap words between places of the same group (-1 = fixed), Metropolis on neighbour habits"""
        act=group>=0;N=s.N;T=s.T
        for _ in range(steps):
            r=rng.random(N);r[~act]=9.
            ok=act&(r<np.r_[9.,r[:-1]])&(r<np.r_[r[1:],9.])
            i=np.where(ok)[0]; i=i[np.lexsort((rng.random(len(i)),group[i]))]; g=group[i]
            c=np.zeros(len(i),int) ; st=np.r_[True,g[1:]!=g[:-1]]; start=np.maximum.accumulate(np.where(st,np.arange(len(i)),0)); c=(np.arange(len(i))-start)%2
            k=np.where((c[:-1]==0)&(g[:-1]==g[1:]))[0]; x=i[k];y=i[k+1]
            def loc(p,v):
                pr=np.where(s.hasP[p],w[np.maximum(p-1,0)],0);nx=np.where(s.hasN[p],w[np.minimum(p+1,N-1)],0)
                return s.E(pr,v)*(pr>0)*(v>0)+s.E(v,nx)*(nx>0)*(v>0)+T["PF"][s.F[v],s.pc[p]]+T["PL"][s.L[v],s.pc[p]]
            d=loc(x,w[y])+loc(y,w[x])-loc(x,w[x])-loc(y,w[y])
            t=np.log(rng.random(len(x)))<d; x=x[t];y=y[t]
            w[x],w[y]=w[y],w[x].copy()
        return w
    def fit(s,rng,it=60):
        O=s.count(s.w0); g=np.where(s.inner,s.line*1,-1); g=np.where(s.inner,s.seg,-1); s.gline=g
        w=s.sweep(s.w0.copy(),g,rng,60); av=None;ex=None;m=0
        for t in range(it):
            C=None
            for _ in range(3):
                s.sweep(w,g,rng,5); c=s.count(w); C=c if C is None else {k:C[k]+c[k] for k in c}
            lr=.6 if t<it//2 else .2
            for k in O:
                s.T[k]=s.T[k]+lr*np.log((O[k]+3)/(C[k]/3+3))
            if t>=it//2:
                m+=1; av={k:v.copy() for k,v in s.T.items()} if av is None else {k:av[k]+s.T[k] for k in av}
        s.T={k:v/m for k,v in av.items()}
        E=None
        for _ in range(20):
            s.sweep(w,g,rng,8); c=s.count(w); E=c if E is None else {k:E[k]+c[k] for k in c}
        s.fitcheck={k:(float(np.abs(O[k]-E[k]/20).sum()/max(1,O[k].sum()))) for k in O}
        return w
