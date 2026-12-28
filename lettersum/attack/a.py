"""Skeptic's own code. a.py check N : (1) own planted keys in the line's first word, through the ORIGINAL fit check; (2) table-free link check on the same planted texts
a.py link : table-free link check on the book, key forms A B C.   No picked words are read or printed."""
import sys,json,time,re,numpy as np
from collections import Counter
sys.path[:0]=["lettersum","oneword","cleancore"]
import importlib.util as u; q=u.spec_from_file_location("ls","lettersum/run.py"); X=u.module_from_spec(q); sys.modules["ls"]=X; q.loader.exec_module(X)
def load(ver): return json.load(open(f"oneword/cache/text_zz_{ver}.json",encoding="utf8"))
def ids(v): return np.unique(np.array([str(x) for x in v]),return_inverse=True)[1]
def dum(v): return (np.asarray(v)[:,None]==np.unique(v)[None]).astype(float)
class Link:
    """is the number of words in a line predictable from the letters of its key word, beyond page, place in paragraph, word length and drawings?
    ridge on letter counts, first sign, last sign; learned on 4/5 of the sheets, scored on the rest; null: key words swapped inside page and length class"""
    def __init__(s,L,key,drop_draw=False,seed=0):
        # key: line -> key word or None
        m=0; M=[]; pos=[]; P=[x["p"] for x in L]; pf=0; 
        for i,x in enumerate(L):
            if i==0 or P[i-1]!=P[i]: pf=i
            m=0 if (x["top"] or pf==i) else m+1; M.append(m); pos.append(i-pf)
        nx=np.r_[[x["end"] for x in L][1:],True]; D=np.array([any("D" in y for y in x["why"]) for x in L]); n=np.array([len(x["w"]) for x in L])
        ok=[i for i,x in enumerate(L) if not x["end"] and n[i]>1 and key[i] and not(drop_draw and D[i])]; s.i=i=np.array(ok); s.n=n[i]
        s.pg=ids([P[k] for k in i]); s.b=ids([L[k]["b"] for k in i]); sh=ids([L[k]["s"] for k in i]); s.place=np.minimum(np.array(M)[i],4); s.D=D[i]; s.nx=nx[i]; s.pp=np.minimum(np.array(pos)[i],5)
        s.fold=np.random.default_rng(seed).permutation(sh.max()+1)[sh]%5; s.set([key[k] for k in i])
    def set(s,W):
        s.W=np.array(W,object); s.len=np.array([min(len(w),9) for w in W]); c=Counter("".join(W)); sg=[a for a,k in c.items() if k>=25]; f=Counter(w[0] for w in W); l=Counter(w[-1] for w in W)
        F=[[w.count(a) for a in sg]+[w[0]==a for a,k in f.items() if k>=25]+[w[-1]==a for a,k in l.items() if k>=25] for w in W]; s.F=np.array(F,float); s.F=(s.F-s.F.mean(0))/(s.F.std(0)+1e-9)
        C=np.hstack([dum(s.pg),dum(s.b*10+s.place),dum(s.pp),dum(s.b*10+s.len),s.D[:,None],s.nx[:,None]]); U,S,_=np.linalg.svd(C,full_matrices=False); s.Q=U[:,S>1e-8*S[0]]; s.y=s.res(s.n.astype(float))
        s.g=ids(zip(s.pg,s.place==0,np.digitize(s.len,(3,5,6))))
    def res(s,y): return y-s.Q@(s.Q.T@y)
    def score(s,F):
        A=s.res(F); p=np.zeros(len(s.y))
        for k in range(5):
            t=s.fold!=k; B=A[t]; p[~t]=A[~t]@np.linalg.solve(B.T@B+150*np.eye(B.shape[1]),B.T@s.y[t])
        return float(np.corrcoef(p,s.y)[0,1])
    def test(s,n,rng):
        o=[s.score(s.F)]+[s.score(s.F[X.permg(s.g,rng)]) for _ in range(n)]; a=np.array(o[1:]); return o[0],(o[0]-a.mean())/a.std(),((a>=o[0]).sum()+1)/(n+1),a
    def partial(s,v): r=s.res(np.asarray(v,float)); return float(np.corrcoef(r,s.y)[0,1])
def firstkey(L): return [x["w"][0] if "U" not in x["why"][0] else None for x in L]
def table(s,kind,lo,hi,rng,W,n):
    sg=s.sg; own=s.F[0]
    for _ in range(50000):
        if kind==0: t=rng.integers(2,rng.integers(5,13),len(sg)+1)
        elif kind==1: t=np.zeros(len(sg),int); t[rng.choice(18,int(rng.integers(3,6)),False)]=rng.integers(1,9,1)[0] if rng.random()<.2 else 1; k=np.where(t)[0]; t[k]=rng.integers(1,9,len(k))
        else: t=np.where(rng.random(len(sg))<.6,rng.poisson(rng.uniform(.8,2.5),len(sg)),0); t=np.minimum(t,9)
        S=X.sums(own,W,kind,t); over=(S>n).mean(); h=np.bincount(S)/len(S)
        if lo<=over<=hi and h.max()<.55 and (h[2:]>.03).sum()>=3 and h[0]<(.55 if kind==1 else .1): return t,over
    return None,None
