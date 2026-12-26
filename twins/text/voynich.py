"""Voynich pairs, all other Voynich pairs, and planted twins inside the Voynich -> voynich.json"""
import sys; sys.path.insert(0,"twins/text")
from practice import *
G=json.load(open(D+"/cuts.json"))
def fl(d): return {k:float(v) for k,v in d.items() if np.ndim(v)==0}
def job(a):
    kind,tx,s,x,y,want=a; T=sub(text(tx),SUBS[s]); rng=np.random.default_rng(zlib.crc32(repr(a).encode())); c=counts(T); r=dict(kind=kind,text=tx,sub=s,pair=x+"/"+y,want=want)
    if kind=="planted":
        U=Uses(T,x,"",(sum(want),0),rng); return r|fl(score(U.with_y(plant(U,y,want[1]/sum(want),rng))))
    if min(c[x],c[y])<8: return r|dict(S=None,n0=c[x],n1=c[y])
    if kind=="back" and c[x]<c[y]: x,y=y,x
    U=Uses(T,x,y,want,rng); d=score(U,full=True); r|=fl(d)
    if kind=="main":
        N=[score(U.with_y(rng.random(U.n)<d["p"])) for _ in range(40)]; r|=dict(nullS=[float(n["S"]) for n in N],nullR=[float(n["R"]) for n in N],nullgain=[float(n["gain"]) for n in N])
        t=score(U,strict=True); r|=dict(strict=float(t["S"]),strictR=float(t["R"]),strictopen=float(t["open"]),strictgain=float(t["gain"]))
        # which frames lean
        q=defaultdict(lambda:[0,0,0.])
        for f,v,p in zip(U.frs,U.y,d["p"]): q[f][0]+=1; q[f][1]+=int(v); q[f][2]+=float(p)
        r["frames"]=sorted([(f,*v) for f,v in q.items() if v[0]>=15],key=lambda z:-abs(z[2]-z[3])/(z[3]*(1-z[3]/z[1])+.5)**.5)[:15]
        print(tx,s,r["pair"],{k:round(v,2) for k,v in r.items() if isinstance(v,float)},"null S 95%",np.percentile(r["nullS"],95).round(2),"null R",np.percentile(r["nullR"],[2.5,97.5]).round(2),flush=True)
    return r
if __name__=="__main__":
    J_=[("main",t,s,a,b,None) for t in("ZL","IT") for s in SUBS for a,b in PAIRS]+[("main","naibbe","all",a,b,None) for a,b in PAIRS]
    for t in("ZL","IT"):
        for s in (SUBS if t=="ZL" else ["all"]):
            c=counts(sub(text(t),SUBS[s])); L=[x for x in c if x.isalpha() and c[x]>=(800 if s=="all" else 300)]; J_+=[("back",t,s,a,b,None) for a,b in combinations(sorted(L),2)]
    TG=targets(); c=counts(text("ZL")); L=[x for x in c if x.isalpha() and c[x]>=100]
    for a,b in PAIRS[:6]:
        w=TG[f"{a}/{b} all"]; J_+=[("cut","ZL","all",x,y,w) if c[x]>=c[y] else ("cut","ZL","all",y,x,w) for x,y in combinations(sorted(L),2) if max(c[x],c[y])>=.5*w[0] and min(c[x],c[y])>=.5*w[1]]
        J_+=[("planted","ZL","all",x,k,w) for x in "oekdly" for k in KINDS if c[x]>=.95*sum(w)]
    print(len(J_),"runs",flush=True)
    with Pool(3) as p: R=p.map(job,J_,chunksize=4)
    json.dump(R,open(D+"/voynich.json","w"))
