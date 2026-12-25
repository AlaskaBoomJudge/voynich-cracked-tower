import sys; sys.path.insert(0,"undo/attack")
import lib; from lib import *; from multiprocessing import Pool
R0=recs(load("ZL")); LIN={H:[r for r in R0 if r["H"]==H] for H in"123"}
def tables():
    T={}
    for H in"123":
        I=[r["w"] for r in LIN[H] if r["z"]=="I"]; F=[r["w"] for r in LIN[H] if r["z"]=="F"]; T[H]=fit_add(F,Base(I),DF)[0]
    return T
def fake(kind,seed,T):
    """line-first words replaced. none: ordinary words of the same sheet; like1/like2: the same but chosen so that the first sign / first two signs have the real line-first mix; addX: X% get an added sign, chosen by the next sign as fitted; addfit: as fitted in full; indepX: sign chosen without looking at the next sign"""
    g=np.random.default_rng(seed); by=defaultdict(list); hh=defaultdict(list); wt={}
    for r in R0:
        if r["z"]=="I": by[(r["H"],r["s"])].append(r["w"]); hh[r["H"]].append(r["w"])
    if kind[:4]=="like":
        n=int(kind[4]); f=lambda w:w[:n]
        for H in"123": a=Counter(f(r["w"]) for r in LIN[H] if r["z"]=="F"); b=Counter(f(w) for w in hh[H]); wt[H]={k:a[k]/b[k] for k in b}
    o=[]
    for r in R0:
        if r["z"]=="F":
            H=r["H"]; P=by[(H,r["s"])]; P=P if len(P)>=30 else hh[H]
            if wt: p=np.array([wt[H][w[:n]] for w in P]); w=P[g.choice(len(P),p=p/p.sum())]
            else:
                w=P[g.integers(len(P))]; c=w[0]; q=np.array([T[H].get((x,c),0) for x in "dsytp"]); 
                if kind=="addfit": s=q.sum()
                else: s=int(kind[-2:])/100 if kind!="none" else 0
                if kind!="addfit" and q.sum()<.02: q=np.ones(5)
                if kind[:5]=="indep": q=np.array([.3,.15,.35,.12,.08])
                if g.random()<s: w="dsytp"[g.choice(5,p=q/q.sum())]+w
            r=dict(r,w=w)
        o.append(r)
    return o
def mi(x,y): 
    n=len(x);a,b,c=Counter(x),Counter(y),Counter(zip(x,y)); return sum(v/n*np.log2(v*n/a[p]/b[q]) for (p,q),v in c.items())
def meas(R):
    L=Look(R); F=[r for r in R if r["z"]=="F" and r["w"][0] in DF]; I=[r for r in R if r["z"]=="I" and r["w"][0] in DF]; g=lambda k,u=True:gap(F,I,L,drop,k,u,B=2)["d"]
    q=[r for r in F if L(r["w"],r["s"])==0 and L(r["w"][1:],r["s"])>0]; z=[]
    for H in"123":
        x=[r["w"][0] for r in q if r["H"]==H]; y=[r["w"][1] for r in q if r["H"]==H]
        if len(x)>15: s=[mi(list(rng.permutation(x)),y) for _ in range(60)]; z.append((mi(x,y)-np.mean(s))/max(np.std(s),1e-9))
    o,S,a=compare(R,DF); o9=compare(R,DF|{"o"})[2]
    return [g("sign",False),g("sign"),g("sign+length"),g("sign+next sign"),o["first sign liked/disliked"],o["first two signs liked/disliked"],o["sign added to ordinary word"],o["sign added to ordinary word"]-o["first two signs liked/disliked"],100*a,100*o9,np.mean(z) if z else 0,len(F)]
def job(a): k,s,T=a; lib.rng=np.random.default_rng(s); return k,meas(fake(k,s,T) if k!="REAL" else R0)
if __name__=="__main__":
    T={H:dict(v) for H,v in tables().items()}; K=["none","like1","like2","add10","add20","add40","addfit","indep40"]
    with Pool(2) as p: Q=p.map(job,[("REAL",0,T)]+[(k,s,T) for k in K for s in range(1,11)],chunksize=1)
    N=["gain all,sign","gain unk,sign","gain unk,+len","gain unk,+next","bits like1","bits like2","bits add","add-like2","share% dsytp","share% +o","claim5 z","n flagged"]
    print("extra gain over control (points), bits per word on unseen sheets, fitted share; mean and spread over 10 fakes"); print(" "*9," ".join(f"{n:>15s}" for n in N))
    for k in ["REAL"]+K: v=np.array([m for q,m in Q if q==k]); print(f"{k:9s}"," ".join(f"{a:8.2f} +-{b:4.2f}" for a,b in zip(v.mean(0),v.std(0))))
