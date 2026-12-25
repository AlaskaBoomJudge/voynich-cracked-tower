from base import *
rng=np.random.default_rng(5)
def feats(ws):
    n=len(ws); F=Counter()
    for w in ws:
        F["word "+w]+=1
        for a,b in zip("^"+w,w+"$"): F["pair "+a+b]+=1
        F["start "+w[:2]]+=1; F["end "+w[-2:]]+=1
        for x in("al","ed"): F["has "+x]+=x in w
    return {k:100*v/n for k,v in F.items()}
B={f:Bk(f) for f in("ZL","IT")}
def firm(x,y,R):
    K={k for z in [x,y]+R for k in z}; o={}
    for k in K:
        r=[z.get(k,0) for z in R]; a,b=x.get(k,0),y.get(k,0)
        if min(a,b)>max(r): o[k]=(a,b,np.mean(r),min(r),max(r),1)
        elif max(a,b)<min(r): o[k]=(a,b,np.mean(r),min(r),max(r),-1)
    return o
z=B["ZL"]; print({k:(len(v),len(v[0])) for k,v in z.blocks.items()})
for g in("A1","S3"):
    O=[firm(feats(b.r),feats(b.v),[feats(x) for x in b.blocks[g]]) for b in B.values()]
    K=[k for k in O[0] if k in O[1] and O[1][k][5]==O[0][k][5]]
    bl=[feats(x) for x in z.blocks[g]]; ch=[len(firm(bl[i],bl[i+1],bl[:i]+bl[i+2:])) for i in range(len(bl)-1)]
    print(f"\n== against {g}: firm {len(K)} (ZL {len(O[0])}); neighbour block pairs give mean {np.mean(ch):.1f}, max {max(ch)}")
    for s in(1,-1):
        print("MORE" if s>0 else "LESS")
        for k in sorted([k for k in K if O[0][k][5]==s],key=lambda k:-abs(sum(O[0][k][:2])/2-O[0][k][2]))[:32]: print("  %-14s front %5.1f back %5.1f | ref mean %5.1f range %.1f-%.1f"%((k,)+O[0][k][:5]))
# key rates
print("\nrates per 100 words")
KS=["has al","has ed","pair al","pair ar","pair ol","pair or","pair ai","pair am","pair od","pair eo","pair dy","pair ly","pair ee","end al","end ly","end ol","end or","end ar","end ey","end dy","start qo","start Co","start l","pair ^l","pair ^q","pair ^C","pair ^S"]
gs=["A1","S3","B2herb","B2bath","B3herb","H4","H5"]; print("%-10s"%"",*["%7s"%x for x in ["front","back"]+gs])
cols=[feats(z.r),feats(z.v)]+[feats(z.ref([g])) for g in gs]
for k in KS: print("%-10s"%k,*["%7.1f"%c.get(k,0) for c in cols])
print("what follows a (share %):"); 
for nm,ws in [("front",z.r),("back",z.v)]+[(g,z.ref([g])) for g in gs]:
    c=Counter(b for w in ws for a,b in zip(w,w[1:]+"$") if a=="a"); t=sum(c.values()); cc=Counter(a for w in ws for a in w); print(" %-7s"%nm,{k:round(100*v/t) for k,v in c.most_common(6)},"a per 100 signs %.1f, o %.1f, l %.1f, r %.1f"%tuple(100*cc[x]/sum(cc.values()) for x in "aolr"))
# steadiness
for f,b in B.items():
    W=[]; par=0
    for n in LEAF:
        for li,(q,top,end) in enumerate(b.L[n]):
            if top: par+=1; lp=0
            g=[x for x in q]; 
            for j,w in enumerate(g):
                if "?" in w: continue
                pos=0 if j==0 else 3 if j==len(g)-1 else 1 if j==1 else 2
                W.append(("al" in w,n=="f58v",par,(n,li),pos,lp==0,end,len(W),w))
            lp+=1
    x=np.array([w[0] for w in W],float); lab=lambda i:np.unique([str(w[i]) for w in W],return_inverse=True)[1]
    def chi(x,l): m=np.bincount(l); return ((np.bincount(l,x)-m*x.mean())**2/m).sum()/(x.mean()*(1-x.mean()))
    t=np.arange(len(x)); T={"front v back":lambda x,l=lab(1):chi(x,l),"paragraph":lambda x,l=lab(2):chi(x,l),"line":lambda x,l=lab(3):chi(x,l),"slope":lambda x:abs(np.corrcoef(x,t)[0,1]),"place in line":lambda x,l=lab(4):chi(x,l),"top line of paragraph":lambda x,l=lab(5):chi(x,l),"last line of paragraph":lambda x,l=lab(6):chi(x,l),"next word alike":lambda x:abs(np.corrcoef(x[1:],x[:-1])[0,1])}
    print("\nsteadiness",f,len(x),"al share",x.mean().round(3))
    S={k:[] for k in T}
    for _ in range(5000):
        y=rng.permutation(x)
        for k in T: S[k].append(T[k](y))
    for k in T: print("  %-22s p %.3f"%(k,(np.sum(np.array(S[k])>=T[k](x)-1e-9)+1)/5001))
    for i,nm in((2,"paragraph"),(4,"place 1st 2nd mid last"),(5,"top line")): l=lab(i); print("  ",nm,[(int(np.sum(l==k)),round(100*x[l==k].mean())) for k in range(l.max()+1)])
    ls=[(np.mean([w[0] for w in W if w[3]==k])) for k in dict.fromkeys(w[3] for w in W)]; print("   lines with no al word:",sum(v==0 for v in ls),"of",len(ls)," corr",np.corrcoef(x,t)[0,1].round(3))
