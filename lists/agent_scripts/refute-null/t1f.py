from crf_fast import *; import time
S=stretches()[:600]; t=time.time(); m=Model(S,7); print(m.np,len(m.groups),time.time()-t)
rng=np.random.default_rng(0); th=rng.normal(size=m.np)*.1; ob=m.obs(m.groups); lam=np.full(m.np,3.); t=time.time(); v,g=nll(th,m,m.groups,ob,lam); print(v,time.time()-t)
for i in list(np.argsort(-ob)[:3])+[m.sh[3][0]+45, m.do, m.do+2, m.ush[0][0]+18]:
    e=np.zeros(m.np); e[i]=1e-4; print(i,g[i],(nll(th+e,m,m.groups,ob,lam,False)-nll(th-e,m,m.groups,ob,lam,False))/2e-4)
# brute check of Z and sampling
g_=[g for g in m.groups if g.n==5][0]; w,u=m.W(g_,th); F,Z,ew,eu=forward(w,u); q=0; tot=0; pr={}
for p in itertools.permutations(range(5)): v=w[q,5,p[0]]+w[q,p[-1],6]+sum(w[q,a,b] for a,b in zip(p,p[1:]))+sum(u[q,a,k] for k,a in enumerate(p)); pr[p]=np.exp(v); tot+=pr[p]
print(Z[q],tot); s=sample(m,g_,th,20000,rng)[q]; c=Counter(map(tuple,s)); print(max(abs(c[p]/20000-pr[p]/tot) for p in pr))
