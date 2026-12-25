from plant import *
# is the centre of the page cloud empty? fair no-ring comparisons made without the exp tilt (Gaussian page means + real counting noise size), sheets shared 70%
def gfake(G,r,cen,sh=.7,Q=6):
    # page averages in the score space directly: signal ~ group's own covariance, noise ~ 1/N
    f=lambda C:C@G.Z/np.maximum(C.sum(1),1)[:,None]
    A,B=f(G.CA),f(G.CB)
    for X in(A,B):
        c=np.array(cen) if cen else np.array(["x"]*G.n)
        for k in set(c): X[c==k]-=X[c==k].mean(0)
    S=(A.T@B); S=(S+S.T)/2/G.n; e,U=np.linalg.eigh(S); t=np.trace(S); e=np.clip(e,0,None); e*=t/e.sum(); u=sorted(set(G.sheets)); ix=[u.index(x) for x in G.sheets]
    x=np.sqrt(sh)*r.standard_normal((len(u),len(e)))[ix]+np.sqrt(1-sh)*r.standard_normal((G.n,len(e)))
    N=(G.CA+G.CB).sum(1)[:,None]; return (x*np.sqrt(e))@U.T+r.standard_normal(x.shape)/np.sqrt(N)
def H(Y,N,cen):
    Y=Y.copy()
    c=np.array(cen) if cen else np.array(["x"]*len(Y))
    for k in set(c): Y[c==k]-=Y[c==k].mean(0)
    w=np.sqrt(np.minimum(N,150))[:,None]; e,U=np.linalg.eigh((Y*w).T@(Y*w)); y=Y@U[:,::-1][:,:3]; y/=y.std(0)
    o=[]
    for p in((0,1),(0,2),(1,2)):
        r2=(y[:,list(p)]**2).sum(1); o.append((r2**2).mean()/r2.mean()**2)
    r2=(y[:,:2]**2).sum(1); return min(o),(r2<.4).mean(),r2
for n in("1A","1H","23B","2B","all"):
    for w in SRC:
        G=grp(n,w); N=(G.CA+G.CB).sum(1); Y=(G.CA+G.CB)@G.Z/N[:,None]
        for nm,cen in(("as is" if n!="all" else "style out",G.cen),("kind+scribe out",[p["sty"]+p["kind"]+p["h"] for p in G.P])):
            a=H(Y,N,cen); f=[H(gfake(G,seed((n,w,i)),cen),N,cen)[:2] for i in range(200)]; h=np.array(f)
            print(n,w,nm,"evenness %.2f fakes %.2f [%.2f,%.2f] p %.3f | pages near centre of main plane %.2f fakes %.2f p(empty) %.3f"%(a[0],np.median(h[:,0]),*np.percentile(h[:,0],(5,95)),(1+(h[:,0]<=a[0]).sum())/201,a[1],h[:,1].mean(),(1+(h[:,1]<=a[1]).sum())/201),flush=True)
