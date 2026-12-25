"""own rewrite of the link test. One text -> for N 30,50,100: linkN, linkP, and PAIR (which common word follows which common word),
against swaps inside (first sign, last sign, place in line, drift block). drift block = quarter ('q') or page ('p'); drop=True leaves line-first and line-last words out of the pairs"""
import os;os.environ["OMP_NUM_THREADS"]="1"
import sys,json,pickle;sys.path.insert(0,"subject/skeleton")
from base import *
SH=json.load(open("subject/skeleton/shapes.json"))
def stats(P,r,K=100,block="q",e=1,Ns=(30,50,100),drop=False):
    W=[];pg=[];pl=[];nx=[]
    for a,p in enumerate(P):
        for l in p:
            n=len(l[0])
            for j,w in enumerate(l[0]): W.append(w);pg.append(a);pl.append((0 if j==0 else 2 if j==n-1 else 1)+3*bool(l[1]));nx.append(j<n-1 and not(drop and (j==0 or j==n-2)))
    n=len(W);C=Counter(W);rk={w:i for i,(w,_) in enumerate(sorted(C.items(),key=lambda x:(-x[1],x[0])))};t=np.array([rk[w] for w in W])
    ids={};g=np.array([ids.setdefault((W[i][:e],W[i][-e:],pl[i],i*4//n if block=="q" else pg[i]),len(ids)) for i in range(n)]);so=np.argsort(g,kind="stable");a=np.where(nx)[0]
    def M(u): return [np.bincount(np.minimum(u[a],N)*(N+1)+np.minimum(u[a+1],N),minlength=(N+1)**2).reshape(N+1,N+1) for N in Ns]
    O=M(t);S=[np.zeros((K,N+1,N+1),np.float32) for N in Ns]
    for k in range(K):
        u=t.copy();u[so]=t[np.lexsort((r.random(n),g))]
        for s,m in zip(S,M(u)): s[k]=m
    o={}
    for N,X,s in zip(Ns,O,S):
        for nm,ob,q in(("N",X[:N,N],s[:,:N,N]),("P",X[N,:N],s[:,N,:N])):
            z=(ob-q.mean(0))/np.maximum(q.std(0),.5);o[f"link{nm}{N}"]=np.mean(z**2);o[f"z{nm}{N}"]=z
        E_=s.mean(0)[:N,:N];D=(X[:N,:N]-E_)**2/np.maximum(E_,.5);o[f"PAIR{N}"]=D.mean();o[f"_pair{N}"]=(X[:N,:N],E_)
    o["_top"]=sorted(rk,key=rk.get)[:100];return o
FK={"copyhard":lambda P,r:copychange(P,r,.85,.15),"seam":seam,"page4":lambda P,r:seam(P,r,.4),"page8":lambda P,r:seam(P,r,.8)}
KEY=[f"{q}{N}" for N in(30,50,100) for q in("linkN","linkP","PAIR")]
