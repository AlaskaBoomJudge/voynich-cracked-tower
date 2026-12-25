"""Same question, only where the two parts are separate pieces of ink, so the cut line plays no part."""
import sys,os,pickle,collections,numpy as np
from scipy.ndimage import label
S=sys.argv[1]; sys.path.insert(0,S); here=os.getcwd(); os.chdir(S)
import seg; sys.modules["__main__"].M=seg.M
from hmm import UP
ws,rows=pickle.load(open("joins.pkl","rb")); os.chdir(here); rng=np.random.default_rng(1); D=collections.defaultdict(list); tot=collections.Counter()
for w in ws:
    if any(b is None for b in w["b"]): continue
    I=w["img"].astype(float); base=UP+w["dy"]; k=w["sc"]; r0=max(0,int(base-1.25*k)); T=I[r0:int(base+1.25*k)]<165; L,n=label(T,np.ones((3,3))); own=collections.defaultdict(list); bad=set()
    mid=[(int(a),int(b)) for a,b in w["b"]]
    for c in range(1,n+1):
        ys,xs=np.where(L==c)
        if len(xs)<12: continue
        s=np.array([((xs>=a)&(xs<b)).sum() for a,b in mid])/len(xs); i=int(s.argmax())
        if s[i]<.7: bad|={j for j in range(len(mid)) if s[j]>.1}
        own[i].append((ys,xs))
    P={}
    for i,q in own.items():
        if i in bad: continue
        ys=np.concatenate([a for a,_ in q]); xs=np.concatenate([b for _,b in q]); P[i]=(xs.min(),xs.max(),xs.mean(),ys.mean(),set(zip(ys.tolist(),xs.tolist())))
    for i in range(len(mid)-1):
        key=(w["hand"],w["us"][i],w["us"][i+1]); tot[key]+=1
        if i in P and i+1 in P:
            p,q=P[i],P[i+1]; A=np.array(sorted(p[4])); B=np.array(sorted(q[4])); d=np.sqrt(((A[:,None]-B[None])**2).sum(-1).min()); D[key].append(((q[2]-p[2])/k,(q[3]-p[3])/k,d/k,(p[1]-p[0])/k,(q[1]-q[0])/k))
rs=lambda v:(np.percentile(v,75)-np.percentile(v,25))/1.35
for h in "321":
    print(f"\nscribe {h}: separate pieces only. spread of centre distance | spread of clear gap (average gap) | up-down | widths' own spread")
    A=[]
    for key,v in D.items():
        if key[0]!=h or len(v)<25: continue
        p=np.array(v); b=[rs(p[rng.integers(0,len(p),len(p)),2]) for _ in range(300)]; A.append((rs(p[:,2]),key,len(p),tot[key],rs(p[:,0]),np.std(b),np.median(p[:,2]),rs(p[:,1]),(rs(p[:,3])+rs(p[:,4]))/2))
    for g,key,n,t,c,e,m,u,wd in sorted(A,key=lambda a:a[4]): print(f"  {key[1]+' '+key[2]:7s} n {n:3d} of {t:3d}  centres {c:.3f} | gap {g:.3f} +-{e:.3f} ({m:.2f}) | {u:.3f} | {wd:.3f}")
