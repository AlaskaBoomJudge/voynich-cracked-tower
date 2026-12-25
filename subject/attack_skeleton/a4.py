"""steady core again: which behaviours make 3 of 12, and do copying fakes reach it? Fakes scored exactly like the Voynich. Also: agreement when only link columns or only clumping columns are used"""
import sys;sys.path.insert(0,"subject/attack_skeleton");sys.path.insert(0,"subject/skeleton")
from core import *
from multiprocessing import Pool
FK={"page4":lambda P,r:seam(P,r,.4),"page8":lambda P,r:seam(P,r,.8),"copyhard":lambda P,r:copychange(P,r,.85,.15),"copymild":copychange}
CO={"all(study)":list(range(9)),"clump only":[0,1],"company only":[5,6,7,8],"repeats+gaps":[2,3,4]}
MX={k:train(TRD,c,50) for k,c in CO.items()}
def sc(d,Bx):
    CB=Counter(flat(Bx));nB=sum(CB.values());f=d["cnt"]/d["n"];y=np.array([CB[w]/nB for w in d["top"]])>=f/2
    return [auc_f(pred(MX[k],d["X"][:,c]),y,d["cnt"]) for k,c in CO.items()]
def one(a):
    k,s,q,P,V=a;d=behave(FK[k](P,np.random.default_rng(31*q+7)) if k!="real" else P,50,np.random.default_rng(q),perm=False)
    return k,s,q,{z:sc(d,V[z]) for z in V if z!=s}
if __name__=="__main__":
    V=pickle.load(open("subject/skeleton/voy.pkl","rb"));M=150
    with Pool(2) as p:R=p.map(one,[("real",s,0,P,V) for s,P in V.items()]+[(k,s,q,P,V) for k in FK for s,P in V.items() for q in range(M)],chunksize=5)
    G={(k,s,q):o for k,s,q,o in R};prs=[(x,z) for x in V for z in V if x!=z]
    for c,cn in enumerate(CO):
        v=np.array([G["real",x,0][z][c] for x,z in prs]);print("\n",cn,"mean aucf",v.mean().round(3)," ".join(f"{x}>{z} {a:.2f}" for (x,z),a in zip(prs,v)))
        for k in FK:
            F=np.array([[G[k,x,q][z][c] for x,z in prs] for q in range(M)]);t=np.nanpercentile(F,95,axis=0);h=(F>t).sum(1)
            print(f"  v {k:9s} hits {(v>t).sum()} | fakes with as many {np.mean(h>=(v>t).sum()):.3f} | fake mean aucf {np.nanmean(F):.3f}, share of fakes with mean as high {(1+(np.nanmean(F,1)>=v.mean()).sum())/(M+1):.3f}",flush=True)
