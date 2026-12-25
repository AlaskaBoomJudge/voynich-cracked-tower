"""Voynich: many more fakes, all N, plus the word-pair number. args: block drop nfakes"""
import sys;sys.path.insert(0,"subject/attack_skeleton")
from fast import *
from multiprocessing import Pool
bl,dr,nf=sys.argv[1],sys.argv[2]=="1",int(sys.argv[3])
def one(a): P,k,s=a;r=np.random.default_rng(s);d=stats(FK[k](P,r),r,block=bl,drop=dr);return k,[d[q] for q in KEY]
if __name__=="__main__":
    V=pickle.load(open("subject/skeleton/voy.pkl","rb"))
    with Pool(3) as p:
        for i,(s,P) in enumerate(V.items()):
            d=stats(P,np.random.default_rng(1),K=1000,block=bl,drop=dr);print("\n==",s,nw(P),"block",bl,"drop ends",dr)
            F={k:[] for k in FK}
            for k,x in p.imap_unordered(one,[(P,k,777000+10000*i+1000*j+q) for j,k in enumerate(FK) for q in range(nf)],chunksize=10):F[k].append(x)
            for j,q in enumerate(KEY): print(f"{q:9s} real {d[q]:.2f} |"," ".join(f"{k} {np.median([x[j] for x in L]):.2f} p={(1+sum(x[j]>=d[q] for x in L))/(1+len(L)):.4f}" for k,L in F.items()),flush=True)
            X,E=d["_pair50"];Z=(X-E)/np.sqrt(np.maximum(E,.5));o=np.argsort(-Z.ravel())[:12];w=d["_top"];print(" strongest pairs"," ".join(f"{w[k//50]}.{w[k%50]}({X.ravel()[k]}/{E.ravel()[k]:.1f})" for k in o),flush=True)
