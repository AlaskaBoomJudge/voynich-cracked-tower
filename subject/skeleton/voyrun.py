import os;os.environ["OMP_NUM_THREADS"]="1"
import sys;sys.path.insert(0,"subject/skeleton")
from model import *
from multiprocessing import Pool
FK={"deal":deal,"copy":copychange,"copy hard":lambda P,r:copychange(P,r,.85,.15),"chain":chain,"seam":seam,"seam+page":lambda P,r:seam(P,r,.4),"seam+page8":lambda P,r:seam(P,r,.8)}
def one(a):
    P,k,seed=a;r=np.random.default_rng(seed);d=behave(FK[k](P,r),50,r);return k,tstats(d,pred(MO,d["X"][:,:10]))
TR=pickle.load(open("subject/skeleton/dev.pkl","rb"));MO=train(TR,list(range(10)),50)
if __name__=="__main__":
    V=voy();r=np.random.default_rng(0);KQ=("count","linkN1","linkP1","linkN2","linkP2","sdclump","sdnb","sdpb","cover")
    pickle.dump(V,open("subject/skeleton/voy.pkl","wb"))
    with Pool(3) as p:
        for i,(s,P) in enumerate(V.items()):
            if len(sys.argv)>1 and i!=int(sys.argv[1]): continue
            d=behave(P,50,r,K=400);pr=pred(MO,d["X"][:,:10]);t=tstats(d,pr);print("\n==",s,{q:round(float(t[q]),2) for q in KQ})
            F_={k:[] for k in FK}
            for k,x in p.imap_unordered(one,[(P,k,10000*i+100*j*3+q+7) for j,k in enumerate(FK) for q in range(200)],chunksize=10): F_[k].append(x)
            for k,L in F_.items(): print(f"  {k:11s}"," ".join(f"{q} {np.median([x[q] for x in L]):.2f} p={(1+sum(x[q]>=t[q] for x in L))/201:.3f}" for q in KQ[:3]+KQ[5:8]),flush=True)
            sm={q:np.median([x[q] for x in F_["seam"]]) for q in("linkN1","linkP1")};print("  ratio to join-only fake",{q:round(t[q]/v,2) for q,v in sm.items()})
            for N in(30,100): e=tstats(behave(P,N,r));print("  N",N,round(e["linkN1"],2),round(e["linkP1"],2))
            o=np.argsort(-pr);print("  words (score, z blank after, z blank before, page clump):"," ".join(f"{d['top'][j]}({pr[j]:.2f},{d['zn1'][j]:+.1f},{d['zp1'][j]:+.1f},{d['X'][j,0]:+.1f})" for j in o),flush=True)
