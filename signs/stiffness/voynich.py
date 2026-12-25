"""Wobble between neighbouring parts, per pair of strokes/signs and scribe. Uses the cuts of an earlier agent (signs/scribe_units)."""
import sys,os,pickle,collections,json,numpy as np
S=sys.argv[1]; sys.path.insert(0,S); here=os.getcwd(); os.chdir(S)
import seg; sys.modules["__main__"].M=seg.M
from hmm import UP
ws,rows=pickle.load(open("joins.pkl","rb")); os.chdir(here); rng=np.random.default_rng(1); D=collections.defaultdict(list)
for wi,w in enumerate(ws):
    if any(b is None for b in w["b"]): continue
    I=w["img"].astype(float); T=I<165; base=UP+w["dy"]; k=w["sc"]; r0,r1=max(0,int(base-1.25*k)),int(base+1.25*k); P=[]
    for a,b in w["b"]:
        m=T[r0:r1,int(a):int(b)+1]; ys,xs=np.where(m)
        P.append(None if len(xs)<15 else (np.percentile(xs,3)+a,np.percentile(xs,97)+a,xs.mean()+a,ys.mean()+r0))
    for i in range(len(P)-1):
        p,q=P[i],P[i+1]
        if p and q: D[(w["hand"],w["us"][i],w["us"][i+1])].append(((p[1]-p[0])/k,(q[1]-q[0])/k,((q[0]+q[1])-(p[0]+p[1]))/2/k,(q[3]-p[3])/k,(q[0]-p[1])/k))
rs=lambda v:(np.percentile(v,75)-np.percentile(v,25))/1.35
def wob(p):
    X=np.c_[np.ones(len(p)),p[:,:2]]; r=p[:,2]-X@np.linalg.lstsq(X,p[:,2],rcond=None)[0]; return rs(r),rs(p[:,3])
R={}
for k,v in D.items():
    if len(v)<25: continue
    p=np.array(v); b=np.array([wob(p[rng.integers(0,len(p),len(p))]) for _ in range(300)]); R[k]=(len(p),)+wob(p)+(b[:,0].std(),b[:,1].std(),np.median(p[:,4]))
names={"c1c2":"the two halves of ch","s1s2":"the two halves of sh"}
for h in "321":
    A=sorted((k for k in R if k[0]==h),key=lambda k:R[k][1]); print(f"\nscribe {h}: wobble as share of the height of small letters (error); smallest first")
    for k in A: n,x,y,ex,ey,g=R[k]; print(f"  {k[1]+' '+k[2]:8s} n {n:4d}  sideways {x:.3f} ({ex:.3f})  up-down {y:.3f} ({ey:.3f})  gap {g:+.2f} {names.get(k[1]+k[2],'')}")
    if A: print("  middle",round(float(np.median([R[k][1] for k in A])),3),round(float(np.median([R[k][2] for k in A])),3))
