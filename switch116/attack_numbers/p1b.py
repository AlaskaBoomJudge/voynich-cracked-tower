from model import *; import time,pickle
rng=np.random.default_rng(5); P=read(); which=sys.argv[1]; D=letters(P,which); history(D); f=kt if which=="kt" else ed
KS=sys.argv[2].split(",")
for sc,sel in [x for x in(("all pages",lambda d:1),("style B",lambda d:d["g"][0]=="B"),("star pages",lambda d:d["g"][0]=="B" and re.match("f1(0[3-8]|1[1-6])",d["p"]))) if x[0] in sys.argv[3].split(",")]:
  E=[d for d in D if sel(d)]
  for frames in(True,):
    offsets(D,skip=("f116r",),frames=frames)
    for kind in KS:
      if sc!="all pages" and kind in("flat","page","copy last","page+line"): continue
      for skip in((),("f116r",)):
        if skip and kind in("flat","page","copy last","page+line"): continue
        t=time.time(); th,ll=fit(E,kind,skip); mx=[];S=4000; obs=[]
        for d in E:
            if d["n"]<12: continue
            X=tab(P[d["p"]]["L"],f); g=Gc(X).max(); obs.append(g); q=Gc(simulate(th,d,S,rng)).max(-1); mx.append(q)
            if d["p"]=="f116r": one=q; g0=g
        mx=np.array(mx); obs=np.array(obs); bk=mx.max(0); so=np.sort(mx,0); ob=np.sort(obs)
        others=np.array([(mx>c).sum(0).mean() for c in(10,15,20)])
        print(f"{which} {sc} | {'word frame' if frames else 'no frame'} | {kind} | {'116r left out' if skip else 'all in'} | LL {ll:.1f} | mu {th[0]:.2f} page {th[1]:.2f} line {th[2]:.2f} rho {th[3]:.2f} rho@par {th[4]:.2f} last {th[5]:.2f} run {th[6]:.2f} | this page p {(one>=g0-1e-6).mean():.4f} | any page p {(bk>=g0-1e-6).mean():.4f} | mean book max {bk.mean():.1f} (real 1st {ob[-1]:.1f} 2nd {ob[-2]:.1f}; model 2nd {so[-2].mean():.1f}) | pages over 10,15,20 model {others.round(1)} real {[(int((obs>c).sum())) for c in(10,15,20)]} | {time.time()-t:.0f}s",flush=True)
