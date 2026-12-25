"""real manuscripts: does the 15% rule for 'paragraph end' cut away the lines with most room? what share of line ends is split? what would whole-word copying give in their own shapes and measuring noise?"""
import sys; sys.path.insert(0,"..")
import numpy as np, real, score
src=open("../real.py",encoding="utf8").read()
for n in real.NAMES:
    pg,i=real.load(n); med=i["med"]
    w=np.median([np.median([d["R"]-d["L"] for d in x["lines"]]) for x in pg]); 
    out=[]
    for th in(.15,.25,.35):
        for x in pg:
            L=x["lines"]; mR=np.median([d["R"] for d in L]); ww=np.median([d["R"]-d["L"] for d in L])
            for k,d in enumerate(L): d["end"]=d["R"]<mR-th*ww or k==len(L)-1
        T=score.table(pg,med); 
        for x in pg:
            for a,b in zip(x["lines"],x["lines"][1:]): b["Wu"]=np.nan if a["split"] else b["W"]
        U=score.table(pg,med,"Wu"); out.append("cut %.2f: n %d r %+.3f unsplit %+.3f"%(th,len(T),score.link(T),score.link(U)))
    print(n,"word/column %.2f words/line %.1f fit r %.2f marked splits %.1f%% judged split %.1f%%"%(med/w,i["wl"],i["r"],100*i["marked"]/i["lines"],100*np.mean([d["split"] for x in pg for d in x["lines"]])),"|"," | ".join(out),flush=True)
    # whole-word copyist in this book's shapes: its own word stream, widths = model + noise
    rg=np.random.default_rng(1); st=[a for x in pg for d in x["lines"] for a in d["nat"]]; 
    # noise of true widths about the letter model, from line-level misfit
    R=np.array([(d["R"]-d["L"]-d["C"]) for x in pg for d in x["lines"] if not d["end"]]); m=i["wl"]; 
    res=[]
    for fac in(.5,1.):
        rr=[]
        for rep in range(4):
            k=int(rg.integers(len(st)-1)); sd=fac*np.std(R)/m**.5; P=[]
            for x in pg:
                L=x["lines"]; mR=np.median([d["R"] for d in L]); mL=np.median([d["L"] for d in L]); o=[]
                for d in L:
                    pos=mL; c=0; first=None; ls=1+rg.normal(0,.02)
                    while 1:
                        a=st[k%len(st)]
                        if a>.6*(mR-mL): k+=1; continue
                        t=max(.3*a,a+rg.normal(0,sd))*ls
                        if first is not None and pos+t>mR+.25*med: break
                        first=a if first is None else first; pos+=t; c+=a; k+=1
                    o.append(dict(L=mL,R=pos+rg.normal(0,.1*med),C=c,W=first,end=d["end"],draw=False,ok=True))
                P.append(dict(page=x["page"],sheet=x["sheet"],lines=o))
            rr.append(score.link(score.table(P,med)))
        res.append("noise x%.1f (sd %.2f words): %.3f"%(fac,sd/med,np.mean(rr)))
    print("     simulated whole-word copyist here:",res,flush=True)
