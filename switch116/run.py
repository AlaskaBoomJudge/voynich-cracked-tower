import sys; sys.path.insert(0,"order"); sys.path.append("order/attack"); from lib import *; from core import it2a
rng=np.random.default_rng(1)
def Z(): return {n:([l for l,_,_ in L],[b for _,b,_ in L]) for n,L in PG.items()}
def I2():
    P=defaultdict(lambda:([],[])); 
    for l in open("replication/IT2a-n.txt",encoding="latin-1"):
        m=re.match(r"<(f\w+)\.\d+\w*,(.)P\w>\s+(.*)",l)
        if not m: continue
        st="<%>" in m[3]; t=re.sub(r"<[-~]>",".",m[3]); t=re.sub(r"<.*?>","",t); t=re.sub(r"\[(.*?):.*?\]",r"\1",t); t=re.sub(r"@\d+;","*",t); t=re.sub(r"[{}'\s]","",t)
        for a,b in(("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): t=t.replace(a,b)
        w=[x for x in re.split(r"[.,]",t) if x]
        if w: P[m[1]][0].append(w); P[m[1]][1].append(st)
    return dict(P)
cnt=lambda w,s:sum(w.count(c) for c in s)
SG={"k/t":lambda w:(cnt(w,"kK"),cnt(w,"tT")),"aiin/ain":lambda w:(w.endswith("aiin"),w.endswith("ain")),"ar/al":lambda w:(w.endswith("ar"),w.endswith("al")),"or/ol":lambda w:(w.endswith("or"),w.endswith("ol")),"ch/sh":lambda w:(cnt(w,"C"),cnt(w,"S")),"edy/ey":lambda w:(w.endswith("edy"),w.endswith("ey") ),"q start":lambda w:(w[0]=="q",w[0]!="q"),"l start":lambda w:(w[0]=="l",w[0]!="l")}
tab=lambda L,f:np.array([[sum(int(f(w)[j]) for w in l) for j in(0,1)] for l in L],float)
def xl(a): return np.where(a>0,a*np.log(np.maximum(a,1e-9)),0)
def G(X,m=5):
    """X (...,lines,2) -> G for each cut after line m..n-m"""
    c=X.cumsum(-2)[...,m-1:X.shape[-2]-m,:]; t=X.sum(-2,keepdims=True); d=t-c
    h=lambda z:xl(z[...,0])+xl(z[...,1])-xl(z.sum(-1)); return 2*(h(c)+h(d)-h(t))
def perm(X,T,block=1):
    n=len(X); o=[]
    for _ in range(T):
        b=[np.arange(i,min(n,i+block)) for i in range(0,n,block)]; o.append(np.concatenate([b[i] for i in rng.permutation(len(b))]))
    return X[np.array(o)]
if __name__=="__main__":
  for rd,P in(("ZL",Z()),("IT2a",I2())):
    print("=====",rd); L,st=P["f116r"]; n=len(L); X=tab(L,SG["k/t"]); g=G(X); c=int(g.argmax())+5
    print("lines",n,"paragraph starts",[i+1 for i,b in enumerate(st) if b]); print("k,t above/below 30",X[:30].sum(0),X[30:].sum(0),"best cut after line",c,"G %.1f; at 30 G %.1f"%(g.max(),g[25]),"cuts within 3 of the max",[i+5 for i in np.where(g>g.max()-3)[0]])
    for b in(1,3,5): q=G(perm(X,10000,b)).max(-1); print("  blocks of",b,"p %.4f"%((1+(q>=g.max()).sum())/10001))
    s=[i for i,b in enumerate(st) if b]+[n]; blk=[np.arange(a,b) for a,b in zip(s,s[1:])]
    if s[0]==0:
        q=np.array([G(X[np.concatenate(p)]).max() for p in itertools.permutations(blk)]); print("  paragraphs",len(blk),"orders",len(q),"p %.4f"%np.mean(q>=g.max()-1e-9))
    for nm,f in SG.items():
        R=[]
        for pg,(Lp,_) in P.items():
            if len(Lp)<12: continue
            Y=tab(Lp,f); 
            if (Y.sum(0)<5).any(): continue
            v=G(Y); mx=v.max(); q=G(perm(Y,1000)).max(-1); R.append(((1+(q>=mx-1e-9).sum())/1001,-mx,pg,int(v.argmax())+5,len(Lp),(Y[:v.argmax()+5].sum(0).astype(int).tolist(),Y[v.argmax()+5:].sum(0).astype(int).tolist())))
        Rg=sorted(R,key=lambda r:r[1]); rk=[r[2] for r in Rg].index("f116r")+1 if any(r[2]=="f116r" for r in Rg) else None
        Y=tab(L,f); g3=G(Y)[25]; q3=G(perm(Y,5000))[:,25]
        print(f"{nm:9s} at 30/31: {Y[:30].sum(0).astype(int)} | {Y[30:].sum(0).astype(int)} G {g3:.1f} p {(1+(q3>=g3-1e-9).sum())/5001:.4f}; f116r rank by largest G {rk} of {len(R)}; pages with p<.05 {np.mean([r[0]<.05 for r in R]):.2f}; top",[(r[2],round(-r[1],1),"cut",r[3],r[5]) for r in Rg[:5]])
    # all letter pairs: likeness above v below
    def dist(Lp,c,mg):
        F=lambda M:feats([[re.sub("[kt]","k",re.sub("[KT]","K",w)) if mg else w for w in l] for l in M],"pairs"); a,b=F(Lp[:c]),F(Lp[c:]); ks=set(a)|set(b); A,B=sum(a.values()),sum(b.values()); return sum((math.sqrt(a[k]/A)-math.sqrt(b[k]/B))**2 for k in ks)
    for mg in(0,1):
        out=[]
        for pg,(Lp,_) in P.items():
            if len(Lp)<20 or sum(map(len,Lp))<200: continue
            c=30 if pg=="f116r" else None
            cs=range(8,len(Lp)-7,2); d=max((dist(Lp,c,mg),c) for c in cs); q=[]
            for _ in range(60): o=[Lp[i] for i in rng.permutation(len(Lp))]; q.append(max(dist(o,c,mg) for c in cs))
            out.append(((d[0]-np.mean(q))/np.std(q),pg,d[1]))
        out.sort(reverse=True); print("all letter pairs,","k=t" if mg else "as is","strongest inner change (z, page, cut)",[(round(float(z),1),p,c) for z,p,c in out[:8]],"f116r rank",[o[1] for o in out].index("f116r")+1,"of",len(out))
        d0=dist(L,30,mg); q=[dist([L[i] for i in rng.permutation(n)],30,mg) for _ in range(1000)]; print("   f116r at 30: z %.1f p %.4f"%((d0-np.mean(q))/np.std(q),(1+np.sum(np.array(q)>=d0))/1001))
        U={"UP":L[:30],"LOW":L[30:]}; U.update({p:Lp for p,(Lp,_) in P.items() if p!="f116r" and p in M and M[p].get("L")=="B" and sum(map(len,Lp))>=200}); ks=list(U)
        S=matrix([[[re.sub("[kt]","k",re.sub("[KT]","K",w)) if mg else w for w in l] for l in U[k]] for k in ks],"pairs"); 
        for i in(0,1): o=[j for j in np.argsort(-S[i]) if j!=i]; print("  ",ks[i],"nearest",[(ks[j],round(float(S[i,j]),2)) for j in o[:7]],"other half is place",o.index(1-i)+1,"of",len(o))
