from base import *
rng=np.random.default_rng(9)
for f in("ZL","IT"):
    b=Bk(f); kinds=defaultdict(list)
    for n,L in b.P: kinds[n].append(("text",L))
    for n,L in b.O: kinds[n].append(("labels/rings",L))
    U=[(n,t,flat(L)) for n,v in kinds.items() for t,L in v]; U=[u for u in U if len(u[2])>=30]
    for vn,keep in(("all words",lambda w:1),("no al-words",lambda w:"al" not in w)):
        F=lambda ws:[w for w in ws if keep(w)]
        leaf=pairs(F(b.r+b.v)); book=pairs(F([w for n in b.pg if n not in LEAF for w in b.pg[n]])); R=[]
        def sc(x,m,bk):
            V=set(bk)|set(m)|set(x); nb,nm=sum(bk.values()),sum(m.values()); pb=lambda k:(bk.get(k,0)+.5)/(nb+.5*len(V)); S=60
            return sum(c*np.log2((m.get(k,0)+S*pb(k))/(nm+S)/pb(k)) for k,c in x.items())/sum(x.values())
        for n,t,ws in U:
            if n in LEAF: continue
            x=pairs(F(ws)); bk=book-x if t=="text" else book; R.append((sc(x,leaf,bk),n,t,len(ws),grp(n)))
        R.sort(reverse=True); print(f"\n== {f} nearest to the leaf, {vn} (bits gained per sign pair; leaf front from back {sc(pairs(F(b.r)),pairs(F(b.v)),book):+.3f}, back from front {sc(pairs(F(b.v)),pairs(F(b.r)),book):+.3f})")
        for r in R[:14]: print("  %+.3f %-7s %-12s %4d words %s"%r)
        for i,r in enumerate(R):
            if r[1] in("f1r","f57r","f57v","f65v","f66r","f66v"): print("     rank %d of %d: %+.3f %s %s %d"%(i+1,len(R),*r[:4]))
        G=defaultdict(list); [G[r[4] if r[2]=="text" else "labels "+r[4]].append(r[0]) for r in R]; print("  group medians",{k:(round(float(np.median(v)),3),len(v)) for k,v in G.items() if len(v)>1})
    # windows
    seq=[]; 
    for t,PP in(("text",b.P),("labels/rings",b.O)):
        for n,L in PP:
            for li,(q,_,_) in enumerate(L):
                for w in q:
                    if "?" not in w: seq.append((n,t,"al" in w,(grp(n),meta[n]["I"],t),li+1))
    leafm=np.array([s[0] in LEAF for s in seq]); x=np.array([s[2] for s in seq],float); g=np.unique([str(s[3]) for s in seq],return_inverse=True)[1]; tx=np.array([s[1]=="text" for s in seq])
    for W in(40,100):
        roll=lambda v:np.convolve(v,np.ones(W),"valid")/W
        lo=roll(leafm.astype(float)); a=roll(x); inl=a[lo==1]; free=lo==0; mx=[]
        same=np.convolve(tx.astype(float),np.ones(W),"valid"); free&=(same==0)|(same==W)
        idx=[np.where(g==k)[0] for k in range(g.max()+1)]
        for _ in range(1000):
            y=x.copy()
            for i in idx: y[i]=x[rng.permutation(i)]
            mx.append(roll(y)[free].max())
        print(f"\n{f} windows of {W}: leaf {inl.min():.2f} to {inl.max():.2f}; chance maximum elsewhere 95th {np.percentile(mx,95):.2f} (median {np.median(mx):.2f})")
        c=np.where(free,a,0); 
        for _ in range(9):
            i=int(np.argmax(c)); print("   %.2f %s line %d to %s line %d %s %s"%(c[i],seq[i][0],seq[i][4],seq[i+W-1][0],seq[i+W-1][4],seq[i][1],"SAME HABIT" if c[i]>=inl.min() and c[i]>np.percentile(mx,95) else "above chance" if c[i]>np.percentile(mx,95) else "")); c[max(0,i-W):i+W]=0
    al=sorted([(100*np.mean(["al" in w for w in ws]),n,t,len(ws)) for n,t,ws in U],reverse=True)[:9]; print("page shares:",[(round(a),n,t,k) for a,n,t,k in al])
    un=sorted([(100*np.mean([len(re.findall("[ao][lr]",w)) for w in ws]),n,t,len(ws)) for n,t,ws in U],reverse=True)[:9]; print("L-units per 100 words:",[(round(a),n,t,k) for a,n,t,k in un]); tw=sorted([(100*np.mean([len(re.findall("[ao][lr]",w))>1 for w in ws]),n,t,len(ws)) for n,t,ws in U],reverse=True)[:9]; print("words with 2+ units %:",[(round(a,1),n,t,k) for a,n,t,k in tw])
