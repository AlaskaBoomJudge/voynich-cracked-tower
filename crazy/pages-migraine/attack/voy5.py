from em import *
rng=np.random.default_rng(77); B=voyb("ZL"); O=shuffles(B,1000,rng)
# reader knows every letter style; sheet offset known / estimated / ignored
S,W=comps(B); w=B.white; sh=np.zeros(len(B.P),int)
for a,x in enumerate(B.sheets): sh[[i for l in x for i in l]]=a
for mult in (1,.7,.5):
    R={"offset known":[],"offset unknown, ignored":[],"offset worked out":[]}; Ps={k:[] for k in R}
    for q in range(20):
        s=msg(B,rng); u,t=np.unique(s,return_inverse=True); C=draw(W,len(u),rng); C-=C[t].mean(0); C*=mult*np.sqrt(np.trace(W)/np.trace(C[t].T@C[t]/len(t))); Cw=C@w; off=(draw(S,sh.max()+1,rng)@w)[sh]; eps=np.array([rng.multivariate_normal(np.zeros(len(B.Sw)),B.Sw/n) for n in B.n])@w; pi=np.log(np.bincount(t)/len(t))
        read=lambda Y:(-.5*((Y[:,None]-Cw[None])**2).sum(2)*B.n[:,None]+pi).argmax(1)
        Y=Cw[t]+eps; R1={"offset known":read(Y),"offset unknown, ignored":read(Y+off)}
        Sw=w.T@S@w+1e-7*np.eye(len(w)); Z=Y+off; b=np.zeros((sh.max()+1,Y.shape[1]))
        for it in range(25):
            lp=-.5*((Z-b[sh])[:,None]-Cw[None])**2; T=max(1,8*.8**it); lp=lp.sum(2)*B.n[:,None]/T+pi; r=np.exp(lp-lp.max(1,keepdims=True)); r/=r.sum(1,keepdims=True); E=Z-r@Cw
            for a in range(len(b)): m=sh==a; b[a]=np.linalg.solve(np.linalg.inv(Sw)+np.eye(len(Sw))*B.n[m].sum(),(B.n[m][:,None]*E[m]).sum(0))
        R1["offset worked out"]=r.argmax(1)
        for k,v in R1.items(): R[k].append((v==t).mean()); Ps[k].append(test(B,v,len(u),O)[0][0])
    print("strength",mult,{k:f"read {np.mean(v):.0%}, order found at .002 {np.mean(np.array(Ps[k])<=.002):.2f}" for k,v in R.items()},flush=True)
for W_ in ("ZL","IT"):
    for h in (None,"1","2","3"):
        o=[]
        for seed in (1,2,3):
            r=np.random.default_rng(seed); B=voyb(W_,h); O=shuffles(B,1000,r); p,ts=etest(B,r,O,K=22 if h is None else 14); o.append((round(p,3),int(np.median([t.max()+1 for t in ts]))))
        print(W_,h or "all","p, types in 3 runs",o,flush=True)
