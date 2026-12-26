"""both choices at the same cut: how rare, with models fitted on the whole book (116r in)"""
from model import *
rng=np.random.default_rng(6); P=read(); D={k:letters(P,k) for k in("kt","ed")}; T={}
for k in D: history(D[k]); offsets(D[k],skip=("f116r",))
B=[i for i,d in enumerate(D["kt"]) if d["n"]>=12]
def sim(th,d,Z,Zm):
    """like simulate, but takes the random numbers for the state"""
    mu,sp,su,r1,r2,b1,b2=th; S=len(Zm); n=d["n"]; m=Zm*sp; X=np.zeros((S,n)); x=Z[:,0]*su
    for i in range(n):
        if i: r=r2 if d["st"][i] else r1; x=r*x+su*math.sqrt(max(1-r*r,0))*Z[:,i]
        X[:,i]=x
    o=np.zeros((S,n,2)); last=np.zeros(S); run=np.zeros(S); q=.5**(1/12)
    for j,i in enumerate(d["ln"]):
        y=rng.random(S)<expit(mu+m+X[:,i]+d["o"][j]+b1*last+b2*run); s=np.where(y,1.,-1.); last=s; run=run*q+(1-q)*s; o[:,i,0]+=y; o[:,i,1]+=~y
    return o
# parameters: kt from p1 output (page+drift and "all", 116r in); ed fitted on style B
M={"drift":((0,.33,.69,.70,.70,0,0),(0,.34,.84,.77,.77,0,0)),"strongest k/t model (all)":((0,.24,.50,.85,.67,.18,.19),(0,.34,.84,.77,.77,0,0))}
S=6000; real=[]
for i in B:
    p=D["kt"][i]["p"]; a,b=Gc(tab(P[p]["L"],kt)),Gc(tab(P[p]["L"],ed)); real.append((float((a+b).max()),p,int((a+b).argmax())+5,float(np.minimum(a,b).max()),a,b))
print("real G k/t + G edy/ey at one cut, top",[(p,round(v,1),c) for v,p,c,*_ in sorted(real,key=lambda x:-x[0])[:5]],"; smaller of the two at one cut, top",[(p,round(m,1)) for v,p,c,m,*_ in sorted(real,key=lambda x:-x[3])[:5]])
g0=[r for r in real if r[1]=="f116r"][0]
for nm,(tk,te) in M.items():
  for r in(0,.4,.8):
    mx=np.zeros(S); mn=np.zeros(S)
    for i in B:
        d=D["kt"][i]; e=D["ed"][i]; Z=rng.normal(size=(S,d["n"])); Zm=rng.normal(size=S); V=-(r*Z+math.sqrt(1-r*r)*rng.normal(size=Z.shape)); Vm=-(r*Zm+math.sqrt(1-r*r)*rng.normal(size=S))
        a=Gc(sim(tk,d,Z,Zm)); b=Gc(sim(te,e,V,Vm)); s=(a+b).max(-1); q=np.minimum(a,b).max(-1); mx=np.maximum(mx,s); mn=np.maximum(mn,q)
        if d["p"]=="f116r": o=((s>=g0[0]).mean(),(q>=g0[3]).mean(),(a[:,25]>=41.8).mean(),(b[:,25]>=28.8).mean(),((a[:,25]>=41.8)&(b[:,25]>=28.8)).mean())
    print(nm,"link of the two hidden rates",r,"| this page: sum p %.4f, both p %.4f; at the star edge k/t p %.4f edy/ey p %.4f both %.5f"%o,"| any page: sum p %.4f, both p %.4f"%((mx>=g0[0]).mean(),(mn>=g0[3]).mean()),flush=True)
