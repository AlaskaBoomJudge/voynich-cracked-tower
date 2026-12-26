# Checks two published statements against our text: (1) stars-section pages drift down the page (-dy to -ey; t to k); (2) few "ho" words at the end of f116r
import sys; sys.path.insert(0,"switch116"); from run import *
SG["dy/ey"]=lambda w:(w.endswith("dy"),w.endswith("ey"))
def ho(w): return bool(re.search("[CSTKPF]o[lrktpfTKPF]",w)),not re.search("[CSTKPF]o[lrktpfTKPF]",w)
SG["ho word"]=ho
for rd,P in(("ZL",Z()),("IT2a",I2())):
    pg=[p for p in P if re.match(r"f(10[3-8]|11[1-6])[rv]$",p) and len(P[p][0])>=12]; print("==",rd,len(pg),"pages",pg)
    for s in("k/t","dy/ey","edy/ey"):
        for skip in(0,1):
            U=[];
            for p in pg:
                if skip and p=="f116r": continue
                X=tab(P[p][0],SG[s]); h=len(X)*3//5; U.append((X[:h].sum(0),X[h:].sum(0),p))   # 3/5: f116r cut is line 30 of 50
            a=sum(u[0] for u in U); b=sum(u[1] for u in U); r=[(u[0][0]/u[0].sum()-u[1][0]/u[1].sum(),u[2]) for u in U]
            print(s,"without f116r" if skip else "all","top 3/5",a.astype(int),"%.3f"%(a[0]/a.sum()),"bottom 2/5",b.astype(int),"%.3f"%(b[0]/b.sum()),"pages where the first sign falls",sum(x>0 for x,_ in r),"of",len(r),"largest falls",[(p,round(x,2)) for x,p in sorted(r)[::-1][:4]],"largest rises",[(p,round(x,2)) for x,p in sorted(r)[:4]])
    L=P["f116r"][0]; X=tab(L,ho); print("ho words f116r 1-30",X[:30].sum(0).astype(int),"31-50",X[30:].sum(0).astype(int),"G %.1f"%G(X)[25], [w for l in L[30:] for w in l if ho(w)[0]])
    q=G(perm(X,5000))[:,25]; print("   p by line order %.4f"%((1+(q>=G(X)[25]-1e-9).sum())/5001)); tot=sum((tab(P[p][0],ho).sum(0) for p in pg if p!="f116r")); print("   other stars pages",tot.astype(int),"%.3f"%(tot[0]/tot.sum()))
    # lines not at paragraph edges
