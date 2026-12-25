from real import *
from collections import defaultdict
P=[p for p,_ in PG if p in B and meta.get(p,{}).get("H") in("1","2","3") and meta[p].get("I") in tuple("HBSPT")]
def lines(b):
    L=[];mh=np.median([q[4] for q in b])
    for q in b:
        if L and q[1]>L[-1][-1][1] and abs((q[2]+q[4]/2)-(L[-1][-1][2]+L[-1][-1][4]/2))<1.0*mh: L[-1].append(q)
        else: L.append([q])
    return [l for l in L if len(l)>=4]
D=defaultdict(list)
for h in "123":
    S=defaultdict(list); G={}
    for p in P:
        if meta[p]["H"]!=h: continue
        L=lines(B[p]); mu=np.mean([colour(q[0]) for l in L for q in l],0) if L else 0; G[p]=(L,mu)
        for l in L:
            for j,q in enumerate(l): S[min(j,3),min(len(l)-1-j,3)].append(np.array(colour(q[0]))-mu)
    M={k:np.mean(v,0) for k,v in S.items()}
    rows=[]
    for p,(L,mu) in G.items():
        if len(L)<4: continue
        ww=np.median([q[3] for l in L for q in l]); hh=np.median([L[i+1][0][2]-L[i][0][2] for i in range(len(L)-1)])
        R=[[((np.array(colour(q[0]))-mu-M[min(j,3),min(len(l)-1-j,3)])/60,(q[1]+q[3]/2)/ww,q[1]/ww,(q[1]+q[3])/ww,j,q[2]) for j,q in enumerate(l)] for l in L]
        v=np.mean([x[0]@x[0]/3 for l in R for x in l])
        for i in range(len(R)):
            for dy in range(1,5):
                if i+dy>=len(R) or not .5*dy*hh<R[i+dy][0][5]-R[i][0][5]<1.6*dy*hh: continue
                for a in R[i]:
                    for b in R[i+dy]:
                        ov=min(a[3],b[3])-max(a[2],b[2]); dx=abs(a[1]-b[1]); k=0 if dx<.5 else 1 if dx<1.5 else 2 if dx<3 else 3 if dx<5 else 4
                        rows.append((p,dy,k,a[4]==b[4],(a[0]@b[0])/3/v))
    pg=sorted({r[0] for r in rows}); ix={p:i for i,p in enumerate(pg)}; r=np.array([(ix[a],b,c,d,e) for a,b,c,d,e in rows]); n=len(pg)
    def tab_(w): W=w[r[:,0].astype(int)]; return np.array([[ (W*r[:,4]*(m:=(r[:,1]==dy)&(r[:,2]==k))).sum()/max(1,(W*m).sum()) for k in range(5)] for dy in(1,2,3,4)]+[[(W*r[:,4]*(m:=(r[:,1]==1)&(r[:,2]==k)&(r[:,3]==s))).sum()/max(1,(W*m).sum()) for k,s in((0,1),(0,0),(1,1),(1,0),(2,0))]])
    t=100*tab_(np.ones(n)); bt=100*np.array([tab_(np.bincount(rng.integers(0,n,n),minlength=n).astype(float)) for _ in range(300)]); dd=bt[:,0,0]-bt[:,0,1:3].mean(1); print(f"scribe {h}, {n} pages. columns: overhead, one word aside, two, four, far")
    for i in range(4): print(f"  {i+1} line(s) above",t[i].round(1),"+-",bt[:,i].std(0).round(1))
    print("  overhead minus 1-2 words aside: %.1f [%.1f, %.1f]"%(t[0,0]-t[0,1:3].mean(),*np.percentile(dd,[2.5,97.5]))," | line above, overhead & same count %.1f, overhead & other count %.1f, aside & same count %.1f, aside & other %.1f"%tuple(t[4,:4]),flush=True)
    D[h]=t[:4].tolist()
json.dump(D,open("pixels/overhead.json","w"))
