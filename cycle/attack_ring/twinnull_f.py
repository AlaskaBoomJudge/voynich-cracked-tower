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
