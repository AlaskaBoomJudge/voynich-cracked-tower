"""books: same numbers; plain, and wearing the Voynich section's own words (rank for rank), so edges and shared endings are the Voynich's; also grammar v content words"""
import sys;sys.path.insert(0,"subject/attack_skeleton")
from fast import *
from multiprocessing import Pool
def dress(P,V):
    a=[w for w,_ in Counter(flat(P)).most_common()];b=[w for w,_ in Counter(flat(V)).most_common()];m={}
    for i,w in enumerate(a): x=b[i%len(b)];k=i//len(b);m[w]=x[:1]+"%d"%k*(k>0)+x[1:]
    return [[([m[w] for w in l[0]],)+tuple(l[1:]) for l in p] for p in P]
def job(a):
    n,w,l,s,mode,V,seed=a;r=np.random.default_rng(seed);S=SH[s];k=nw(S);st=int(r.integers(max(1,len(w)-k+1)));P=pour(S,w[st:st+k]);gc=None
    y=np.array([x in FW[l] for x in [q for q,_ in sorted(Counter(flat(P)).items(),key=lambda x:(-x[1],x[0]))][:50]])
    if mode=="messy": P=messy(P,r)[0]
    if mode=="dressed": P=dress(P,V)
    if mode=="messy dressed": P=dress(messy(P,r)[0],V)
    d=stats(P,r)
    if mode=="plain": gc=[np.mean(d[z][q]**2) for z in("zN50","zP50") for q in(y,~y)]
    F={f:[stats(FK[f](P,r),r,Ns=(50,)) for _ in range(20)] for f in("copyhard","seam","page8")};o={}
    for q in("linkN50","linkP50","PAIR50"):
        ok=[];
        for f in F: v=np.array([x[q] for x in F[f]]);ok.append((d[q]-v.mean())/v.std()>2.5 and d[q]>v.max())
        o[q]=(all(ok),ok[1],d[q]/np.median([x[q] for x in F["seam"]]),d[q])
    return n,s,mode,o,gc
if __name__=="__main__":
    V=pickle.load(open("subject/skeleton/voy.pkl","rb"));MO=("plain","dressed","messy dressed")
    J=[(n,tok(v[0]),v[1],s,m,V[s],5000+i*100+j*10+k) for i,(n,v) in enumerate(T12.items()) for j,s in enumerate(SH) if s!="2B plants" for k,m in enumerate(MO)]
    with Pool(3) as p:R=list(p.imap_unordered(job,J))
    pickle.dump(R,open("subject/attack_skeleton/a2b.pkl","wb"))
    for s in [x for x in SH if x!="2B plants"]:
        for m in MO:
            X=[o for n,ss,mm,o,g in R if ss==s and mm==m];print(f"{s} {m:14s}"," | ".join(f"{q} pass all {sum(o[q][0] for o in X)} beats seam {sum(o[q][1] for o in X)} of 12, ratio "+"/".join(f"{x:.2f}" for x in np.percentile([o[q][2] for o in X],[0,50,100])) for q in("linkN50","linkP50","PAIR50")),flush=True)
        G=np.array([g for n,ss,mm,o,g in R if ss==s and g]);print("   mean z2, before-rarer grammar/content, after-rarer grammar/content",np.median(G,0).round(2))
