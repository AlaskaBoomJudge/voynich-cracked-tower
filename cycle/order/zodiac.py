import os; os.environ["OPENBLAS_NUM_THREADS"]="2"
import sys,json,time
from lib import *
SG=dict(zip("f70v2 f70v1 f71r f71v f72r1 f72r2 f72r3 f72v3 f72v2 f72v1 f73r f73v".split(),[0,1,1,2,2,3,4,5,6,7,8,9]))
S=np.array(list(SG.values())); FO=np.array([0,0,1,1,2,2,2,2,2,2,3,3]); d=lag(S); PO=np.arange(12)
ELEM=(S-0)%4; MODE=S%3; PLAN=np.array([{0:"Ju",1:"Ma",2:"Ve",3:"Me",4:"Mo",5:"Su",6:"Me",7:"Ve",8:"Ma",9:"Ju"}[x] for x in S]); DAY=S%2
def setup(ed):
    o={"L":[],"C":[]}
    P={p["n"]:p for p in load(ed)}
    for n in SG:
        for k in o: o[k].append([w for t,q,_,_ in P[n]["it"] if t[0]==k for w in q])
    return o
NU=[eq(FO),np.exp(-d/2),np.exp(-d/6)]
class Z(Design):
    def __init__(s,N):
        super().__init__(["z"]*12,["z"]*12,NU,[("x",None,(d==0)*1.)],N); a,b=s.i,s.j; D=d[a,b]; W=s.W; C=[]; s.names=["circle v line","element","mode","planet","day/night","same sign"]
        def con(p,q): x=np.zeros(len(D)); x[p]=W[p]/W[p].sum(); x[q]=-W[q]/W[q].sum(); return x
        C.append(con(D>=7,(D>=4)&(D<=6)))
        dum=np.array([(D==k)*1. for k in range(10)]).T
        for L in(ELEM,MODE,PLAN,DAY):
            c=(L[a]==L[b])*1.; sw=np.sqrt(W); co=np.linalg.lstsq(dum*sw[:,None],c*sw,rcond=None)[0]; C.append(W*(c-dum@co))
        C.append(con(D==0,D==1)); s.C=np.array([c/np.sqrt((c**2/W).sum()) for c in C])
def test(T,rng,B=1000,parts=("L","C")):
    z=[];O=[]
    for k in parts:
        u=T[k]; D=Z([len(x) for x in u]); X,Xa,Xb,N,_=feats(u); z.append(D.fit(X,Xa,Xb)); O.append(D.null(rng,B))
    t=np.concatenate(z); O=np.concatenate(O,1); m,s=O.mean(0),O.std(0); z=(t-m)/s; Q=((O-m)/s).max(1); return ((Q>=z.max()).sum()+1)/(B+1),z,((O>=t).sum(0)+1)/(B+1)
NMS=[k+": "+n for k in("labels","circles") for n in["circle v line","element","mode","planet","day/night","same sign"]]
if __name__=="__main__":
    V=setup("ZL"); ST={};TH={};out=open("pz.txt","w",encoding="utf8")
    def say(*a): print(*a); print(*a,file=out,flush=True)
    for k in V: D=Z([len(x) for x in V[k]]); X,Xa,Xb,N,_=feats(V[k]); D.fit(X,Xa,Xb); TH[k]=D.th["z"]; ST[k]=stock(V[k],["z"]*12); say(k,"words",N,"levels foldout, fade2, fade6, panel alone",TH[k].round(3))
    un=lambda a:a/np.sqrt((a**2).mean()); BK,CP=books(); allu=[w for k in V for u in V[k] for w in u]
    def sett(kind,rng,c):
        r=lambda:un(rng.standard_normal(8))
        if kind=="circle": t=2*np.pi*S/12; y=np.cos(t)[:,None]*r()+np.sin(t)[:,None]*r()
        elif kind in("element","mode","planet","day/night","same sign"): L=dict(zip(("element","mode","planet","day/night","same sign"),(ELEM,MODE,PLAN,DAY,S)))[kind]; A={x:rng.standard_normal(8) for x in sorted(set(L))}; y=np.array([A[x] for x in L]); y=un(y-y.mean(0))
        elif kind=="straight drift": y=((PO-5.5)/3.45)[:,None]*r()
        elif kind=="one step": q=rng.integers(3,10); y=np.where(PO<q,-1.,1.)[:,None]*r()
        elif kind=="wandering": y=np.cumsum(rng.standard_normal((12,8)),0); y=un(y-y.mean(0))
        elif kind=="random": y=rng.standard_normal((12,8))
        return np.sqrt(c)*y+np.sqrt(1-c)*rng.standard_normal((12,8))
    def make(kind,rng,c=1,f=1):
        T={}
        for k in V:
            N=[len(x) for x in V[k]]
            if kind=="real books": T[k]=pour(BK[list(BK)[rng.integers(len(BK))]],N,rng)
            elif kind=="copy text": T[k]=pour(CP[list(CP)[rng.integers(len(CP))]],N,rng)
            elif kind=="letter chain": T[k]=pour(chain([allu],rng,sum(N)+5),N,rng)
            else: T[k]=draw(rng,ST[k],["z"]*12,N,np.sqrt(f*TH[k].sum()/8)*sett(kind,rng,c))
        return T
    R=int(sys.argv[1])
    for kind,c,f in [(k,1,1) for k in("random","straight drift","one step","wandering","real books","copy text","letter chain")]+[(k,c,f) for c,f in((1,1),(.5,1),(1,4)) for k in("circle","element","mode","planet","day/night","same sign")]:
        A=[test(make(kind,rng,c,f),rng,500) for rng in [np.random.default_rng([i,int(100*c),f]+[ord(x) for x in kind]) for i in range(R)]]; p=np.array([a[0] for a in A]); zz=np.array([a[1] for a in A])
        say(f"{kind:15s} share {c} size x{f}  p<=.05 {np.mean(p<=.05):.2f} p<=.01 {np.mean(p<=.01):.2f}  largest: {Counter(NMS[int(z.argmax())] for z in zz).most_common(2)}")
