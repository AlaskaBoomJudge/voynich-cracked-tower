import sys; sys.path[:0]=["pixels","ventence"]
from cliff2 import *
import re,json
KEY=[("1","A"),("2","B"),("3","B")]
def load(h,s):
    """lines in book order: words, place class, page id, paragraph id, position in page"""
    O=[]; pid=0
    for pi,(n,L) in enumerate(PG):
        m=meta.get(n,{})
        if m.get("H")!=h or m.get("L")!=s: continue
        for i,l in enumerate(L):
            if l[1]: pid+=1; continue
            w=l[0]
            if len(w)>=3: O.append(dict(w=w,pl=[0]+[1]*(len(w)-2)+[2],page=pi,par=pid,row=i,sheet=m["Q"]+m.get("B","?")))
    return O
def feats(O):
    W=[w for o in O for w in o["w"]]; P=np.array([p for o in O for p in o["pl"]]); X=np.array([f6[w] for w in W],float); X=X[:,X.std(0)>.05]
    for p in range(3): X[P==p]-=X[P==p].mean(0)
    return X/np.sqrt((X**2).mean())/np.sqrt(X.shape[1])
LAG=[0,1,2,3,4,5,6,8,10,13,17,22,30]
def curve(O,X,full=False):
    e=np.cumsum([0]+[len(o["w"]) for o in O]); S=np.add.reduceat(X,e[:-1]); sq=np.add.reduceat((X**2).sum(1),e[:-1]); N=np.diff(e).astype(float); pg=np.array([o["page"] for o in O]); pr=np.array([o["par"] for o in O]); row=np.array([o["row"] for o in O]); sh=np.array([hash(o["sheet"]) for o in O]); SH=np.unique(sh)
    G=S@S.T; NN=np.outer(N,N); np.fill_diagonal(G,(S**2).sum(1)-sq); np.fill_diagonal(NN,N*(N-1)); same=pg[:,None]==pg[None]; lag=np.abs(row[:,None]-row[None])
    T=[]; 
    for s in SH:                       # per sheet sums, so sheets can be redrawn
        r=sh==s; g,nn,sm,lg=G[r],NN[r],same[r],lag[r]; t=[(g[(sm)&(lg==k)].sum(),nn[(sm)&(lg==k)].sum()) for k in range(41)]
        o=(sh[None]!=s)&np.ones((r.sum(),1),bool); t.append((g[o].sum(),nn[o].sum())); T.append(t)
    T=np.array(T)
    if full: return T,G,NN,same,lag,pr,pg,row
    return T
def val(T,i=None):
    t=(T if i is None else T[i]).sum(0); return 100*t[:,0]/np.maximum(t[:,1],1)
def smooth(c,n): # pooled lags
    B=[(0,0),(1,1),(2,2),(3,4),(5,7),(8,11),(12,17),(18,26),(27,40)]; return np.array([(c[a:b+1]*n[a:b+1]).sum()/n[a:b+1].sum() for a,b in B])
def half(T,i=None):
    t=(T if i is None else T[i]).sum(0); n=t[:41,1]; c=100*t[:41,0]/np.maximum(n,1); fl=100*t[41,0]/t[41,1]; k=np.arange(1,41); y=c[1:]; w=n[1:]; best=(1e18,)
    for h in np.geomspace(1,400,60):
        s=.5**(k/h); A=np.array([s,np.ones(40)]).T*np.sqrt(w)[:,None]; b=(y-fl)*np.sqrt(w); from scipy.optimize import nnls
        x,r=nnls(np.vstack([A,[0,0]]),np.r_[b,0]); 
        if r<best[0]: best=(r,h,x[0],x[1])
    return best[1:]
def tiltbase(O):
    W=[w for o in O for w in o["w"]]; P=np.array([p for o in O for p in o["pl"]]); voc=sorted(set(W)); ix={w:i for i,w in enumerate(voc)}; g=np.array([f6[w] for w in voc],float); B=np.array([np.bincount([ix[w] for w,p in zip(W,P) if p==q],minlength=len(voc)) for q in range(3)],float); B/=B.sum(1,keepdims=True); b=B.mean(0); g=(g-b@g); ev,U=np.linalg.eigh((g*b[:,None]).T@g); Y=g@U[:,-8:]; Y/=np.sqrt(b@Y**2); return voc,B,Y
