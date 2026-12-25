from common import *
for f in RX: w,st=book(f); d=np.diff(st) if len(st)>1 else [0]; print(f"{f:60s} {len(w)} words {len(st)} chapters median {np.median(d):.0f}, >=250 words: {(np.array(d)>=250).sum()}")
r,b=cl(Q,500); print("repeat of cliff2 on scribes 2+3: cliff %.2f [%.2f %.2f] fade %.2f [%.2f %.2f] S %.3f D %.3f"%(r[2],*b[:,2],r[3],*b[:,3],r[0],r[1]))
row("VOYNICH 2+3",[Q]); row("VOYNICH 1",[[p for p in P if meta[p[0]].get("H")=="1"]])
def det(T,name,B=400):
    C=chunks(T,c=Fe(T)); n=len(C); X=np.array([z[5] for z in C]); g=np.array([z[1] for z in C]); w=np.array([z[6] for z in C],float)
    for a in set(g): m=g==a; X[m]-=(X[m]*w[m,None]).sum(0)/w[m].sum()
    X/=60; cnt=Counter(z[0] for z in C); pr=[]
    for a in range(n):
        for b in range(a+1,min(n,a+16)):
            if C[b][0]>C[a][0]+1 or g[a]!=g[b]: break
            na,nb=T[C[a][0]][0],T[C[b][0]][0]; la,lb=re.match(r"f(\d+)",na)[1],re.match(r"f(\d+)",nb)[1]; sa,sb=C[a][2],C[b][2]
            ty="same par" if C[a][0]==C[b][0] and C[a][4]==C[b][4] else "same page" if C[a][0]==C[b][0] else "leaf turn" if la==lb else "facing same sheet" if sa==sb else "facing" if int(lb)==int(la)+1 else "gap"
            pr.append((ty,b-a,(X[a]*X[b]).mean(),sa,min(cnt[C[a][0]],cnt[C[b][0]]),g[a]))
    out={}
    for ty in("same par","same page","leaf turn","facing","facing same sheet","gap"):
        s=[]
        for lo,hi in((1,1),(2,2),(3,3),(4,6),(7,15)):
            v=[1000*x[2] for x in pr if x[0]==ty and lo<=x[1]<=hi]; s.append(f"{np.mean(v):6.0f} ({len(v):4d}, se {np.std(v)/max(1,len(v))**.5:3.0f})" if v else "   -")
        print(name,f"{ty:18s}"," ".join(s))
    v=lambda f:np.mean([1000*x[2] for x in pr if f(x)] or [np.nan]); sp=lambda x:x[0].startswith("same")
    print(name,"pages>=6 chunks only: same page d1 %.0f d2-3 %.0f d4-6 %.0f d7+ %.0f | turn d1-3 %.0f d4-6 %.0f d7+ %.0f"%tuple([v(lambda x:sp(x) and x[4]>=6 and lo<=x[1]<=hi) for lo,hi in((1,1),(2,3),(4,6),(7,15))]+[v(lambda x:not sp(x) and x[4]>=6 and lo<=x[1]<=hi) for lo,hi in((1,3),(4,6),(7,15))]))
print("likeness x1000 by distance 1 | 2 | 3 | 4-6 | 7-15 chunks")
det(Q,"2+3"); det([p for p in Q if meta[p[0]]["I"]=="S"],"stars"); det([p for p in Q if meta[p[0]]["I"]=="B"],"bath ")
