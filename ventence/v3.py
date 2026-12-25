from ventence import *
def wheel(T):
    t=T.sum(0); n=t[:41,1].copy(); c=100*t[:41,0]/np.maximum(n,1); h,A,B=half(T); k=np.arange(41); r=c-(A*.5**(k/h)+B); u=(k>=1)&(k<=36); best=(-9,0)
    for P in np.arange(3,30.5,.5):
        x=np.cos(2*np.pi*k/P); x=x-np.average(x[u],weights=n[u]); z=(n[u]*r[u]*x[u]).sum()/np.sqrt((n[u]*x[u]**2).sum()); best=max(best,(z,P))
    return best
out={}
import sys as _s
for h,s in [k for k in KEY if k[0]==_s.argv[1]]:
    O=load(h,s); T,G,NN,same,lag,pr,pg,row=curve(O,feats(O),True); t=T.sum(0); c=smooth(val(T),t[:,1]); hf=half(T); H=np.array([half(T,rng.integers(0,len(T),len(T)))[0] for _ in range(300)]); vw=wheel(T); target=c[0]
    base=tiltbase(O); a=.15
    for _ in range(3): a*=np.sqrt(target/np.mean([smooth(val(Q:=curve(F_:=fake(O,base,"drift",10,a),feats(F_))),Q.sum(0)[:,1])[0] for _ in range(4)]))
    print(f"\nSCRIBE {h} {s}: curve {np.round(c,2)}  half-length {hf[0]:.1f} [{np.percentile(H,2.5):.1f}, {np.percentile(H,97.5):.1f}]  wheel {vw[0]:.0f} at {float(vw[1])}   fakes' tilt {a:.3f}",flush=True); nul=[]; rows={}
    up=np.triu(np.ones_like(G),1)>0
    for x,y in((1,2),(3,5),(6,10)):
        m=same&up&(lag>=x)&(lag<=y); p=pr[:,None]==pr[None]; f=lambda q:100*G[m&q].sum()/max(1,NN[m&q].sum()); print(f"  {x}-{y} lines apart: same paragraph {f(p):.2f}, across an edge {f(~p):.2f}")
    ps=np.unique(pg); I={p:np.where(pg==p)[0] for p in ps}; x=np.array([(G[np.ix_(I[a_][-6:],I[b][:6])].sum(),NN[np.ix_(I[a_][-6:],I[b][:6])].sum()) for a_,b in zip(ps,ps[1:]) if b-a_==1]); m=same&up&(lag>=1)&(lag<=11); print("  page: 1-11 lines apart %.2f, over the page turn %.2f"%(100*G[m].sum()/NN[m].sum(),100*x[:,0].sum()/x[:,1].sum()),flush=True)
    for kd,L in(("none",1),("drift",2),("drift",5),("drift",10),("drift",20),("drift",60),("step",5),("step",15),("step",45),("par",1),("page",1),("wheel",7),("wheel",12),("wheel",20),("smooth",7),("smooth",12),("smooth",20)):
        r=[];w=[];k=[]
        for _ in range(12):
            F1=fake(O,base,kd,L,a); T1=curve(F1,feats(F1)); r.append(half(T1)[0]); w.append(wheel(T1)); k.append(smooth(val(T1),T1.sum(0)[:,1]))
        if kd not in("wheel","smooth"): nul+=[q[0] for q in w]
        rows[kd,L]=w; print(f"   {kd:6s}{L:3d}: half-length {np.percentile(r,10):5.1f} {np.median(r):5.1f} {np.percentile(r,90):6.1f}   curve {np.round(np.mean(k,0),2)}"+(f"  wheel seen at {[float(q[1]) for q in w]}" if kd in("wheel","smooth") else ""),flush=True)
    lim=np.percentile(nul,95); print(f"  wheel: Voynich {vw[0]:.0f} at {float(vw[1])} lines; non-wheels reach {lim:.0f} (95%); beaten by {np.mean(np.array(nul)>=vw[0]):.2f} of non-wheels; planted wheels above the limit: "+", ".join(f"{K} {L}: {np.mean([q[0]>lim and abs(q[1]-L)<=1 for q in rows[K,L]]):.2f}" for K in("wheel","smooth") for L in(7,12,20)),flush=True)
    out[h]=dict(curve=c.tolist(),half=[float(hf[0]),*map(float,np.percentile(H,[2.5,97.5]))])
json.dump(out,open(f"ventence/v3_{_s.argv[1]}.json","w"))
