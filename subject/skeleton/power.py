"""added after the first Voynich section: do the twelve books, clean and messy, pass the same bar (every kind of strong fake)? 20 fakes each, bar z above 2.5 (p 0.006) and above all 20"""
import os;os.environ["OMP_NUM_THREADS"]="1"
import sys,json;sys.path.insert(0,"subject/skeleton")
from model import *
from multiprocessing import Pool
SH=json.load(open("subject/skeleton/shapes.json"))
FK={"copy hard":lambda P,r:copychange(P,r,.85,.15),"seam":seam,"seam+page8":lambda P,r:seam(P,r,.8)}
def job(a):
    n,w,s,m,seed=a;r=np.random.default_rng(seed);S=SH[s];k=nw(S);st=int(r.integers(max(1,len(w)-k+1)));P=pour(S,w[st:st+k])
    if m: P=messy(P,r)[0]
    t=tstats(behave(P,50,r));o={}
    for f,g in FK.items():
        L=[tstats(behave(g(P,r),50,r)) for _ in range(20)]
        for q in("linkN1","linkP1"):
            v=np.array([x[q] for x in L]);o[f,q]=((t[q]-v.mean())/v.std(),t[q]>v.max(),t[q]/np.median(v))
    return n,s,m,o,t["cover"]
if __name__=="__main__":
    J=[(n,tok(v[0]),s,m,i*100+j*10+m) for i,(n,v) in enumerate(T12.items()) for j,s in enumerate(SH) for m in(0,1)]
    with Pool(3) as p: R=list(p.imap_unordered(job,J))
    pickle.dump(R,open("subject/skeleton/power.pkl","wb"))
    for s in SH:
        for m in(0,1):
            for q in("linkN1","linkP1"):
                X=[o for n,ss,mm,o,c in R if ss==s and mm==m];print(s,("clean","messy")[m],q,"pass",sum(all(o[f,q][0]>2.5 and o[f,q][1] for f in FK) for o in X),"of",len(X),"| ratio to join-only: lowest, median, highest",np.round(np.percentile([o["seam",q][2] for o in X],[0,50,100]),2),flush=True)
