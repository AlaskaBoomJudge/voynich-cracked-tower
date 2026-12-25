from voynich import *
def job2(t):
    s,K,un,n,i=t; G=Group("ZL",n); import zlib; r=np.random.default_rng(zlib.crc32(repr(t).encode())); N=(G.CA+G.CB).sum(1); E=(G.CA+G.CB)@G.Z/N[:,None]; m=np.zeros_like(E); c=np.array(G.cen if G.cen else ["x"]*G.n)
    for k in set(c): m[c==k]=E[c==k].mean(0)
    E=E-m; tot=G.T
    if G.cen: a=G.CA@G.Z/np.maximum(G.CA.sum(1),1)[:,None]-m; b=G.CB@G.Z/np.maximum(G.CB.sum(1),1)[:,None]-m; tot=(a*b).sum(1).mean()
    sh=(tot/(tot+G.Z.shape[1]/N))[:,None]; E=E*sh; E*=np.sqrt(tot/(E**2).sum(1).mean()); H=(m+np.sqrt(1-s)*E)@G.Z.T; st=r.integers(0,K,G.n)
    if s:
        if un=="u": u=r.standard_normal((K,8))[st]; Y=G.dirs(8,r)
        else: S=sorted({c for x in G.V for c in x}); ph=dict(zip(S,r.uniform(0,2*np.pi,len(S)))); Y=np.array([[sum(np.cos(ph[c]) for c in x),sum(np.sin(ph[c]) for c in x)] for x in G.V]); Y-=G.base@Y; e,Q=np.linalg.eigh((Y*G.base[:,None]).T@Y); Y=Y@Q/np.sqrt(e); an=2*np.pi*st/K; u=np.c_[np.cos(an),np.sin(an)]
        u=u-u.mean(0); u/=np.sqrt((u**2).sum(1).mean()); H=H+np.sqrt(s*tot)*u@Y.T
    a,b=G.draw(H,r); o=score(a,b,G.Z,G.sheets,r,cen=G.cen); return t,dict(ring=o["ring"],states=o["states"],K=o["K"])
if __name__=="__main__":
    T=[(s,K,u,n,i) for n in("1A","2B","23B","all") for s,K,u in[(0,1,"w")]+[(s,K,u) for s in(.5,.7,.9) for K,u in((12,"w"),(7,"u"))] for i in range(10 if n!="all" else 6)]; D={}
    with Pool(3) as p,open("inject2.txt","w") as f:
        for t,o in p.imap(job2,T): D.setdefault((t[3],t[0],t[1],t[2]),[]).append(o)
        for k,v in D.items():
            m=MK[k[0]]; l=f"{k[0]:4s} wheel {k[1]:.0%} of differences, {k[2]} {'smooth' if k[3]=='w' else 'unrelated'}: found {np.mean([o['ring']>m['ring'] or o['states']>m['states'] for o in v]):.0%} ring {[round(o['ring']) for o in v]} states {[round(o['states']) for o in v]}"; print(l); f.write(l+"\n")
