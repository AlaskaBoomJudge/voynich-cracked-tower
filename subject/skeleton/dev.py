"""development on the 24 books that are NOT the twelve; caches word tables"""
import os;os.environ['OMP_NUM_THREADS']='1'
import sys,pickle,json;sys.path.insert(0,"subject/skeleton")
from base import *
from multiprocessing import Pool
SH=json.load(open("subject/skeleton/shapes.json"))
FK={"deal":deal,"copy":copychange,"copy hard":lambda P,r:copychange(P,r,.85,.15),"chain":chain,"seam":seam,"seam+page":lambda P,r:seam(P,r,.4)}
def job(a):
    name,w,l,sec,seed=a; r=np.random.default_rng(seed); S=SH[sec]; m=nw(S); st=int(r.integers(max(1,len(w)-m+1))); P=pour(S,w[st:st+m]); o=[]
    for N in(30,50,100):
        d=behave(P,N,r); d["y"]=np.array([x in FW[l] for x in d["top"]]); o.append((name,l,sec,N,"real",d))
    for k,f in FK.items(): o.append((name,l,sec,50,k,behave(f(P,r),50,r)))
    for k,f in {"loose":lambda:loose(P,r),"loose3":lambda:loose(P,r,3,1.),"loose5":lambda:loose(P,r,5,1.),"messy":lambda:messy(P,r)}.items():
        Q,back=f(); d=behave(Q,50,r); d["y"]=np.array([back[x] in FW[l] for x in d["top"]]); o.append((name,l,sec,50,k,d))
    Q,back=messy(P,r); o.append((name,l,sec,50,"messy2",behave(Q,50,r))); o.append((name,l,sec,50,"messy2 seam",behave(seam(Q,r),50,r))); o.append((name,l,sec,50,"messy2 seam+page",behave(seam(Q,r,.4),50,r)))
    return o
if __name__=="__main__":
    which=sys.argv[1]
    if which=="dev": D={k:v for k,v in devbooks().items()}
    else: D={k:(tok(v[0]),v[1]) for k,v in T12.items()}
    J=[(k,w,l,s,1000*i+j) for i,(k,(w,l)) in enumerate(D.items()) for j,s in enumerate(SH)]
    with Pool(3) as p:
        R=[]
        for i,o in enumerate(p.imap_unordered(job,J)):
            R+=o
            if i%10==9: print(i+1,len(J),flush=True)
    pickle.dump(R,open(f"subject/skeleton/{which}.pkl","wb")); print(len(R))