def fake(O,base,kind,L,amp):
    voc,B,Y=base; n=len(O); u=np.zeros((n,8)); a=.5**(1/L) if kind=="drift" else 0; cur=rng.standard_normal(8); wheel=rng.standard_normal((40,8)); cs=rng.standard_normal((2,8)); cnt=0; lastp=None
    for i,o in enumerate(O):
        if kind=="drift": gap=1 if not i or o["page"]!=O[i-1]["page"] else o["row"]-O[i-1]["row"]; q=a**gap; cur=q*cur+np.sqrt(1-q*q)*rng.standard_normal(8)
        elif kind=="step" and i%L==0: cur=rng.standard_normal(8)
        elif kind in("page","par") and i and o[kind]!=O[i-1][kind]: cur=rng.standard_normal(8)
        elif kind in("wheel","smooth"):
            cnt+=1 if not i or o["page"]!=O[i-1]["page"] else o["row"]-O[i-1]["row"]; cur=wheel[cnt%L] if kind=="wheel" else np.cos(2*np.pi*cnt/L)*cs[0]+np.sin(2*np.pi*cnt/L)*cs[1]
        elif kind=="none": cur=np.zeros(8)
        u[i]=cur
    out=[]
    for i,o in enumerate(O):
        t=np.exp(amp*Y@u[i]); w=[]
        for q in o["pl"]: p=B[q]*t; w.append(voc[np.searchsorted(np.cumsum(p),rng.random()*p.sum())])
        out.append({**o,"w":w})
    return out
def bump(c,n): # best return: likeness at a lag above the mean of its surroundings, in standard errors
    s=smooth(c,n); k=np.arange(5,31); r=[(c[j]-(c[j-3:j-1].mean()+c[j+2:j+4].mean())/2)*np.sqrt(n[j]) for j in k]; return max(r),int(k[int(np.argmax(r))])
if __name__=="__main__":
    print("lags pooled: same line | 1 | 2 | 3-4 | 5-7 | 8-11 | 12-17 | 18-26 | 27-40 lines | other sheets"); RES={}
    for h,s in KEY:
        O=load(h,s); X=feats(O); T,G,NN,same,lag,pr,pg,row=curve(O,X,True); t=T.sum(0); c=val(T); hf=half(T); bs=[half(T,rng.integers(0,len(T),len(T))) for _ in range(300)]; H=np.array([b[0] for b in bs]); se=np.std([smooth(val(T,i:=rng.integers(0,len(T),len(T))),T[i].sum(0)[:,1]) for _ in range(200)],0)
        print(f"\nSCRIBE {h} {s}: {len(O)} lines, {len(T)} sheets\n  likeness",np.round(smooth(c,t[:,1]),2),"|",round(c[41],2),"\n  +-      ",np.round(se,2)); print("  half-length %.1f lines [%.1f, %.1f], quarter-range [%.1f, %.1f]; drifting part %.2f, steady page part %.2f"%(hf[0],*np.percentile(H,[2.5,97.5]),*np.percentile(H,[25,75]),hf[1],hf[2]))
        up=np.triu(np.ones_like(G),1)>0
        for a,b in((1,2),(3,5),(6,10)):
            m=same&up&(lag>=a)&(lag<=b); p=pr[:,None]==pr[None]; f=lambda q:100*G[m&q].sum()/max(1,NN[m&q].sum()); print(f"  {a}-{b} lines apart: same paragraph {f(p):.2f}, across a paragraph edge {f(~p):.2f}")
        # across the page turn: bottom 6 lines of a page with top 6 of the next page (same scribe and style, next in book)
        ps=np.unique(pg); rk={p:i for i,p in enumerate(ps)}; I={p:np.where(pg==p)[0] for p in ps}; x=[(G[np.ix_(I[a][-6:],I[b][:6])].sum(),NN[np.ix_(I[a][-6:],I[b][:6])].sum()) for a,b in zip(ps,ps[1:]) if b-a==1]; x=np.array(x); y=np.array([(G[np.ix_(I[a][:6],I[b][:6])].sum(),NN[np.ix_(I[a][:6],I[b][:6])].sum()) for a,b in zip(ps,ps[1:]) if b-a==1]); m=same&up&(lag>=1)&(lag<=11)
        print("  within a page 1-11 lines apart %.2f; end of page to start of next %.2f; start to start %.2f (%d turns)"%(100*G[m].sum()/NN[m].sum(),100*x[:,0].sum()/x[:,1].sum(),100*y[:,0].sum()/y[:,1].sum(),len(x)))
        bp=bump(c,t[:,1]); base=tiltbase(O); amp=.32; print("  practice (6 each): half-length found; return score",flush=True)
        for kd,L in(("none",1),("drift",3),("drift",10),("drift",40),("step",5),("step",15),("step",45),("par",1),("page",1),("wheel",12)):
            r=[];b=[];lk=[]
            for _ in range(6):
                Of=fake(O,base,kd,L,amp); Tf=curve(Of,feats(Of)); r.append(half(Tf)[0]); b.append(bump(val(Tf),Tf.sum(0)[:,1])); lk.append(smooth(val(Tf),Tf.sum(0)[:,1]))
            print(f"   {kd:6s}{L:3d}: "+" ".join(f"{q:6.1f}" for q in r)," return",round(max(q[0] for q in b),1),[q[1] for q in b]," curve",np.round(np.mean(lk,0),2),flush=True)
        print("  VOYNICH return score",round(bp[0],1),"at",bp[1],"lines")
