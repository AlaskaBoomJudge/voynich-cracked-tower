"""Part 1 of PROTOCOL.md. measure.py -> measure.json / measure.txt"""
import os,sys; sys.path[:0]=["battle/round2","battle","handmade","drawings"]; os.environ.setdefault("OMP_NUM_THREADS","1")
from detective import *; import numpy as np
RARE_=lambda w:any(u[0] in "{@*?" for u in w)
def geo(p):
    """page -> per line: paragraph top?, [(word, middle in signs)]"""
    o=[]
    for ps,l in p["lines"]:
        x=0;r=[]
        for w in l: r.append((w,x+len(w)/2)); x+=len(w)+1
        o.append((ps,r))
    return o
def field(p,down=1,far=4,minl=2):
    """pairs (offset, centered likeness): offset = below minus above, in signs"""
    G=geo(p); I=[[(w,x) for w,x in r[1:-1] if len(w)>=minl and not RARE_(w)] if not ps else [] for ps,r in G]; n=len(I)
    flat=[(i,w) for i,r in enumerate(I) for w,_ in r]
    if n<far+2 or len(flat)<30: return []
    ids=[i for i,_ in flat]; W=[w for _,w in flat]; C=np.array([[cos(a,b) for b in W] for a in W]); li=np.array(ids); F=np.abs(li[:,None]-li[None])>=far
    k=F.sum(1); m=np.where(k>0,(C*F).sum(1)/np.maximum(k,1),np.nan); g=C[F].mean() if F.any() else np.nan; pos=[x for r in I for _,x in r]; o=[]
    for a in range(len(W)):
        for b in range(len(W)):
            if li[b]-li[a]==down: 
                v=C[a,b]-m[a]-m[b]+g
                if v==v: o.append((pos[b]-pos[a],v))
    return o
BINS=[(-45,-30),(-30,-20),(-20,-12),(-12,-5),(-5,-2),(-2,2.001),(2.001,5),(5,12),(12,20),(20,30),(30,45)]
def stat(P):
    """P: list of per-page pair lists"""
    a=np.array([q for p in P for q in p]); d,v=a.T; pk=v[abs(d)<=4].mean()-(v[(d<=-10)&(d>=-30)].mean()+v[(d>=10)&(d<=30)].mean())/2; sl=v[(d<=-5)&(d>=-30)].mean()-v[(d>=5)&(d<=30)].mean(); return np.r_[100*pk,100*sl,100*v[abs(d)<=30].mean(),[100*v[(d>=x)&(d<y)].mean() for x,y in BINS]]
def eyes(pages,down=1,B_=400,seed=1):
    P=[q for q in (field(p,down) for p in pages) if q]; r=np.random.default_rng(seed); s=stat(P); b=np.array([stat([P[i] for i in r.integers(0,len(P),len(P))]) for _ in range(B_)]); return dict(v=s.tolist(),lo=np.percentile(b,2.5,0).tolist(),hi=np.percentile(b,97.5,0).tolist(),pages=len(P))
def habits(pages,seed=0,reps=60):
    """observed / expected by shuffling, per page then pooled"""
    r=random.Random(seed); S=defaultdict(lambda:[0.,0.]); LEN=[];NEW=[];HALF=[]
    for p in pages:
        L=[[w for w in l if not RARE_(w)] for ps,l in p["lines"] if not ps]; L=[l for l in L if len(l)>1]
        if len(L)<6: continue
        f=[l[0][0] for l in L]; c=Counter(f); n=len(f); S["line starts like the line above"][0]+=sum(a==b for a,b in zip(f,f[1:])); S["line starts like the line above"][1]+=(n-1)*sum(v*(v-1) for v in c.values())/(n*(n-1))
        M=[l[1:-1] for l in L]; W=[w for l in M for w in l]; N=len(W)
        if N<30: continue
        cw=Counter(W); pr=sum(max(0,len(l)-1) for l in M); S["same word twice running"][0]+=sum(a==b for l in M for a,b in zip(l,l[1:])); S["same word twice running"][1]+=pr*sum(v*(v-1) for v in cw.values())/(N*(N-1))
        k=sum(len(l)>1 and 0 or 0 for l in M); e=0; ob=sum(one(a,b) for l in M for a,b in zip(l,l[1:]))
        for a in cw:
            for b in cw:
                if a!=b and one(a,b): e+=cw[a]*cw[b]
        S["near-twin next door"][0]+=ob; S["near-twin next door"][1]+=pr*e/(N*(N-1))
        t=max(1,len(M)//3); a=[len(w) for l in M[:t] for w in l]; b=[len(w) for l in M[-t:] for w in l]
        if a and b: LEN.append(np.mean(b)-np.mean(a))
        h=N//2; new=lambda X:len(set(X[h:])-set(X[:h]))/len(set(X[h:])); q=[]; hv=lambda X:js(Counter(u for w in X[:h] for u in w),Counter(u for w in X[h:] for u in w)); q2=[]
        for _ in range(reps): Z=W[:]; r.shuffle(Z); q.append(new(Z)); q2.append(hv(Z))
        NEW.append(new(W)-np.mean(q)); HALF.append(hv(W)-np.mean(q2))
    def ci(x): x=np.array(x); g=np.random.default_rng(1); b=[x[g.integers(0,len(x),len(x))].mean() for _ in range(1000)]; return [float(x.mean()),float(np.percentile(b,2.5)),float(np.percentile(b,97.5))]
    return {**{k:[a/b if b else float("nan"),a,b] for k,(a,b) in S.items()},"word length, bottom minus top third":ci(LEN),"new words in second half, minus chance":ci(NEW),"top and bottom halves differ, bits over chance":ci(HALF)}
def book(g): return [p for b in sheets(g) for p in b["pages"]]
def outsiders():
    import run as H
    U=H.hand(); f=lambda D:[dict(name=str(k),lines=[(o,[tuple(w) for w,_ in r if w]) for o,r in L]) for k,L in D.items()]
    return {"volunteers":f(U),"Latin (Pliny)":f(H.wrapped("data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess",U,tess=True))}
if __name__=="__main__":
    X={"plants (A)":book("home"),"stars (B)":book("stars"),"bathing (B)":book("bath"),**outsiders()}; o={}
    for n,p in X.items():
        o[n]=dict(habits=habits(p),eyes={d:eyes(p,d) for d in (1,2,3)}); print("\n"+n,len(p),"pages"); [print("  %-50s"%k,np.round(v,3)) for k,v in o[n]["habits"].items()]
        for d,e in o[n]["eyes"].items(): print(f"   {d} below: peak {e['v'][0]:+.2f} [{e['lo'][0]:+.2f},{e['hi'][0]:+.2f}] slope {e['v'][1]:+.2f} [{e['lo'][1]:+.2f},{e['hi'][1]:+.2f}] level {e['v'][2]:+.2f} | curve",np.round(e['v'][3:],1),e['pages'],flush=True)
    json.dump(o,open("human/measure.json","w"),indent=1)
