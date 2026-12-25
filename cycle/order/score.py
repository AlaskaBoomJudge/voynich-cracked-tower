import os; os.environ["OPENBLAS_NUM_THREADS"]="4"
import sys; sys.argv=["x"]
from lib import *
import pages,stars,zodiac
rng=np.random.default_rng(2026)
def top(z,p1,nm,k=6): return "; ".join(f"{'/'.join(map(str,nm[i])) if isinstance(nm[i],tuple) else nm[i]} z {z[i]:.1f} (alone p {p1[i]:.3f})" for i in np.argsort(-z)[:k])
for ed in("ZL","IT"):
    print("\n=====",ed)
    pg=pages.setup(ed); D=pages.design(pg); u=[p["w"] for p in pg]; p,z,p1=D.test(u,rng,4000); print("PAGES",len(pg),"looks",len(z),"family p %.4f"%p,"\n  ",top(z,p1,D.names,10)); Zp={n:(z[i],p1[i]) for i,n in enumerate(D.names)}
    print("   steps asked about, pages in book order, all scribes: "+"; ".join(f"T{T} {k} z {Zp['pos',T,k,'all'][0]:.1f}" for T in(7,12,28,29,30) for k in("same","smooth") if ('pos',T,k,'all') in Zp))
    for q in sorted({p["q"] for p in pg}):
        r=pages.setup(ed,drop=q); E=pages.design(r); pp,zz,_=E.test([p["w"] for p in r],rng,500); print("   without quire",q,"family p %.3f"%pp,"largest",E.names[int(zz.argmax())])
    r=stars.setup(ed); E=stars.design(r); f,nm=stars.post(E.names); p,z,p1=E.test([x["w"] for x in r],rng,4000,f); print("STAR LIST",len(r),"paragraphs, family p %.4f"%p,"\n  ",top(z,p1,nm,9))
    V=zodiac.setup(ed); zo=[]
    P=[];O=[];T=[]
    for k in("L","C"):
        w=V[k]; G=zodiac.Z([len(x) for x in w]); X,Xa,Xb,N,_=feats(w); T.append(G.fit(X,Xa,Xb)[[1,2,4]]); O.append(G.null(rng,4000)[:,[1,2,4]])
    t=np.concatenate(T); O=np.concatenate(O,1); m,s=O.mean(0),O.std(0); z=(t-m)/s; Q=((O-m)/s).max(1); print("ZODIAC element, mode, day/night: family p %.4f"%(((Q>=z.max()).sum()+1)/4001),dict(zip([a+b for a in("labels ","circles ") for b in("element","mode","day/night")],z.round(1))))
