from base import *
from map_f import mix
from swap import rep,XT,pset,vec,jsm,plant
rng=np.random.default_rng(8)
AK=["A1"];BK=["S3","B2herb","B2bath","B2other","B3herb","H5"]
for f in("ZL","IT"):
    b=Bk(f)
    print("\n==",f,"distance to best A-B mixture, blocks thinned to the leaf's word count")
    for vn,keep in(("all words",lambda w:1),("no al-words",lambda w:"al" not in w),("no al- or ar-words",lambda w:"al" not in w and "ar" not in w),("no words with al ar ol or",lambda w:not re.search("[ao][lr]",w))):
        F=lambda ws:[w for w in ws if keep(w)]
        for fn,nm in((pairs,"pairs"),(Counter,"words")):
            At,Bt=fn(F(b.ref(AK))),fn(F(b.ref(BK))); o=[]
            for ws in(b.r,b.v):
                x=F(ws); M=[]
                for k in AK+BK:
                    for i,bl in enumerate(b.blocks[k]):
                        z=F(bl); q=fn(z); n=min(len(z),len(x)); s=[z[j] for j in rng.permutation(len(z))[:n]]; A,B=(At-q,Bt) if k in AK else (At,Bt-q); M.append(mix(fn(s),A,B)[0])
                d=mix(fn(x),At,Bt)[0]; o.append("%d words %.3f (ordinary 95th %.3f, max %.3f; beats %.0f%%)"%(len(x),d,np.percentile(M,95),max(M),100*np.mean(np.array(M)<d)))
            print("  %-26s %-5s front %s | back %s"%(vn,nm,*o))
# any blend of swaps
def blend(tr,te,srcs,ref,X):
    p=pairs(ref); has=[w for w in tr if any(s in w for s in srcs)]; C=[]
    def h(w,s,x,pl): return rep(w,s,x,pl)
    R=[(s,x,pl) for s in srcs for x in X if x!=s for pl in("any","end","mid")]
    def mats(ws):
        no=pairs([w for w in ws if not any(s in w for s in srcs)]); hs=[w for w in ws if any(s in w for s in srcs)]; return no,[pairs(hs)]+[pairs([h(w,*r) for w in hs]) for r in R]
    (n1,c1),(n2,c2)=mats(tr),mats(te); ix={k:i for i,k in enumerate(set(p)|set(n1)|set(n2)|{k for c in c1+c2 for k in c})}; q=vec(ix,p); q/=q.sum()
    N1,N2=vec(ix,n1),vec(ix,n2); M1=np.array([vec(ix,c) for c in c1]); M2=np.array([vec(ix,c) for c in c2]); w=np.ones(len(M1))/len(M1)
    f0=lambda w:jsm((N1+w@M1)[None],q)[0]; st=5.; cur=f0(w)
    for _ in range(800):
        v=N1+w@M1; P=v/v.sum(); g=.5*np.log2(np.maximum(P/((P+q)/2+1e-15),1e-3)); g=(M1@g-(P@g)*M1.sum(1))/v.sum()
        while st>1e-4:
            z=w*np.exp(-st*(g-g.min())); z/=z.sum(); n=f0(z)
            if n<=cur: break
            st/=2
        if st<=1e-4: break
        w,cur=z,n; st*=1.5
    J=lambda N,M,w:jsm((N+w@M)[None],q)[0]; e=np.eye(len(w))[0]; t=np.argsort(-w)[:6]
    return J(N1,M1,e),J(N1,M1,w),J(N2,M2,e),J(N2,M2,w),[(("keep",) if i==0 else R[i-1])+(round(float(w[i]),2),) for i in t]
b=Bk("ZL"); X=list(dict.fromkeys(pset(b.ref(["A1","S3"]))+XT))
print("\n== any blend of swaps (sign pairs). fitted before>after | judged before>after")
half=b.blocks["A1"][4:16]+b.blocks["S3"][4:16]
for g,ref in(("A1",b.ref(["A1"])),("S3",b.ref(["S3"])),("half A half stars",[w for z in half for w in z])):
    for srcs in(["al"],["al","ar"]):
        for nm,tr,te in(("judge front",b.v,b.r),("judge back",b.r,b.v)):
            r=blend(tr,te,srcs,ref,X); print(" ",g,srcs,nm,"%.3f>%.3f | %.3f>%.3f"%r[:4],r[4])
for g in("A1","S3"):
    o=[js(pairs(z),pairs(b.ref([g],{(g,i)}))) for i,z in enumerate(b.blocks[g])]; print("  ordinary",g,"90th pct %.3f max %.3f"%(np.percentile(o,90),max(o)))
    d=[]
    for i in range(0,len(b.blocks[g])-1,3):
        a,c=[z for z in b.blocks[g][i:i+2]]
        for x in(("ol","or") if g=="A1" else ("ed","ar")): a,c=plant(a,x,.2 if x in("ol","ed") else .32),plant(c,x,.2 if x in("ol","ed") else .32)
        r=blend(a,c,["al"],b.ref([g],{(g,i),(g,i+1)}),X); d.append(r[2:4])
    print("  planted blend of two swaps, judged before>after median %.3f>%.3f, worst after %.3f"%(*np.median(d,0),max(z[1] for z in d)))
pg=lambda w,n:any(w in b.pg[m] for m in b.pg if m!=n)
for n in LEAF: print(n,"words on no other PAGE (paragraph text) %.0f%%"%(100*np.mean([not pg(w,n) for w in b.pg[n]])))