def plant(s,kind,mode,fill,rng):
    """key words drawn afresh for every line. mode loose/small/tiny: any first word of the page whose sum fits (the weakest possible link); even: the writer first picks a place anywhere in the line, then a word with that sum"""
    F=s.F[0]; row=np.where(F["own"]>=0)[0]; r=F["own"][row]; n=np.empty(len(F["K"]),int); pg=n.copy(); b=n.copy(); tp=n.copy(); n[r]=s.n[row]; pg[r]=s.pg[row]; b[r]=s.b[row]; tp[r]=s.top[row]
    band=dict(tiny=(.002,.01),small=(.01,.05),loose=(.08,.25),even=(.03,.25))[mode]; t,over=table(s,kind,*band,rng,np.arange(len(n)),n)
    if t is None: return None
    S=X.sums(F,np.arange(len(n)),kind,t); ok=lambda c,y:c[(S[c]<=n[y])&((S[c]>1)|((S[c]==0)&(kind==1)))]; k=np.zeros(len(n),int); pool={}
    for y in range(len(n)):
        A=pool.setdefault((0,pg[y],tp[y]),np.where((pg==pg[y])&(tp==tp[y]))[0]); B=pool.setdefault((1,b[y],tp[y]),np.where((b==b[y])&(tp==tp[y]))[0])
        if rng.random()<fill: k[y]=rng.choice(A); continue
        if mode=="even":
            v=rng.integers(2,max(n[y],2)+1); c=B[S[B]==v]
            while not len(c) and v>1: v-=1; c=B[S[B]==v]
        else: c=ok(A,y)
        if not len(c): c=ok(B,y)
        k[y]=rng.choice(c if len(c) else A)
    return k,t,S,over
def job(a):
    kind,mode,fill,seed=a; s,Z=X.glob("ZL"); rng=np.random.default_rng([11,kind,len(mode),ord(mode[0]),int(fill*10),seed]); R=s.rows(0,"fit"); 
    if mode=="none":
        g=ids(zip(s.pg,s.top)); F=s.F[0]; k=np.arange(len(F["K"])); a0=np.zeros(len(k),int); i=np.where(F["own"]>=0)[0]; a0[F["own"][i]]=i; k=k[X.permg(g[a0],rng)]; S=k*0; over=0; t=None
    else:
        r=plant(s,kind,mode,fill,rng)
        if r is None: return dict(a=a,bad=1)
        k,t,S,over=r
    tb=X.tables(s,0,kind,"fit",R); z,hv,pick,_=X.one(s,0,kind,"fit",R,k[R["r"]],tb,rng); true=S[k[R["r"]]]; L=GL.setdefault("L",load("ZL")); F=s.F[0]; key=[F["K"][k[o]] if o>=0 else None for o in F["own"]]; K=Link(L,key); lr=K.test(100,rng); tv=[S[k[F["own"][i]]] for i in K.i]
    return dict(a=a,z=float(z),right=float((pick==true).mean()),over=float(over),link=[float(x) for x in lr[:3]],true=K.partial(tv) if t is not None else 0)
GL={}
if __name__=="__main__":
    if sys.argv[1]=="time":
        for a in [(k,m,0,0) for k in range(3) for m in("tiny","small","loose","even","none")]: t=time.time(); print(job(a),round(time.time()-t,1),flush=True)
    if sys.argv[1]=="check":
        A=[(k,m,f,r) for r in range(12) for k in range(3) for m in("tiny","small","loose","even") for f in(0,.3,.6)]+[(k,"none",0,r) for k in range(3) for r in range(25)]
        from multiprocessing import Pool
        with Pool(int(sys.argv[2])) as P: json.dump(P.map(job,A,chunksize=2),open("lettersum/attack/plants.json","w"))
    if sys.argv[1]=="link":
        rng=np.random.default_rng(1)
        for v in("ZL","IT"):
            s,_=X.glob(v); L=load(v)
            for f,nm in((0,"A own first word"),(1,"B paragraph's first line, word j"),(2,"C page's first line, word j")):
                F=s.F[f]; key=[F["K"][o] if o>=0 else None for o in F["own"]]
                for dd in(0,1):
                    q=[Link(L,key,dd,sd).test(300,rng) for sd in range(3)]; K=Link(L,key,dd); print(v,nm,"no drawings" if dd else "all lines",len(K.i),"lines; out-of-sheet r",[round(x[0],3) for x in q],"null",round(q[0][3].mean(),3),round(q[0][3].std(),3),"z",[round(x[1],2) for x in q],"p",[round(x[2],3) for x in q],"i strokes partial r",round(K.partial([w.count("i") for w in K.W]),3),flush=True)
