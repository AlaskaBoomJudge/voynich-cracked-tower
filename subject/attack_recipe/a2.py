"""Alternative choices on the real sections, and fakes aimed at the claim's weak points. Usage a2.py out reps"""
import os
os.environ["OPENBLAS_NUM_THREADS"]=os.environ["OMP_NUM_THREADS"]="1"
import sys,numpy as np
from collections import Counter,defaultdict
from voynich import *
from vload import PG,meta
from practice import swap,deal
def tab(h,l,kinds,key,sel=lambda q:q[1:-1]):
    D={}
    for n,L in PG:
        m=meta.get(n,{})
        if m.get("H")!=h or m.get("L")!=l or m.get("I") not in kinds: continue
        D.setdefault((m["I"],key(m)),[]).extend(w for q,t in L if not t for w in sel(q) if "?" not in w)
    return {k:v for k,v in sorted(D.items()) if len(v)>=60}
Q=lambda m:m["Q"]; SHt=lambda m:m["Q"]+m.get("B","?"); MIX=lambda m:m["Q"] if m["I"]=="H" or m["Q"]!="S" else SHt(m)
def sec(T,a,b): U=[(k,u) for k,u in T.items() if k[0]==a]; W=[(k,u) for k,u in T.items() if k[0]==b]; return [u for _,u in U+W],[0]*len(U)+[1]*len(W)
A=lambda key=MIX,**k:sec(tab("1","A","HP",key,**k),"H","P"); B=lambda key=SHt,**k:sec(tab("2","B","HB",key,**k),"H","B")
flt=lambda Uy,f:([[w for w in u if f(w)] for u in Uy[0]],Uy[1]); mp=lambda Uy,f:([[f(w) for w in u] for u in Uy[0]],Uy[1])
ends=lambda q:[q[0],q[-1]] if len(q)>1 else []
def ed1(a,b):
    if a==b or abs(len(a)-len(b))>1: return False
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))==1
    if len(a)>len(b): a,b=b,a
    return any(b[:i]+b[i+1:]==a for i in range(len(b)))
def reweight(U,y,ev,rng):
    o=[]
    for u,s in zip(U,y): p=np.exp((1 if s else -1)*np.array([ev(w) for w in u])/2); o.append([u[i] for i in rng.choice(len(u),len(u),p=p/p.sum())])
    return o
def fam(U,y,rng,k,z):
    """subject words that come with their near-twins (one sign apart: inflected or variant forms)"""
    C=Counter(w for u in U for w in u); N=sum(C.values()); K=[w for w,n in C.items() if 5<=n<=.012*N and len(w)>=4]; K=[K[i] for i in rng.permutation(len(K))[:2*k]]; ev={}
    for i,w in enumerate(K):
        for v in C:
            if v==w or ed1(v,w): ev.setdefault(v,z if i%2 else -z)
    return reweight(U,y,lambda w:ev.get(w,0),rng)
def fitted(U,y):
    X,F,V,_=prepare(U); y=np.array(y); P=X/X.sum(1)[:,None]; g=(P[y==1].mean(0)-P[y==0].mean(0))*X.sum()/4; D=X.sum(0)/4
    return dict(zip(V,F@np.linalg.solve((F*D[:,None]).T@F+np.eye(F.shape[1])/.15**2,F.T@g)))
def selfnull(U,y,c,rng,mult):
    """take the fitted recipe shift OUT of the real sheets, deal them anew, put it back in: same recipe shift, no section-own words"""
    e=fitted(U,y); U=[cap(u,c,rng) for u in U]; V=reweight(U,y,lambda w:-e[w],rng); V=[V[i] for i in rng.permutation(len(V))]; return reweight(V,y,lambda w:mult*e[w],rng)
def job(a):
    n,c,rep=a; rng=np.random.default_rng([rep,len(n),c]); K,d=(200,6) if rep==0 and n[0]=="R" else (99,2)
    try:
        U,y=MK[n](rng); o,z,p=run(U,y,c,rng,K=K,draws=d); return n,c,rep,o,p,label(o,p),(y.count(0) if isinstance(y,list) else int((np.array(y)==0).sum()),len(y))
    except Exception as e: return n,c,rep,None,None,repr(e)[:80],0
