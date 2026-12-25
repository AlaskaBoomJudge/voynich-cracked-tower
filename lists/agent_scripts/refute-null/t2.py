from crf import *; import time, multiprocessing as mp
def job(a):
    k,lam=a; S=stretches(); tr=[s for s in S if s.leaf%5!=k]; te=[s for s in S if s.leaf%5==k]; t=time.time()
    m=Model(tr,8); gte=m.prep(te,8); z=nll(np.zeros(m.np),m,gte,m.obs(gte),np.zeros(m.np),False)
    th=fit(m,m.groups,lam,80); tr0=nll(np.zeros(m.np),m,m.groups,m.obs(m.groups),np.zeros(m.np),False); tr1=nll(th,m,m.groups,m.obs(m.groups),np.zeros(m.np),False); return k,lam,z,nll(th,m,gte,m.obs(gte),np.zeros(m.np),False),tr0,tr1,time.time()-t
if __name__=="__main__":
    with mp.Pool(5) as p:
        R=p.map(job,[(k,l) for l in (4,10,25,60) for k in range(3)],1)
    for r in R: print(r[0],r[1],"heldout -ll uniform %.1f fitted %.1f gain %.1f | train gain %.1f of %.1f | %.0fs"%(r[2],r[3],r[2]-r[3],r[4]-r[5],r[4],r[6]))
