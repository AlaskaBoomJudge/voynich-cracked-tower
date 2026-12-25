from lib import *
F=dict(like=like,same=lambda a,b:a==b,first=lambda a,b:a[0]==b[0],first2=lambda a,b:units(a)[:2]==units(b)[:2],last=lambda a,b:a[-1]==b[-1],last2=lambda a,b:units(a)[-2:]==units(b)[-2:],
 startonly=lambda a,b:units(a)[:2]==units(b)[:2] and units(a)[-2:]!=units(b)[-2:],endonly=lambda a,b:units(a)[:2]!=units(b)[:2] and units(a)[-2:]==units(b)[-2:],both=lambda a,b:units(a)[:2]==units(b)[:2] and units(a)[-2:]==units(b)[-2:] and a!=b,
 lendiff=lambda a,b:-abs(len(a)-len(b)),samelen=lambda a,b:len(a)==len(b),
 lenmatch=lambda a,b:1-abs(len(a)-len(b))/max(len(a),len(b)))
for nm,kw in (("ZL",{}),("ZL",dict(join=True)),("IT",{}),("RF",{})):
    X=voy(nm,**kw);A,pg=allpairs(X);d=A[:,2]-A[:,1]
    print(f"\n{nm} {kw}: pages {len(pg)} stretches {len(X)} inner words {sum(len(s.w) for s in X)}, mean stretch {np.mean([len(s.w) for s in X]):.2f}")
    for t,f in F.items():
        if t!="like" and nm in("IT","RF"): continue
        v=simv(X,A,f)
        print(f"  {t:10s} mean {v.mean():.3f} "+" ".join(f"{g}:{fm(bs(*excess(A,v,g)))}" for g in range(1,7)))
        if t!="like" and v.min()>=0:
            K=A[:,0].max()+1; mu=(np.bincount(A[:,0],v,K)/np.bincount(A[:,0],minlength=K))[A[:,0]]
            print("             obs/exp "+" ".join(f"{g}: {v[d==g].sum():.0f}/{mu[d==g].sum():.0f}={v[d==g].sum()/mu[d==g].sum():.3f}" for g in range(1,7)))
