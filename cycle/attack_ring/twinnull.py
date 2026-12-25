from plant import *
# twin score against fakes with the group's own directions and sizes of difference (no exp tilt), odd and even lines made apart
def halves_(G,cen):
    f=lambda C:C@G.Z/np.maximum(C.sum(1),1)[:,None]
    A,B=f(G.CA),f(G.CB); c=np.array(cen) if cen else np.array(["x"]*G.n)
    for X in(A,B):
        for k in set(c): X[c==k]-=X[c==k].mean(0)
    return A,B
def tw(A,B,NA,NB,cen,s,q):
    A=A.copy();B=B.copy(); c=np.array(cen) if cen else np.array(["x"]*len(A)); 
    for X in(A,B):
        for k in set(c): X[c==k]-=X[c==k].mean(0)
    N=NA+NB; Y=(A*NA[:,None]+B*NB[:,None])/N[:,None]; w=np.sqrt(np.minimum(N,150))[:,None]; e,U=np.linalg.eigh((Y*w).T@(Y*w)); V=U[:,::-1][:,:6]; a,b=A@V,B@V
    d=((a[:,None]-a[None])**2).sum(2); d[q[:,None]==q[None]]=1e9; return (b*b[d.argmin(1)]).sum(1).mean()/(a*b).sum(1).mean()
for n in("1A","1H","23B","all"):
    for w in SRC:
        G=grp(n,w); NA,NB=G.NA.astype(float),np.maximum(G.NB,1).astype(float); s=np.array(G.sheets); q=np.array([p["q"] for p in G.P])
        for nm,cen in(("as is",G.cen),("kind+scribe out",[p["sty"]+p["kind"]+p["h"] for p in G.P])):
            A,B=halves_(G,cen); v=tw(A,B,NA,NB,cen,s,q); S=A.T@B; S=(S+S.T)/2/G.n; e,U=np.linalg.eigh(S); t=np.trace(S); e=np.clip(e,0,None); e*=t/e.sum(); ix=np.unique(s,return_inverse=True)[1]; out=[]
            for sh in(.7,0):
                o=[]
                for i in range(300):
                    r=seed((n,w,nm,sh,i)); x=((np.sqrt(sh)*r.standard_normal((ix.max()+1,len(e)))[ix]+np.sqrt(1-sh)*r.standard_normal((G.n,len(e))))*np.sqrt(e))@U.T; o.append(tw(x+r.standard_normal(x.shape)/np.sqrt(np.maximum(NA,1))[:,None],x+r.standard_normal(x.shape)/np.sqrt(NB)[:,None],NA,NB,cen,s,q))
                out.append("%s %.2f [%.2f,%.2f] p(high) %.3f p(low) %.3f"%("sheets alike" if sh else "pages free",np.median(o),*np.percentile(o,(5,95)),(1+(np.array(o)>=v).sum())/301,(1+(np.array(o)<=v).sum())/301))
            print(n,w,nm,"twin %.2f |"%v," | ".join(out),flush=True)
