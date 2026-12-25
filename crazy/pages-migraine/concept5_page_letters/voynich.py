from practice2 import *
out=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"voynich.txt"),"w",encoding="utf8")
for w in ("ZL","IT"):
    for h in (None,"1","2","3"):
        B=voyb(w,h); rng=np.random.default_rng(5); O=shuffles(B,2000,rng); r=[]; ks=[]
        for q in range(9): t,k=types2(B,rng,ks=(2,3,4,5,6,8,10,13,16,20,25,30) if len(B.P)>100 else (2,3,4,5,6,8,10)); r.append(test(B,t,k,O)[0][0]); ks.append(k)
        s=f"{w} scribe {h or 'all'} | pages {len(B.P)} pairs {len(B.pairs)} | types chosen in 9 sorts {sorted(ks)} | G p: middle {np.median(r):.3f}, range {min(r):.4f} to {max(r):.3f}"; print(s,flush=True); out.write(s+"\n"); out.flush()
