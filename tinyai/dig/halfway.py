"""Does a page change character in a run of lines? (a) by leftover surprise (b) by plain sign counts. Null: the page's own lines in random order; best run searched each time."""
from base import *
rng=np.random.default_rng(5); iso=np.load("tinyai/dig/iso.npy"); r0=np.clip(r1,-3,4)
SG="oeyadiClkrnqtSspmTKfPg"; IX={c:i for i,c in enumerate(SG)}
def feats(ws):
    v=np.zeros(len(SG)+4)
    for w in ws:
        for c in w:
            if c in IX: v[IX[c]]+=1
        v[-1]+=w.endswith("dy"); v[-2]+=w.endswith("in"); v[-3]+=w[-2:] in("ol","or"); v[-4]+=w[-2:] in("al","ar")
    return v
FN=[un(c) for c in SG]+["-al/ar","-ol/or","-in","-dy"]
def scan(X,W,lo,perm=None):
    """X lines x features (sums), W weights (words or signs). returns best run by summed squared z of run vs whole page"""
    if perm is not None: X=X[perm]; W=W[perm]
    n=len(X); c=np.r_[np.zeros((1,X.shape[1])),np.cumsum(X,0)]; w=np.r_[0,np.cumsum(W)]; N=w[-1]; mu=c[-1]/N; best=(-1,0,0)
    a,b=np.triu_indices(n+1,lo); k=(b-a<=n-lo); a,b=a[k],b[k]; m=w[b]-w[a]; k=(m>0)&(m<N); a,b,m=a[k],b[k],m[k]
    D_=(c[b]-c[a])-m[:,None]*mu; q=(D_**2/SD2/(m*(1-m/N))[:,None]).sum(1); i=int(q.argmax()); return float(q[i]),int(a[i]),int(b[i])
rows=defaultdict(lambda:defaultdict(list))
for r,d in enumerate(D): rows[d["n"]][d["i"]].append(r)
def run(kind,NP=2000):
    global SD2; out=[]
    for n,L in rows.items():
        ks=sorted(L); 
        if len(ks)<10: continue
        if kind=="surprise" or kind=="chain":
            v=r0 if kind=="surprise" else fitiso; X=np.array([[sum(v[r] for r in L[i])] for i in ks]); W=np.array([len(L[i]) for i in ks],float); al=np.concatenate([v[L[i]] for i in ks]); SD2=np.array([al.var()])
        else:
            X=np.array([feats([D[r]["w"] for r in L[i]]) for i in ks]); W=np.array([sum(len(D[r]["w"]) for r in L[i]) for i in ks],float); p=X.sum(0)/W.sum(); keep=X.sum(0)>=8; X=X[:,keep]; SD2=(p*(1-p))[keep]
        t,a,b=scan(X,W,4); s=np.array([scan(X,W,4,rng.permutation(len(X)))[0] for _ in range(NP)]); p=(1+(s>=t).sum())/(NP+1); out.append((p,(t-s.mean())/s.std(),n,a,b,len(ks)))
    return sorted(out,key=lambda x:(x[0],-x[1]))
fitiso=np.clip(fit(XD,iso),-3,4)
for kind in("surprise","chain","signs"):
    o=run(kind,1000 if kind=="signs" else 2000); p=np.array([x[0] for x in o]); q=[min(1,p[k:].__array__()[0]*len(p)/(k+1)) for k in range(len(p))]
    print(kind,"pages",len(o),"with p<.05:",(p<.05).sum(),"luck",round(.05*len(p),1),"| p<.01:",(p<.01).sum(),"luck",round(.01*len(p),1),"| p<.001",(p<.001).sum())
    for (pp,z,n,a,b,m) in o[:9]:
        L=rows[n]; ks=sorted(L); inn=[r for i in ks[a:b] for r in L[i]]; ou=[r for i in ks[:a]+ks[b:] for r in L[i]]
        A=feats([D[r]["w"] for r in inn]);B=feats([D[r]["w"] for r in ou]); na=sum(len(D[r]["w"]) for r in inn); nb=sum(len(D[r]["w"]) for r in ou); Z=(A/na-B/nb)/np.sqrt((A+B)/(na+nb)*(1/na+1/nb)+1e-9); top=np.argsort(-abs(Z))[:5]
        print(f"  {n} {meta[n]['I']}{meta[n].get('L')}{meta[n].get('H')} lines {a+1}-{b} of {m} ({locof[n,ks[a]]}-{locof[n,ks[b-1]]}) p={pp:.4f} x{len(o)}={min(1,pp*len(o)):.2f}; residual {r0[inn].mean():+.2f} vs {r0[ou].mean():+.2f};",", ".join(f"{FN[t]} {int(A[t])}/{na} vs {int(B[t])}/{nb}" for t in top),"| paragraph tops at lines",[k+1 for k,i in enumerate(ks) if D[L[i][0]]['top']][:14])
