"""Own measures, questions 1 to 5, own shuffles. python cleancore/attack/meas.py > cleancore/attack/meas.txt"""
import sys,re,os; sys.path[:0]=["cleancore/attack"]
import numpy as np; from collections import defaultdict; from concurrent.futures import ProcessPoolExecutor; import build
def U(w):
    for a,b in(("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("iin","M"),("qo","Q"),("ch","C"),("sh","S"),("in","N")): w=w.replace(a,b)
    return w
def alike(V):
    n=len(V);E=np.eye(n,dtype=np.uint8);ix={w:i for i,w in enumerate(V)};H=defaultdict(list)
    for i,w in enumerate(V):
        for k in range(len(w)):
            H[w[:k]+"*"+w[k+1:]].append(i);j=ix.get(w[:k]+w[k+1:])
            if j is not None:E[i,j]=E[j,i]=1
    for v in H.values(): v=np.array(v);E[np.ix_(v,v)]=1
    return E
class T:
    def __init__(s,toks,al="L"):
        s.t=toks;s.w=np.array([(U(t["w"]) if al=="U" else t["w"]) if t["w"]!="?" else "?" for t in toks],object);s.ok=s.w!="?";s.core=s.ok&np.array([not t["why"] for t in toks])
        code=lambda f:np.unique([str(f(t)) for t in toks],return_inverse=True)[1]
        s.sh=code(lambda t:t["s"]);s.pg=code(lambda t:t["p"]);s.ln=code(lambda t:(t["p"],t["l"]));s.bl=code(lambda t:t["b"]);s.i=np.array([t["i"] for t in toks]);s.r=np.array([t.get("N",0)-1-t["i"] for t in toks]) if "N" in toks[0] else None
        if s.r is None: m=defaultdict(int);[m.__setitem__(l,max(m[l],i)) for l,i in zip(s.ln,s.i)];s.r=np.array([m[l]-i for l,i in zip(s.ln,s.i)])
        s.l=np.array([t["l"] for t in toks]);mx=defaultdict(int);[mx.__setitem__(p,max(mx[p],l)) for p,l in zip(s.pg,s.l)];s.h=np.array([min(9,int(10*l/(mx[p]+1))) for p,l in zip(s.pg,s.l)])
        V=sorted(set(s.w));s.id=np.array([V.index(x) if 0 else y for x,y in zip(s.w,(lambda d:[d[x] for x in s.w])({x:i for i,x in enumerate(V)}))]);s.V=V;s.E=alike(V)
        A={c:i for i,c in enumerate(sorted({c for w in V for c in w}))};s.K=len(A);s.e=np.array([A[w[-1]] for w in V]);s.b=np.array([A[w[0]] for w in V]);s.L=np.array([len(w) for w in V],float)
        c,h,q=("C","S","Q") if al=="U" else("ch","sh","q");f=lambda w:(lambda z:-1 if max(z.rfind(c),z.rfind(h))<0 else int(z.rfind(h)>z.rfind(c)))(re.sub("c[tkpf]h","#",w));s.bn=np.array([f(w) for w in V]);s.q=np.array([w.startswith(q) for w in V])
    def place(s): return np.minimum(s.i,3)*4+np.minimum(s.r,3)
def adj(t,m,d):
    a=np.arange(len(m)-d);k=m[a]&m[a+d]&(t.ln[a]==t.ln[a+d])
    for j in range(1,d):k&=m[a+j]
    return a[k]
def stats(t,m,v,P,w):
    """w: weight of each sheet (for redraws). -> dict of raw numbers"""
    o={};a=P[1];x,y=v[a],v[a+1];W=w[t.sh[a]];c=0;n=W.sum();mi=lo=r=0
    for b in range(t.bl.max()+1):
        k=t.bl[a]==b;wk=W[k]
        if wk.sum()<30: continue
        M=np.bincount(t.e[x[k]]*t.K+t.b[y[k]],wk,t.K**2).reshape(t.K,-1);N=M.sum();ex=np.outer(M.sum(1),M.sum(0))/N;z=M>0;mi+=(M[z]*np.log2(M[z]/ex[z])).sum()/n*1000
        B=t.bn[x[k]];q=t.q[y[k]];g=B>=0;f=np.bincount(B[g]*2+q[g],wk[g],4)+.5;lo+=np.log(f[3]*f[0]/f[1]/f[2])*N/n
        l1,l2=t.L[x[k]],t.L[y[k]];m1=(l1*wk).sum()/N;m2=(l2*wk).sum()/N;r+=(wk*(l1-m1)*(l2-m2)).sum()/np.sqrt((wk*(l1-m1)**2).sum()*(wk*(l2-m2)**2).sum())*N/n
    o["mi"]=mi;o["q"]=lo;o["len"]=r
    for d in range(1,6): a=P[d];o["a%d"%d]=(w[t.sh[a]]*(t.E[v[a],v[a+d]]>0)).sum()
    return o
def crowd(t,m,v,P,w): i,j=P;return (w[t.sh[i]]*((t.E[v[i],v[j]]>0)&(v[i]!=v[j]))).sum()
def pairs40(t,m,lo=1,hi=40):
    I=[]
    for d in range(lo,hi+1): a=np.arange(len(m)-d);a=a[m[a]&m[a+d]&(t.pg[a]==t.pg[a+d])];I.append((a,a+d))
    return np.concatenate([x for x,_ in I]),np.concatenate([x for _,x in I])
def shuffle(t,pos,g,r): v=t.id.copy();v[pos[np.lexsort((np.arange(len(pos)),g))]]=t.id[pos[np.lexsort((r.random(len(pos)),g))]];return v
REL=dict(mi=0,q=0,len=0)
def run(t,m,kind,R=199,seed=0,boot=100,q1=True):
    """kind: group inside which words trade places"""
    r=np.random.default_rng(seed);pos=np.where(m)[0];pl=t.place()
    g={"page":t.pg,"page+place":t.pg*100+pl,"line":t.ln,"page+place+end":t.pg*10000+pl*100+t.e[t.id],"page+height":t.pg*10+t.h}[kind][pos]
    P={d:adj(t,m,d) for d in range(1,6)};C=pairs40(t,m);one=np.ones(t.sh.max()+1);f=lambda v,w:{**stats(t,m,v,P,w),**({"crowd":crowd(t,m,v,C,w)} if q1 else {})}
    O=f(t.id,one);Z=[];keep=[]
    for k in range(R):
        v=shuffle(t,pos,g,r);Z.append(f(v,one));keep+= [v] if k<6 else []
    out={};eff=lambda k,o,mu:o-mu if k in REL else 100*(o/max(mu,1e-9)-1);B=defaultdict(list)
    for _ in range(boot):
        w=np.zeros(len(one))
        for b in range(t.bl.max()+1): s=np.unique(t.sh[t.bl==b]);w+=np.bincount(r.choice(s,len(s)),minlength=len(one))
        o=f(t.id,w);z=[f(v,w) for v in keep];[B[k].append(eff(k,o[k],np.mean([x[k] for x in z]))) for k in o]
    for k in O:
        z=np.array([x[k] for x in Z]);mu=z.mean();out[k]=(eff(k,O[k],mu),(1+(abs(z-mu)>=abs(O[k]-mu)-1e-9).sum())/(R+1),*(np.percentile(B[k],[2.5,97.5]) if boot else(0,0)),len(P[2]))
    return out
def masks(t):
    pl=t.i,t.r;top=np.array(["T" in x["why"] for x in t.t]);second=np.zeros(len(top),bool);tl={(x["p"],x["l"]) for x in t.t if "T" in x["why"]};second=np.array([(x["p"],x["l"]-1) in tl for x in t.t]);last=np.array([x["end"] for x in t.t]) if "end" in t.t[0] else second*False
    return dict(full=t.ok,core=t.core,strict=t.core&(t.i>=2)&(t.r>=2)&~second&~last,nocomma=t.core&~np.array([x.get("comma",False) for x in t.t]))
def job(a):
    rd,al,mk,kind=a;t=T(build.load(rd),al);return a,run(t,masks(t)[mk],kind,199,1,60)
if __name__=="__main__":
    J=[(rd,al,mk,k) for rd in("ZL","IT") for al in"LU" for mk in("full","core","strict") for k in("page","page+place","line","page+height","page+place+end") if rd=="ZL" or mk!="full" and k in("page","page+place")]+[("ZL",al,"nocomma","page+place") for al in "LU"]
    with ProcessPoolExecutor(6) as ex:
        for a,o in ex.map(job,J):
            print(*a,"| pairs two apart",o["mi"][4]);print("   "+" ; ".join(f"{k} {v[0]:+.3g} (p {v[1]:.3f}; {v[2]:+.3g}..{v[3]:+.3g})" for k,v in o.items()),flush=True)
