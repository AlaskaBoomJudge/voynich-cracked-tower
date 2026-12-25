import sys,os,re,random
from collections import defaultdict
import numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
import load
LS=(7,9,12);Pw=np.random.default_rng(99).integers(1,2**62,64,dtype=np.int64)|1
def enc(P,runs,code):
    a=[];pg=[]
    for i,p in enumerate(P):
        s="".join(w for l in p["lines"] for w in l)
        if runs: s=re.sub(r"(e|i)\1+",r"\1",s)
        a+=[code[c] for c in s]+[0]*12;pg+=[i]*(len(s)+12)
    return np.array(a,np.int16),np.array(pg)
def iso(x,pg,L,rep=3):
    """pairs on one page: same repeat pattern, at least rep repeats, every sign changed; returns pages of the pairs and places"""
    W=np.lib.stride_tricks.sliding_window_view(x,L);W=W[:];n=len(W)
    o=np.argsort(x,kind="stable");d=np.full(len(x),99,np.int64);g=np.diff(o);e=x[o[1:]]==x[o[:-1]];d[o[1:][e]]=np.minimum(g[e],99)
    prev=np.lib.stride_tricks.sliding_window_view(d,L);c=np.zeros(n,np.int8);ar=np.arange(L)      # distance back to the same sign inside the stretch
    for b in range(1,L): c+=d[b:b+n]<=b
    bad=np.concatenate([[0],np.cumsum((x==0)|(x==63))]);ok=(c>=rep)&(bad[L:]==bad[:-L]);ix=np.flatnonzero(ok)
    q=prev[ix];h=(np.where(q<=ar,q,0)*Pw[:L]).sum(1)+pg[ix]*Pw[40];o=np.argsort(h,kind="stable");h=h[o];ix=ix[o]
    I=[];J=[];alive=np.arange(len(h));k=1
    while True:                                       # partners k apart in the sorted list
        alive=alive[alive+k<len(h)];alive=alive[h[alive]==h[alive+k]]
        if not len(alive): break
        a=ix[alive];b=ix[alive+k];g=(np.abs(a-b)>=L)&(W[a]!=W[b]).all(1);I.append(a[g]);J.append(b[g]);k+=1
    if not I: return np.zeros(0,int),np.zeros(0,int)
    return np.concatenate(I),np.concatenate(J)
def codes(P):
    from collections import Counter
    c=Counter(ch for p in P for l in p["lines"] for w in l for ch in w);k=[a for a,_ in c.most_common(62) if a!="?"]
    d=defaultdict(lambda:63);d.update({a:i+1 for i,a in enumerate(k)});return d
def score(P,code,sheets=None):
    o=[];per=[]
    for runs in(0,1):
        x,pg=enc(P,runs,code)
        for L in LS:
            I,J=iso(x,pg,L);o.append(len(I))
            if sheets is not None: per.append(np.bincount(sheets[pg[I]] if len(I) else np.zeros(0,int),minlength=sheets.max()+1))
    return (np.array(o,float),np.array(per)) if sheets is not None else np.array(o,float)
NM=[f"{a}, {L} signs" for a in("all signs","runs as one") for L in LS]
def run(P,B=200,seed=1,detail=False):
    code=codes(P);s=sorted({p["sheet"] for p in P});sh=np.array([s.index(p["sheet"]) for p in P]);ob,per=score(P,code,sh);Z=[];MX=[];R={}
    for near in(0,5):
        r=random.Random(seed+near);X=np.zeros((B,6));S=0
        for t in range(B):
            X[t],q=score(load.swapped(P,r,near),code,sh);S=S+q/B
        X=np.sqrt(X);m,sd=X.mean(0),X.std(0)+.05;Z.append((np.sqrt(ob)-m)/sd);MX.append(((X-m)/sd).max(1));R[near]=(ob/np.maximum((X**2).mean(0),.5),S)
    z=np.minimum(*Z);i=int(z.argmax());p=max((1+(m>=z[i]).sum())/(B+1) for m in MX)
    o=dict(z=float(z[i]),p=float(p),where=NM[i],seen=int(ob[i]),ratio=float(R[0][0][i]))
    if detail:
        o["all"]=[(NM[j],int(ob[j]),round(float(R[0][0][j]),3),round(float(R[5][0][j]),3),round(float(Z[0][j]),2),round(float(Z[1][j]),2)) for j in range(6)]
        d=per[i]-R[0][1][i];o["sheets"]=float((d>0).mean())
    return o
