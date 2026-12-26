"""The shortfall count: which words are missing on first lines, against lower lines of the same pages?"""
import sys; sys.path.insert(0,"reduced/attack")
from ptlib import *
q=lambda x:np.quantile(x,[.025,.975])
def tall(w): return any(c in "ktTK" for c in w)
F={"k+ch/sh":lambda w:"kC" in w or "kS" in w,"t+ch/sh":lambda w:"tC" in w or "tS" in w,"k+e":lambda w:"ke" in w,"  k+one e":lambda w:re.search("ke(?!e)",w),"  k+ee..":lambda w:"kee" in w,"  qok+e":lambda w:w.startswith("qoke"),"  ok+e":lambda w:w.startswith("oke"),"  k+e at start":lambda w:w.startswith("ke"),"t+e":lambda w:"te" in w,"k+a,o,other":lambda w:re.search("k(?![CSe])",w),"  qok+a,o,other":lambda w:re.search("^qok(?![CSe])",w),"  ok+a,o,other":lambda w:re.search("^ok(?![CSe])",w),"  k.. at start":lambda w:re.search("^k(?![CSe])",w),"  lk":lambda w:"lk" in w,"t+a,o,other":lambda w:re.search("t(?![CSe])",w),"cth, ckh":lambda w:"T" in w or "K" in w,
"no tall, starts ch/sh":lambda w:not tall(w) and w[0] in "CS","no tall, starts och/osh":lambda w:not tall(w) and w[:2] in("oC","oS"),"no tall, other ch/sh":lambda w:not tall(w) and w[0] not in "CS" and w[:2] not in("oC","oS") and set(w)&set("CS"),"no tall, starts a":lambda w:not tall(w) and w[0]=="a","no tall, starts o + a,l,r,d":lambda w:not tall(w) and w[0]=="o" and w[:2] not in("oC","oS"),"no tall, rest":lambda w:not tall(w) and w[0] not in "CSao" and not set(w)&set("CS")}
def line(n,W,x,extra=""):
    b=W.boot(x); e,o=x.sum(0)[:2]; l,h=q(b[:,0]-b[:,1]); print(f"  {n:28s} expected {e:6.0f} seen {o:5.0f}  missing {e-o:+6.0f} [{l:+.0f},{h:+.0f}]  seen/expected {o/e if e else 0:.2f} {extra}")
if __name__=="__main__":
    for src in("ZL","IT"):
        P=pages(src); W=World(P); np9=sum(map(len,W.p)); nt=W.nT.sum()
        pc=lambda t:sum(t(u) for l in W.p for u in l); print(f"\n#### {src}: {len(P)} pages, {len(W.sheets)} sheets; first-line inner words {nt}, with p/f {np9}, with cph/cfh {sum(W.n8)}; p+ch {pc(lambda u:'9C' in u)}, p+sh {pc(lambda u:'9S' in u)}, p+other {pc(lambda u:not re.search('9[CS]',u))}")
        print("  what stands before p (p+ch/sh | p+other):",dict(Counter(left(u,u.index("9")) for l in W.p for u in l if re.search("9[CS]",u))),dict(Counter(left(u,u.index("9")) for l in W.p for u in l if not re.search("9[CS]",u))))
        R=W.classes(F); [line(n,W,x) for n,x in R.items()]
        print("  -- by scribe+style: seen/expected (expected)")
        for st in sorted(set(W.st)):
            m=np.array(W.st)==st; nm=P[int(np.flatnonzero(m)[0])]["st"]
            if W.nT[m].sum()<250: continue
            print("   ",nm,int(W.nT[m].sum()),"p share %.2f"%(sum(len(W.p[i]) for i in np.flatnonzero(m))/W.nT[m].sum())," | ".join(f"{n.strip()} {x[m,1].sum()/max(x[m,0].sum(),.1):.2f} ({x[m,0].sum():.0f})" for n,x in R.items() if n in("k+ch/sh","t+ch/sh","k+e","t+e","k+a,o,other","t+a,o,other","no tall, starts ch/sh","no tall, starts och/osh","no tall, starts a","no tall, starts o + a,l,r,d","no tall, rest")))
        # families
        print("  -- families: surplus of the p words, and what is missing among candidate plain words (missing beyond an even thinning)")
        even=1-(np9+sum(W.n8))/nt
        fam={"pche-":["9Ce","9Se"],"opche-":["o9Ce","o9Se"],"pcho-":["9Co","9So"],"opcho-":["o9Co","o9So"],"pa-":["9a"],"opa-":["o9a"],"po-":["9o"],"opo-":["o9o"]}
        ex={"pchedy":"9Cedy","pchey":"9Cey","pchdy":"9Cdy","opchedy":"o9Cedy","opchey":"o9Cey","opchdy":"o9Cdy","pchor":"9Cor","pchol":"9Col","opchor":"o9Cor","opchol":"o9Col","par":"9ar","opar":"o9ar","opaiin":"o9aiin","opal":"o9al","pol":"9ol","por":"9or"}
        def cand(u):
            i=u.index("9"); a,r=u[:i],u[i+1:]
            if r[0] in "CS": z=r[1:]; return {"drop p":[a+r],"k+ch":[a+"k"+r],"t+ch":[a+"t"+r],"k+e":[a+"ke"+z],"k+ee":[a+"kee"+z],"k alone":[a+"k"+z],"t+e":[a+"te"+z],"t alone":[a+"t"+z]}
            return {"drop p":[a+r],"k":[a+"k"+r],"t":[a+"t"+r],"k+e":[a+"ke"+r]}
        for n,u in ex.items():
            s_=u.replace("9C","9S"); T=[w for l in W.p for w in l]; got=sum(w in(u,s_) for w in T); low=W.nT@np.array([sum(1 for w in g["L"] if w in(u,s_))/max(1,len(g["L"])) for g in P])
            if got<5: continue
            o=[]
            for k,ws in cand(u).items():
                ws=list(dict.fromkeys(ws+[w.replace("C","S",1) for w in ws if "C" in w and "9C" in u])); x=sum(np.c_[[W.pr(i,w)*W.nT[i] for i in range(len(P))],[(np.array(W.T[i])==w).sum() if W.T[i] else 0 for i in range(len(P))]] for w in ws); e,ob=x.sum(0); b=W.boot(x); d=q(even*b[:,0]-b[:,1]); o.append(f"{k} {sh(ws[0])} {e:.0f}/{ob:.0f} ({even*e-ob:+.0f} [{d[0]:+.0f},{d[1]:+.0f}])")
            print(f"    {n:8s} surplus {got-low:4.0f} | "+" | ".join(o))
