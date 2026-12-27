"""Same small extra tuning, on practice pages only, for the full program, the versions, and the program with one habit off. Then contest matches."""
from al import *; import tune
STRUCT=("order","size","flow","para","top","first","last"); 
@functools.lru_cache(4)
def bs(r,key): return scribe.Scribe(info(r)[4],**dict(key))
def ev(a):
    o,r,seed=a; b=bs(r,tuple(sorted((k,o[k]) for k in STRUCT if k in o))); b.o={**scribe.D,**o}; b.memo={}; t=parse(scribe.dump(b.write(info(r)[5],random.Random(seed)),0))[0]; return mypts(ruler_of(r),measure(t,info(r)[2],info(r)[3],seed+5))
def sc(p,S,rs,n,base):
    M=np.array(list(p.map(ev,[(o,r,base+i) for o in S for r in rs for i in range(n)],chunksize=2))).reshape(len(S),len(rs),n,-1); return tot(M).mean(2) # sets x matches
if __name__=="__main__":
    B=FZ["both"]; C={"both (control)":(B,{}),"both, no ruts":(B,dict(rut=0)),"no paragraph starts":(B,dict(para=0)),"no flow":(B,dict(flow=0)),"one sign back":(B,dict(order=1)),"none":(FZ["none"],dict(look=0,rut=0,other=0,carry=0)),"memory":(FZ["memory"],dict(eye=0)),"eyes":(FZ["eyes"],dict(eye=1,rut=0,carry=0))}; out={}
    with ProcessPoolExecutor(3) as p:
        for name,(o0,fix) in C.items():
            t0=time.time(); g=random.Random(11); s0={**o0,**fix}; tune.FIX=dict(fix); top=[(float(sc(p,[s0],PR,8,1000).mean()),s0)]; first=top[0][0]
            for q in range(9):
                S=[{**s0,**tune.step(top[g.randrange(min(3,len(top)))][1],g),**fix} for _ in range(12)]; v=sc(p,S,PR,2,2000+10*q).mean(1); c=[S[i] for i in np.argsort(-v)[:3]]; w=sc(p,c,PR,8,1000).mean(1); top=sorted(top+list(zip(map(float,w),c)),key=lambda x:-x[0])[:6]
            best=top[0][1]; z=sc(p,[s0,best],PR,24,5000).mean(1); m=sc(p,[s0,best],MAIN,24,60000); out[name]=(best,m.tolist(),z.tolist())
            print(f"{name:22s} practice, fresh seeds: before {z[0]:.1f} after {z[1]:.1f} | contest before {m[0].mean():.1f} {np.round(m[0]).astype(int)} after {m[1].mean():.1f} {np.round(m[1]).astype(int)} | changed",{k:round(best[k],2) for k in best if best[k]!=s0.get(k)},round(time.time()-t0),flush=True)
    json.dump(out,open(HERE/"retune.json","w"))
