from dig import *
def chunks(P,size=30,c=cv):
    out=[]
    for i,(n,L) in enumerate(P):
        m=meta.get(n,{}); g=m.get("H","?")+m.get("L","?")+m.get("I","?"); sh=m.get("Q","?")+m.get("B","?"); par=0; buf=[]; pos=0
        def flush():
            nonlocal buf,pos
            k=max(1,round(len(buf)/size)) if len(buf)>=20 else 0
            for q in np.array_split(np.arange(len(buf)),k) if k else []: out.append((i,g,sh,pos,par,np.mean([c[buf[j]] for j in q],0),len(q),[buf[j] for j in q])); pos+=1
            buf=[]
        for q,top,end in L:
            if top: flush(); par+=1; continue
            buf+=q[1:-1]
            if end: flush()
        flush()
    return out
def score(C,boot=0):
    n=len(C); X=np.array([z[5] for z in C]); g=np.array([z[1] for z in C]); w=np.array([z[6] for z in C],float)
    for a in set(g): m=g==a; X[m]-=(X[m]*w[m,None]).sum(0)/w[m].sum()
    X=X/60; pg=np.array([z[0] for z in C]); sh=np.array([z[2] for z in C]); par=np.array([z[4] for z in C]); prs=[]
    for a in range(n):
        for b in range(a+1,min(n,a+16)):
            if pg[b]>pg[a]+1 or g[a]!=g[b]: break
            prs.append((a,b,b-a,pg[a]==pg[b],par[a]==par[b]))
    p=np.array(prs); v=(X[p[:,0]]*X[p[:,1]]).mean(1); d=p[:,2]; same=p[:,3]==1; sp=p[:,4]==1; s1=np.array(sh)[p[:,0]]
    def f(W):
        q=lambda m:(v*W*m).sum()/max(1e-9,(W*m).sum()); S=np.mean([q(same&(d==k)) for k in(1,2,3)]); D=np.mean([q(~same&(d==k)) for k in(1,2,3)]); near=q(same&(d==1)); far=q(same&(d>=4))
        return np.array([S,D,1-D/S,1-far/near,q(same&sp&(d==1)),q(same&~sp&(d==1))])
    r=f(np.ones(len(v)))
    if not boot: return r
    u=sorted(set(s1)); ix=np.searchsorted(u,s1); return r,np.nanpercentile([f(np.bincount(rng.integers(0,len(u),len(u)),minlength=len(u))[ix].astype(float)) for _ in range(boot)],[2.5,97.5],axis=0)
def fake(P,kind):
    """same shapes; words drawn from stocks of the Voynich itself"""
    G={}; 
    for i,(n,L) in enumerate(P): m=meta.get(n,{}); G.setdefault(m.get("H","?")+m.get("L","?")+m.get("I","?"),[]).append(i)
    W=[[w for l in L for w in l[0][1:-1] if not l[1]] or [w for l in L for w in l[0]] for _,L in P]; o=[]
    sheets={}
    for i,(n,L) in enumerate(P): m=meta.get(n,{}); sheets.setdefault((m.get("Q"),m.get("B"),m.get("H"),m.get("L"),m.get("I")),[]).append(i)
    gi={i:(k,v.index(i),v) for k,v in G.items() for i in v}; si={i:v for v in sheets.values() for i in v}
    for i,(n,L) in enumerate(P):
        k,at,v=gi[i]; q=[]; N=sum(len(l[0]) for l in L); done=0; own=i
        for l in L:
            if kind=="paragraph" and l[1]: own=v[rng.integers(len(v))]
            t=[]
            for w in l[0]:
                if kind=="page": s=i
                elif kind=="sheet": s=si[i][0]
                elif kind=="paragraph": s=own
                else:
                    x=at+done/N-.5; a=int(np.floor(x)); s=v[min(len(v)-1,max(0,a+(rng.random()<x-a)))]
                t.append(W[s][rng.integers(len(W[s]))]); done+=1
            q.append((t,)+l[1:])
        o.append((n,q))
    return o
P=[p for p in PG if meta.get(p[0],{}).get("L") in("A","B")]
if __name__=="__main__":
    print("chunks",len(chunks(P))); print("kind | same page, over the turn, CLIFF, fade | 10 runs")
    keep={}
    for k in("page","drift","sheet","paragraph"):
        r=np.array([score(chunks(fake(P,k))) for _ in range(10)]); keep[k]=r; print(f"{k:10s} median {np.median(r,0).round(3)[:4]} | cliff {r[:,2].round(2)} | fade {r[:,3].round(2)}",flush=True)
    t=(np.median(keep["page"][:,2])+np.median(keep["drift"][:,2]))/2; ok=(keep["page"][:,2]>t).sum()>=9 and (keep["drift"][:,2]<t).sum()>=9; print("practice passed",ok,"threshold",round(t,2))
    if ok:
        r,b=score(chunks(P),500); print("VOYNICH same page %.3f, over the turn %.3f, cliff %.2f [%.2f, %.2f], fade %.2f [%.2f, %.2f]; next chunk same paragraph %.3f, next paragraph %.3f"%(r[0],r[1],r[2],b[0,2],b[1,2],r[3],b[0,3],b[1,3],r[4],r[5]))
        for n,s in(("scribe 1","1"),("scribes 2+3","23")): r,b=score(chunks([p for p in P if meta[p[0]]["H"] in s]),500); print(" ",n,"cliff %.2f [%.2f, %.2f], fade %.2f [%.2f, %.2f], same %.3f over %.3f"%(r[2],b[0,2],b[1,2],r[3],b[0,3],b[1,3],r[0],r[1]))
