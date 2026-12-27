"""Skeptic's own test. python a.py main|power|books"""
import re,json,sys,random,pickle; import numpy as np; from collections import Counter,defaultdict
SQ=(("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S"))
def sq(w):
    for a,b in SQ: w=w.replace(a,b)
    return w
S=[s for s in json.load(open("oneline/sheets.json",encoding="utf8")) if len(s["fol"])==2 and s["g"]!="B-other T"]
ng=Counter(s["H"]+s["g"] for s in S); S=[s for s in S if ng[s["H"]+s["g"]]>1]
PG={p:(s["H"]+" "+s["g"],s["k"],int(re.match(r"f(\d+)",p)[1])) for s in S for p in s["pages"]}
def load(which="ZL"):
    """tokens (word, leaf key, flags, page): T top line of a paragraph, E line edge, D next to a drawing, C touches an unsure space, A a sign with two readings, L title or centered text"""
    o=[];pg=None;new=True
    for l in open({"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}[which],encoding="utf8",errors="replace"):
        if m:=re.match(r"<(f\w+)>\s*<!",l): pg=m[1];new=True;continue
        m=re.match(r"<f\w+\.\w+,(.)P(.)>\s*(.*)",l)
        if not m or pg not in PG: continue
        s=m[3]; top="<%>" in s or m[1] in "@*" or new; new="<$>" in s; s=re.sub(r"<!.*?>","",s).replace("<->","|"); s=re.sub(r"<[^>]*>","",s); s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1#",s); s=re.sub(r"@\d+;?","?",s); s=re.sub(r"[{}']","",s)
        P=re.split(r"([.,|\s]+)",s.strip()); W=P[::2]; G=[""]+P[1::2]+[""]; G+=[""]*(len(W)+1-len(G))
        for i,w in enumerate(W):
            f=set(); f|={"T"} if top else set(); f|={"E"} if i in(0,len(W)-1) else set(); f|={"D"} if "|" in G[i]+G[i+1] else set(); f|={"C"} if "," in G[i]+G[i+1] else set(); f|={"A"} if "#" in w else set(); f|={"L"} if m[2]!="0" else set(); w=w.replace("#","")
            if re.fullmatch("[a-z]+",w): o.append((sq(w),PG[pg],f,pg))
    return o
class Y:
    def __init__(s,leaf):
        L=sorted(set(leaf)); s.L=L; ix={k:i for i,k in enumerate(L)}; s.leaf=np.array([ix[k] for k in leaf]); s.n=np.bincount(s.leaf,minlength=len(L)).astype(float); c=Counter(k[1] for i,k in enumerate(L) if s.n[i]>=40); s.G=[]; s.g=[]
        for g in sorted({k[0] for k in L}):
            I=[i for i,k in enumerate(L) if k[0]==g and c[k[1]]==2 and s.n[i]>=40]
            if len(I)>=4: s.G.append(np.array(I)); s.g.append(g)
        s.pos=[np.where(s.leaf==i)[0] for i in range(len(L))]
    def C(s,W,lo=2,hi=10):
        t=Counter(W); v={w:i for i,w in enumerate(w for w,c in t.items() if lo<=c<=hi)}; C=np.zeros((len(s.L),max(len(v),1)),np.float32); q=[(a,v[w]) for a,w in zip(s.leaf,W) if w in v]; a=np.array(q); np.add.at(C,(a[:,0],a[:,1]),1); return C,v
    def st(s,W,extra=False,**k):
        """rarefied sharing. returns ratio against group, ratio against own quire, number of (word, sheet) pairs shared, ratio per group"""
        C,v=s.C(W,**k); a=b=qa=qb=cnt=0; per=[]; M=[]
        for I in s.G:
            c=C[I]; N=s.n[I]; m=N.min(); p=1-np.where(c>0,np.prod([np.where(j<c,np.maximum(N[:,None]-m-j,0)/(N[:,None]-j),1) for j in range(10)],0),1); X=p@p.T; np.fill_diagonal(X,0); M.append(X); r=len(I); sh=np.array([s.L[i][1] for i in I]); qu=np.array([x[0] for x in sh]); iu=np.triu_indices(r,1); same=(sh[:,None]==sh)[iu]; sq_=(qu[:,None]==qu)[iu]; x=X[iu]; o=x[same].sum(); e=x[~same].mean()*same.sum(); a+=o;b+=e; per.append(o/max(e,1e-9)); B=(c>0)@(c>0).T.astype(int); cnt+=B[iu][same].sum()
            for z in set(qu):
                w=(qu[:,None]==z)[:,0]; w=(w[:,None]&w)[iu]
                if (w&~same).any(): qa+=x[w&same].sum(); qb+=x[w&~same].mean()*(w&same).sum()
        o=np.array([a/b,qa/max(qb,1e-9),cnt]+per); return (o,M,C) if extra else o
    def deal(s,M,r,quire,n=4000):
        """deal leaves to sheets inside the group, or only inside the quire"""
        z=[]
        for t in range(n+1):
            a=b=0
            for X,I in zip(M,s.G):
                sh=np.array([s.L[i][1] for i in I]); p=np.arange(len(I))
                if t: 
                    if quire:
                        for q in set(x[0] for x in sh): k=np.where([x[0]==q for x in sh])[0]; p[k]=r.permutation(k)
                    else: p=r.permutation(p)
                o=np.argsort(sh,kind="stable"); i,j=p[o[::2]],p[o[1::2]]; w=X[i,j].sum(); a+=w; m=len(I); b+=(X.sum()/2-w)/(m*(m-2)/2)*(m/2)
            z.append(a/b)
        z=np.array(z); return z[1:].mean(),(1+(z[1:]>=z[0]-1e-9).sum())/(n+1)
def halves(W,y,r,mode="mid"):
    """mid: rival b. any: cut at any place. fresh: like mid, but may not give back a rare word of the same leaf"""
    o=[None]*len(W); tot=Counter(W) if mode=="fresh" else 0
    for P in y.pos:
        w=[W[i] for i in P]; cut=[(len(x)+r.randrange(2))//2 if mode!="any" else r.randrange(len(x)+1) for x in w]; A=[x[:k] for x,k in zip(w,cut)]; B=[x[k:] for x,k in zip(w,cut)]; r.shuffle(B); N=[a+b for a,b in zip(A,B)]
        if mode=="fresh":
            bad={x for x in w if tot[x]<=10}
            for _ in range(60):
                q=[i for i,x in enumerate(N) if x in bad]
                if not q: break
                for i in q: j=r.randrange(len(B)); B[i],B[j]=B[j],B[i]; N[i]=A[i]+B[i]; N[j]=A[j]+B[j]
        for i,x in zip(P,N): o[i]=x or W[i]
    return o
def tables(W,y,k,wl,ws):
    """sign chain k signs back; weight of the leaf's own and its sheet partner's counts on top of the group"""
    C=[]
    for P in y.pos:
        c=defaultdict(Counter)
        for i in P:
            q="^"*k+W[i]+"$"
            for j in range(k,len(q)): c[q[j-k:j]][q[j]]+=1
        C.append(c)
    T=[]
    for i,l in enumerate(y.L):
        c=defaultdict(Counter)
        for j,m in enumerate(y.L):
            if m[0]!=l[0]: continue
            f=1+(wl if i==j else ws if m[1]==l[1] else 0)
            for x,d in C[j].items():
                for a,n in d.items(): c[x][a]+=f*n
        T.append({x:(list(d),np.cumsum(list(d.values())).tolist()) for x,d in c.items()})
    return T
def chain(W,y,r,T,k):
    o=[None]*len(W)
    for P,t in zip(y.pos,T):
        for i in P:
            x="^"*k
            while x[-1]!="$" and len(x)<20+k: a,c=t[x[-k:]]; x+=r.choices(a,cum_weights=c)[0]
            o[i]=x[k:].rstrip("$") or W[i]
    return o
def versions(which):
    A=load(which); f=lambda bad:[t for t in A if not t[2]&set(bad)]; V={"all":A,"no top lines":f("T"),"no line edges":f("E"),"no words by drawings":f("D"),"no unsure spaces or signs":f("CA"),"no titles":f("L"),"none of these":f("TEDCAL"),"3 signs or more":[t for t in A if len(t[0])>2]}; return V
def one(a):
    which,ver,mode,n=a; A=versions(which)[ver]; W=[t[0] for t in A]; y=Y([t[1] for t in A]); r=random.Random(str(a)); R=np.random.default_rng(5); o,M,_=y.st(W,True); d=dict(o=o,words=len(W),g=y.g)
    if mode=="deal": d["deal"]=y.deal(M,R,False); d["dealq"]=y.deal(M,R,True); return a,d
    if mode[0]=="c": k,wl,ws=map(int,mode[1:].split("_")); T=tables(W,y,k,wl,ws); f=lambda:chain(W,y,r,T,k)
    else: f=lambda:halves(W,y,r,mode)
    X=np.array([y.st(f()) for _ in range(n)]); d["X"]=X; return a,d
def show(a,d):
    o=d["o"]
    if "deal" in d: return f"{a[0]} {a[1]:27s}{d['words']:6d} words  real: group {o[0]:.2f} quire {o[1]:.2f} shared {o[2]:.0f} | dealt in group mean {d['deal'][0]:.2f} p {d['deal'][1]:.4f}; dealt only in quire mean {d['dealq'][0]:.2f} p {d['dealq'][1]:.4f} | "+" ".join(f"{g} {x:.2f}" for g,x in zip(d['g'],o[3:]))
    X=d["X"]; p=(1+(X>=o-1e-9).sum(0))/(len(X)+1); e=o[2]-X[:,2]; return f"{a[0]} {a[1]:27s}{a[2]:9s} real {o[0]:.2f} rival {X[:,0].mean():.2f} p {p[0]:.3f} | in quire {o[1]:.2f} rival {X[:,1].mean():.2f} p {p[1]:.3f} | word-sheet pairs {o[2]:.0f} rival {X[:,2].mean():.0f} (95% {np.quantile(X[:,2],.025):.0f}-{np.quantile(X[:,2],.975):.0f}) | p by group "+" ".join(f"{g} {x:.2f}" for g,x in zip(d['g'],p[3:]))
if __name__=="__main__":
    from concurrent.futures import ProcessPoolExecutor
    J=[(w,v,"deal",0) for w in("ZL","IT") for v in versions("ZL")]+[(w,v,"mid",400) for w in("ZL","IT") for v in versions("ZL")]+[(w,"all",m,400) for w in("ZL","IT") for m in("any","fresh")]+[(w,"all",m,150) for w in("ZL","IT") for m in("c2_0_0","c2_10_0","c2_10_10","c3_3_3","c3_10_10","c3_30_30","c4_10_10")]
    with ProcessPoolExecutor(4) as p:
        R=[]
        for a,d in p.map(one,J): print(show(a,d),flush=True); R.append((a,d))
    pickle.dump(R,open("sheetwords/attack/main.pkl","wb"))
