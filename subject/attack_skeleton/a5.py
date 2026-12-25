"""how much ordinary text would still show? books (plain, clean spelling) with a share of word places shuffled among themselves; same bar as power.py"""
import sys;sys.path.insert(0,"subject/attack_skeleton")
from fast import *
from multiprocessing import Pool
def job(a):
    n,w,s,f,seed=a;r=np.random.default_rng(seed);S=SH[s];k=nw(S);st=int(r.integers(max(1,len(w)-k+1)));P=pour(S,w[st:st+k])
    x=np.array(flat(P),object);i=np.where(r.random(len(x))<f)[0];x[i]=x[r.permutation(i)];P=pour(S,list(x))
    d=stats(P,r,Ns=(50,));o={}
    F=[[stats(FK[g](P,r),r,Ns=(50,)) for _ in range(20)] for g in("copyhard","seam","page8")]
    for q in("linkN50","linkP50"):
        o[q]=all((d[q]-np.mean(v))/np.std(v)>2.5 and d[q]>max(v) for v in [[x[q] for x in L] for L in F]),d[q]/np.median([x[q] for x in F[1]])
    return s,f,o
if __name__=="__main__":
    J=[(n,tok(v[0]),s,f,9000+i*100+j*10+int(4*f)) for i,(n,v) in enumerate(T12.items()) for j,s in enumerate(SH) if s!="2B plants" for f in(.25,.5,.75)]
    with Pool(3) as p:R=p.map(job,J,chunksize=1)
    for s in SH:
        for f in(.25,.5,.75):
            X=[o for a,b,o in R if a==s and b==f]
            if X: print(s,"shuffled",f," | ".join(f"{q} pass {sum(o[q][0] for o in X)} ratio "+"/".join(f"{z:.2f}" for z in np.percentile([o[q][1] for o in X],[0,50,100])) for q in("linkN50","linkP50")),"| either passes",sum(o["linkN50"][0] or o["linkP50"][0] for o in X))
