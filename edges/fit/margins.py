"""Before any score: are the rectangles fine enough, and how ragged are the lines? No next-word figure is computed."""
import json,os,numpy as np
from voy import *; import score
A=json.load(open(os.path.join(R,"results/ink/aligned.json"),encoding="utf8"))
for s,sec in(("3","S"),("2",None),("1",None)):
    o,inf=build("ZL",s,sec); med=inf["med"]; D={(x["page"],d["locus"]):(d,x) for x in o for d in x["lines"]}
    E={"R":[],"L":[]};I=[];res={"R":[],"all":[]}
    per={}
    for a in A:
        k=(a["folio"],a["locus"])
        if k not in D or not D[k][0]["ok"]: continue
        d=D[k][0]
        if len(d["boxes"])!=a["n_text_words"]: continue
        for w in a["words"]:
            b=d["boxes"][w["index"]]
            if b[0]!=w["text"]or w["fit"]>.25: continue
            per.setdefault(a["folio"],[]).append((b[1],b[1]+b[3],w["x0"],w["x1"],w["index"]==len(d["boxes"])-1,b[3]))
    for f,v in per.items():
        v=np.array(v,float)
        if len(v)<15: continue
        X=np.c_[np.ones(len(v)),v[:,1]]; c=np.linalg.lstsq(X,v[:,3],rcond=None)[0]; e=(v[:,3]-X@c)/c[1]
        res["all"]+=list(e); res["R"]+=list(e[v[:,4]>0]); I+=[(b,(x1-x0)/c[1]) for b,x0,x1 in zip(v[:,5],v[:,2],v[:,3])]
    I=np.array(I) if I else np.zeros((0,2))
    mad=lambda x:1.4826*np.median(np.abs(np.array(x)-np.median(x))) if len(x) else float("nan")
    print("scribe",s,sec,"rectangle right edges against ink: pages",len(per),"words",len(res["all"]),"sd %.1f robust %.1f | last words n %d sd %.1f robust %.1f"%(np.std(res["all"]),mad(res["all"]),len(res["R"]),np.std(res["R"]) if res["R"] else np.nan,mad(res["R"])),"| word widths r",round(np.corrcoef(I.T)[0,1],3) if len(I)>3 else None)
    S=[(P,N) for x in o for i,P,N in score.slack(x,med)]; S=np.array(S)*med
    W=np.array([d["W"] for x in o for d in x["lines"] if not d["beg"]]); V=np.array([w for x in o for d in x["lines"] for w in d["nat"][1:]])
    print("   lines",len(S),"P sd %.1f robust %.1f | N sd %.1f robust %.1f | r(P,N) %.2f | first words mean %.1f sd %.1f, other words mean %.1f sd %.1f | words a line %.1f"%(S[:,0].std(),mad(S[:,0]),S[:,1].std(),mad(S[:,1]),np.corrcoef(S.T)[0,1],W.mean(),W.std(),V.mean(),V.std(),np.mean([len(d["words"]) for x in o for d in x["lines"] if not d["end"]])))
