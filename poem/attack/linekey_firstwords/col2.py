from load import *
from col import col
# 1 why ~3
print("== why: first words, non-top lines")
for t,f in(("ZL",ZL),("IT",IT)):
    for h in("1","2","3","23"):
        P=voy(f,h); C=[[l[0][0] for l in p if not l[1] and len(l[0])>3] for p in P]; w=[x for p in C for x in p]; g=np.repeat(np.arange(len(C)),[len(p) for p in C]); n=len(w); i=np.flatnonzero(g[:-1]==g[1:]); c,k=codes(w); s,ks=codes([x[0] for x in w]); e,_=codes([x[1:] for x in w])
        def sc(q):
            a=c[q]; b=s[q]; x,y=a[i],a[i+1]; u=np.unique((x.astype(np.int64)*k+y)[x!=y],return_counts=True)[1]; return (u*(u-1)//2).sum(),(x==y).sum(),(b[i]==b[i+1]).sum(),mi(b[i],ks,b[i+1],ks)
        T=np.array(sc(np.arange(n))); N=np.array([sc(shuf(g,n)) for _ in range(600)]); z=(T-N.mean(0))/N.std(0)
        gs=codes(list(zip(g,s)))[0]
        # keep each line's first sign, permute the words among lines of the page that share it
        def keep():
            q=np.empty(n,int); o=np.argsort(gs,kind="stable"); q[o]=o[shuf(gs[o],n)] ; return q
        M=np.array([sc(keep()) for _ in range(600)]); print(t,h,"returning pairs z %.1f | identical neighbours seen %d exp %.1f z %.1f | same first sign seen %d exp %.1f z %.1f | first sign chain z %.1f | returning pairs when first signs are kept: mean %.1f z %.1f p %.3f"%(z[0],T[1],N[:,1].mean(),z[1],T[2],N[:,2].mean(),z[2],z[3],M[:,0].mean(),(T[0]-M[:,0].mean())/M[:,0].std(),(1+(M[:,0]>=T[0]).sum())/601),flush=True)
# 2 homophones, fillers
print("== power of column test; 12 stretches each; median z, share above 4, share above 3")
for h in("1","2","23"):
    P=voy(ZL,h); cols=[[0]*sum(not l[1] and len(l[0])>3 for l in p) for p in P]; cols=[c for c in cols if c]; n=sum(map(len,cols))
    for lang in("latin","italian","german"):
        t=[x for l in open(f"../recut/texts/{lang}_clean.txt",encoding="utf8") for x in l.split()]; out=[]
        for lab,hm,fl,let in(("plain",1,0,0),("2 sp",2,0,0),("3 sp",3,0,0),("4 sp",4,0,0),("fill10%",1,.1,0),("fill20%",1,.2,0),("fill30%",1,.3,0),("fill50%",1,.5,0),("2 sp+fill20%",2,.2,0),("letters 5 sp",5,0,1),("letters 10 sp",10,0,1),("letters 20 sp",20,0,1)):
            r=[]
            for _ in range(12):
                a=int(rng.integers(0,len(t)-n-1)); u=t[a:a+n]; u=[x for w in u for x in w][:n] if let else u; u=[f"{x}#{rng.integers(hm)}" for x in u]
                # fillers are drawn from the same words, so frequency does not betray them
                it=iter(u); v=[u[rng.integers(n)] if rng.random()<fl else next(it) for _ in range(n)]; o=[];i=0
                for c in cols: o.append(v[i:i+len(c)]); i+=len(c)
                r.append(col(o,60)[2])
            r=np.array(r); out.append(f"{lab} {np.median(r):.1f} ({(r>4).mean():.2f},{(r>3).mean():.2f})")
        print(h,lang,n," | ".join(out),flush=True)
