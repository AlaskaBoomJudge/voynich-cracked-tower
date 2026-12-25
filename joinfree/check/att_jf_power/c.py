from core import *; import core
from ab import make,HB,O,hash_
from multiprocessing import Pool
B={}
for k,v in T.items():
    if not k.startswith(("Voynich","seam","selfcopy")): B[k]=fl(v)
for k,v in G.items():
    if k!="naibbe": B["modern/"+k]=fl(v)
for k,v in M.items():
    if not k.startswith(("latin_bacon","latin_herb","latin_mich","latin_plat","latin_torr")): B[k]=v
for k in B: T["B|"+k]=[B[k]]
def ph(w,n):
    c=collections.Counter(zip(*[w[i:] for i in range(n)])); m=np.zeros(len(w),bool)
    for i in range(len(w)-n+1):
        if c[tuple(w[i:i+n])]>1: m[i:i+n]=1
    return 100*m.mean()
def job(a):
    k,n=a; L=make(k,"B|"+n,1); r=run(L); return a,r["K"],r["var"],r["z"]
if __name__=="__main__":
    J=[(k,n) for n in B for k in("own1","own7","own7 habits","stock5 habits")]
    with Pool(5) as p: R=p.map(job,J,chunksize=1)
    pickle.dump(R,open("c.pkl","wb")); D={(a[1],a[0]):(z[0],z[3]) for a,K,v,z in R}; rows=[]
    for n in B:
        w=B[n][:21700]; c=collections.Counter(w); rows.append((ph(w,3),n,len(w),len(c),100*sum(v for _,v in c.most_common(100))/len(w),[D[n,k] for k in("own1","own7","own7 habits","stock5 habits")]))
    rows.sort(reverse=True)
    print("share of text inside a 3-word phrase that comes twice | words kinds cover100 | rep/grp for own1, own7, own7 habits, stock5 habits")
    for r in rows: print(f"{r[0]:5.1f}% {r[1][:44]:44s} {r[2]} {r[3]:5d} {r[4]:4.1f}% | "+" | ".join(f"{x:5.1f} {y:5.1f}" for x,y in r[5]))
    A=np.array([[y for _,y in r[5]] for r in rows]); Q=np.array([[x for x,_ in r[5]] for r in rows]); from scipy.stats import spearmanr
    fresh=np.array([r[1] in FR.values() for r in rows]); ger=np.array(["German" in r[1] or "Dutch" in r[1] or "german" in r[1] for r in rows])
    for i,k in enumerate(("own1","own7","own7 habits","stock5 habits")):
        print(k,"n",len(rows),"grp>3",(A[:,i]>3).sum(),"grp<2",(A[:,i]<2).sum(),"rep<2.8",(Q[:,i]<2.8).sum(),"both",((Q[:,i]<2.8)&(A[:,i]<2)).sum(),"spearman phrase",round(spearmanr([r[0] for r in rows],A[:,i])[0],2),"kinds",round(spearmanr([r[3] for r in rows],A[:,i])[0],2),"| German/Dutch median",np.median(A[ger,i]).round(1),(A[ger,i]>3).sum(),ger.sum(),"others",np.median(A[~ger,i]).round(1),(A[~ger,i]>3).sum(),(~ger).sum())
