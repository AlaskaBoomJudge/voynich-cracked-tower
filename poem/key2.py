from four import *
def key2(P,K=200,R=8):
    L=[];g=0;G=[]
    for p in P:
        run=[]
        for l in p+[None]:
            if l is None or l[1]:
                for i in range(0,len(run),R):
                    if len(run[i:i+R])>1: L+=run[i:i+R]; G+=[g]*len(run[i:i+R]); g+=1
                run=[]
            elif len(l[0])>4: run.append(l[0])
    G=np.array(G); f,nf=codes([l[0][0] for l in L]); W=[x for l in L for x in l[2:]]; c=Counter(W); own=np.repeat(np.arange(len(L)),[len(l)-2 for l in L]); m=np.array([c[x]>=8 for x in W]); own=own[m]; w,nw=codes([x for x in W if c[x]>=8]); prev=own-1; ok=(prev>=0)&(G[np.maximum(prev,0)]==G[own])
    s=lambda q:(mi(f[q][own],nf,w,nw),mi(f[q][prev[ok]],nf,w[ok],nw)); t=np.array(s(np.arange(len(L)))); N=np.array([s(shuf(G,len(L))) for _ in range(K)]); return (t-N.mean(0))/N.std(0)
if __name__=="__main__":
    good=True
    for h in("1","23"):
        P=voy("zl/ZL3b-n.txt",h); src=[x for l in open(f"../recut/texts/seam_ZL_{h}_1.txt",encoding="utf8") for x in l.split()]; print("practice, scribe",h)
        for st in(0,1,.5,.2):
            r=np.array([key2(plant(P,src,st),100) for _ in range(10)]); print("  strength",st," ".join(f"{a:.1f}({b:.1f})" for a,b in r),flush=True)
            if st==0 and (r>=3).any(): print("   unkeyed run at or above 3")
            if st==.5 and (r[:,0]>4).sum()<8: good=False
    print("practice passed:",good)
    if good:
        for t,f in(("ZL","zl/ZL3b-n.txt"),("IT","../../replication/IT2a-n.txt")):
            for h in("1","23","2","3"): a,b=key2(voy(f,h),1000); print(f"Voynich {t} scribe {h}: own line {a:.1f}, next line {b:.1f}",flush=True)