g1=lambda r:(deal("s1",r),[0]*9+[1]*3); g2=lambda r:(deal("s2",r),[0]*5+[1]*5)
lo=lambda f,z:(lambda Uy,r:(reweight(Uy[0],Uy[1],lambda w:z*f(w),r),Uy[1]))
HO=lambda:(lambda T:([T["H","O"+s] for s in "0123456789" if ("H","O"+s) in T],0))(tab("1","A","H",SHt))
MK={"R1 as claimed":lambda r:A(),"R1 jars as whole quires":lambda r:A(Q),"R1 plants as single sheets":lambda r:A(SHt),"R1 no words in q-,a-":lambda r:flt(A(),lambda w:w[0] not in "qa"),"R1 line ends only":lambda r:A(Q,sel=ends),"R1 with line ends":lambda r:A(sel=lambda q:q),"R1 all e runs as one e":lambda r:mp(A(),lambda w:re.sub("e+","e",w)),"R1 e removed":lambda r:flt(mp(A(),lambda w:w.replace("e","")),len),
 "R2 as claimed":lambda r:B(),"R2 no words in q-,a-":lambda r:flt(B(),lambda w:w[0] not in "qa"),"R2 leading q cut":lambda r:flt(mp(B(),lambda w:w.lstrip("q")),len),"R2 leading qo cut":lambda r:flt(mp(B(),lambda w:re.sub("^qo","",w)),len),"R2 line ends only":lambda r:B(sel=ends),"R2 with line ends":lambda r:B(sel=lambda q:q),"R2 words in q- only":lambda r:flt(B(),lambda w:w[0]=="q"),
 "F2 only q- odds x3.2":lambda r:lo(lambda w:w[0]=="q",1.17)(g2(r),r),"F2 only q- x3.2, a- /4.6":lambda r:lo(lambda w:(w[0]=="q")*1.17-(w[0]=="a")*1.53,1)(g2(r),r),"F1 only words with e x4":lambda r:lo(lambda w:"e" in w,1.4)(g1(r),r)}
for g,G0 in(("1",g1),("2",g2)):
    for k,z in((6,2.),(12,2.),(12,3.6)): MK[f"F{g} {k}+{k} subject families, strength {z}"]=lambda r,k=k,z=z,G0=G0:(lambda Uy:(fam(Uy[0],Uy[1],r,k,z),Uy[1]))(G0(r))
for m in(1.,1.4):
    MK[f"F1 real shift only x{m}"]=lambda r,m=m:(lambda Uy:(selfnull(*Uy,500,r,m),Uy[1]))(A()); MK[f"F2 real shift only x{m}"]=lambda r,m=m:(lambda Uy:(selfnull(*Uy,340,r,m),Uy[1]))(B())
import re
if __name__=="__main__":
    from multiprocessing import Pool
    J=[]
    for n in MK:
        c=500 if n[1]=="1" else 340
        if n=="R1 plants as single sheets": c=200
        if "ends only" in n: c=100
        J+=[(n,c,i) for i in range(1 if n[0]=="R" else int(sys.argv[1]))]
    T=defaultdict(list)
    with Pool(8) as P:
        for n,c,rep,o,p,l,k in P.imap_unordered(job,J): T[n].append((o,p,l,k))
    for n in MK:
        v=T[n]; o=[x[0] for x in v if x[0] is not None]
        if n[0]=="R": x=v[0]; print(f"{n:38s}",x[3],x[2],*( [(1000*x[0]).round(),x[1].round(3)] if o else [])); continue
        o=np.array(o)*1000; print(f"{n:38s}",dict(Counter(x[2] for x in v)),"mean",o.mean(0).round(),"WORD 10/50/90",np.percentile(o[:,1],[10,50,90]).round(),flush=True)
