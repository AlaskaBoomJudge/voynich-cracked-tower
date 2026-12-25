import json,sys,numpy as np
R1=json.load(open("shorthand/run1.json"));R=json.load(open("shorthand/attack/a2.json"));s=np.array(json.load(open("shorthand/noise.json"))["noise"])
CH=["Egerton","Platearius","Scot","Colours"];NEW=["Trotula","Torrella","Aegidius"]
A={a:np.array([R1[f"V|{a}|{t}|{h}"]["v"] for t in("ZL","IT") for h in "123"],float) for a in("main","eva")}
def m(x,a="main"):
    Q=A[a];lo,hi=Q.min(0),Q.max(0);x=np.array(x,float);return np.maximum(np.maximum(lo-x,x-hi),0)<=s
def c(x,a="main"): return int(m(x,a).sum())
def md(d,W): return np.nanmedian([np.array(d["v"][b],float) for b in W],0)
def show(n):
    d=R[n];x=md(d,CH);print(f"{n:42s} main {c(x)} eva {c(x,'eva')} | entropy {x[0]:.2f} kinds {x[4]:.0f} length {x[2]:.2f} rare-near {x[11]:.2f} identical {x[8]:.2f} | facts in",[i+1 for i in np.where(m(x))[0]], "" if NEW[0] not in d["v"] else f"| new works main {c(md(d,NEW))} eva {c(md(d,NEW),'eva')}")
if __name__=="__main__":
    print("named");[show(n) for n in R if not n.startswith("mix")]
    M=[n for n in R if n.startswith("mix")];print(len(M),"mixes")
    for a in A:
        z=sorted(M,key=lambda n:-c(md(R[n],CH),a));print("best by",a,"counts top:",[c(md(R[n],CH),a) for n in z[:10]],"median",np.median([c(md(R[n],CH),a) for n in M]))
        for n in z[:5]: show(n);print("    ",R[n]["d"])
    X=np.array([md(R[n],CH) for n in M]);q=X[:,4]>=1400;print("kinds>=1400:",q.sum(),"lowest entropy",np.sort(X[q,0])[:5]);
    for n in [M[i] for i in np.argsort(np.where(q,X[:,0],9))[:3]]: show(n);print("    ",R[n]["d"])
    I=np.array([m(x) for x in X]);J=np.array([m(x,"eva") for x in X]);print("mixes inside per fact main",dict(zip(range(1,22),I.sum(0).tolist())));print("eva",dict(zip(range(1,22),J.sum(0).tolist())))
    print("entropy range eva",A["eva"][:,0].min(),A["eva"][:,0].max())
    try:
        Z=json.load(open("shorthand/attack/a2_new.json"));y=sorted([(c(np.nanmedian([np.array(v[b],float) for b in NEW],0)),n) for n,v in Z.items()])[::-1];print("their recipes on 3 new Latin works:",len(y),y[:6],[k for k in y if k[1] in("Unshortened","Marks + 30 words + cuts","60 syllable signs","100 word signs")])
    except Exception as e: print(e)
