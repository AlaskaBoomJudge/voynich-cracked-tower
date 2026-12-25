from base import *
from swap import rep
rng=np.random.default_rng(3)
AK=["A1"];BK=["S3","B2herb","B2bath","B2other","B3herb","H5"]
def lod(x,A,B,top=None):
    a=.5
    if top: x=Counter({k:v for k,v in x.items() if k in top})
    K=set(A)|set(B)|set(x); nA,nB=sum(A.values()),sum(B.values()); V=len(K)
    return sum(n*np.log2((A.get(k,0)+a)/(nA+a*V)*(nB+a*V)/(B.get(k,0)+a)) for k,n in x.items())/max(1,sum(x.values()))
def mix(x,A,B):
    K=list(set(A)|set(B)|set(x)); f=lambda c:np.array([c.get(k,0) for k in K],float); p=f(x);p/=p.sum();a=f(A);a/=a.sum();b=f(B);b/=b.sum()
    H=lambda P:-(P*np.log2(np.where(P>0,P,1))).sum(); r=[]
    for l in np.linspace(0,1,21): q=l*a+(1-l)*b; r.append((H((p+q)/2)-(H(p)+H(q))/2,l))
    return min(r)
for f in("ZL","IT"):
    b=Bk(f)
    for vn,keep in(("all words",lambda w:1),("no al-words",lambda w:"al" not in w),("no al- or ar-words",lambda w:"al" not in w and "ar" not in w),("no al-,ed-words",lambda w:"al" not in w and "ed" not in w)):
        F=lambda ws:[w for w in ws if keep(w)]
        print(f"\n==== {f} {vn}: leaf keeps {len(F(b.r))} and {len(F(b.v))} words")
        for fn,nm in((pairs,"sign pairs"),(Counter,"words")):
            top=None
            if nm=="words": top={k for k,_ in Counter(F(b.ref(AK))).most_common(200)}|{k for k,_ in Counter(F(b.ref(BK))).most_common(200)}
            At,Bt=fn(F(b.ref(AK))),fn(F(b.ref(BK))); U=[(k,i) for k in AK+BK for i in range(len(b.blocks[k]))]; P={};M={}
            for k,i in U:
                x=fn(F(b.blocks[k][i])); A,B=(At-x,Bt) if k in AK else (At,Bt-x); P[k,i]=lod(x,A,B,top); M[k,i]=mix(x,A,B)[0]
            a=[v for (k,_),v in P.items() if k in AK]; c=[v for (k,_),v in P.items() if k in BK]; s=lambda v:100*(v-np.mean(c))/(np.mean(a)-np.mean(c))
            print(f" {nm}: A blocks {s(min(a)):.0f} to {s(max(a)):.0f}; B blocks {s(min(c)):.0f} to {s(max(c)):.0f}; stars {min(s(v) for (k,_),v in P.items() if k=='S3'):.0f} to {max(s(v) for (k,_),v in P.items() if k=='S3'):.0f} |",end=" ")
            for n,ws in(("front",b.r),("back",b.v)): x=fn(F(ws)); d,l=mix(x,At,Bt); print(f"{n} {s(lod(x,At,Bt,top)):.0f} (mix dist {d:.3f}, best A share {l:.2f})",end="; ")
            m=np.array(list(M.values())); print(f"ordinary mix dist median {np.median(m):.3f}, 95th {np.percentile(m,95):.3f}, max {m.max():.3f} {max(M,key=M.get)}")
            if vn=="all words" and f=="ZL":
                for n in("f1r","f57r","f65v","f66r","f66v"): print("     ",n,len(b.pg[n]),round(s(lod(fn(b.pg[n]),At-fn(b.pg[n]) if n=="f1r" else At,Bt,top))),end="")
                H4=fn(b.ref(["H4"])); print("  H4",round(s(lod(H4,At,Bt,top))))
# front/back difference: is it unusual?
b=Bk("ZL"); print("\nfront-back distance of leaf (pairs):",js(pairs(b.r),pairs(b.v)).round(3)); r=[]
for g in("A1","S3","B2bath"): v=[js(pairs(x),pairs(y)) for x,y in zip(b.blocks[g],b.blocks[g][1:])]; print(g,"neighbour blocks median %.3f 95th %.3f max %.3f"%(np.median(v),np.percentile(v,95),max(v)))
v=[(js(pairs(b.pg[n]),pairs(b.pg[n[:-1]+"v"])),n) for n in b.pg if n.endswith("r") and n[:-1]+"v" in b.pg and min(len(b.pg[n]),len(b.pg[n[:-1]+"v"]))>250]; print("front/back of leaves over 250 words a side:",len(v),sorted((round(float(a),3),n) for a,n in v)[-6:],"median",np.median([a for a,_ in v]).round(3))
# word length and strung units
print("\nmean signs per word / words with 2+ of al ar ol or / al-share by unit")
for n,ws in[("front",b.r),("back",b.v)]+[(g,b.ref([g])) for g in("A1","S3","B2herb","B2bath","H4","H5")]:
    u=[len(re.findall("[ao][lr]",w)) for w in ws]; print(n,round(np.mean([len(w) for w in ws]),2),round(100*np.mean(np.array(u)>1),1),"units per 100 words",{k:round(100*sum(w.count(k) for w in ws)/len(ws),1) for k in("al","ar","ol","or")},"sum",round(100*np.mean(u),1), "junction y>q",)
# place of al words in the line elsewhere
print("\nal-words by place in line, 1st/2nd/mid/last, %")
for g in("leaf","A1","S3","B2bath","B2herb"):
    c=[[0,0] for _ in range(4)]
    for n in b.pg:
        if grp(n)!=g: continue
        for q,_,_ in b.L[n]:
            if len(q)<4: continue
            for j,w in enumerate(q):
                if "?" in w: continue
                k=0 if j==0 else 3 if j==len(q)-1 else 1 if j==1 else 2; c[k][0]+="al" in w; c[k][1]+=1
    print(g,[round(100*a/n,1) for a,n in c])
# balance sheet
print("\nbalance per 100 words, leaf minus reference (pairs inside words)")
for f in("ZL",):
    L=pairs(b.r+b.v); n=len(b.r+b.v)
    for g in("A1","S3"):
        R=pairs(b.ref([g])); m=len(b.ref([g])); d={k:100*L[k]/n-100*R[k]/m for k in set(L)|set(R) if "^" not in k and "$" not in k}; o=sorted(d.items(),key=lambda x:x[1]); print(g,"short",[(k,round(v,1)) for k,v in o[:10]],"over",[(k,round(v,1)) for k,v in o[::-1][:12]])
