import sys; sys.path.insert(0,"pixels/attack_numbers")
from lib import *
def get(f): PG=load(f); return PG,metas(PG)
if __name__=="__main__":
    for nm,f in(("ZL","data/raw/zl/ZL3b-n.txt"),("IT","replication/IT2a-n.txt")):
        PG,M=get(f); o=prep(PG,M); print("=====",nm,len(PG),"pages",len(o.n),"lines",int(o.n.sum()),"words")
        H=o.g.astype("U3"); h=np.array([g[0] for g in H]); A=np.array([g[1] for g in H]); I=np.array([g[2] for g in H]); good=np.isin(A,["A","B"])
        s1=good&(h=="1"); s23=good&np.isin(h,["2","3"])
        rv=lambda a,b: fnum(a)==fnum(b) and side(a)=="r" and side(b)=="v"; vr=lambda a,b: side(a)=="v" and side(b)=="r" and fnum(b)!=fnum(a)
        for n,ok in(("scribe 1",s1),("scribe 1 herbal",s1&(I=="H")),("scribes 2+3",s23),("scribe 2",good&(h=="2")),("scribe 3",good&(h=="3")),("2 bathing",good&(h=="2")&(I=="B")),("3 star pages",good&(h=="3")&(I=="S")),("herbal B 2+3",s23&(I=="H")),("2+3 without herbal",s23&(I!="H"))):
            show(n,run(o,ok,PG))
            if nm=="IT" and n not in("scribe 1","scribes 2+3"): continue
            show("   identical words out",run(o,ok,PG,ident_out=True))
            show("   recto to verso of one leaf",run(o,ok,PG,turn=rv)); show("   verso to next recto",run(o,ok,PG,turn=vr))
            show("   same-page pairs in another paragraph",run(o,ok,PG,samepar=False))
        o2=prep(PG,M,rel=True)
        for n,ok in(("scribe 1",s1),("scribes 2+3",s23)): show(n+" top/middle/bottom taken out",run(o2,ok,PG)); show(n+" quires redrawn",run(o,ok,PG,clus="quire")); show(n+" distance 45+",run(o,ok,PG,lo=45))
        # likeness by distance, same page; same against other paragraph
        for n,ok in(("scribe 1",s1),("scribes 2+3",s23),("bathing",good&(h=="2")&(I=="B")),("stars",good&(h=="3")&(I=="S"))):
          for io in(False,True):
            F=far(o,ok,io); t=table(o,ok,PG,ident_out=io,lo=0); a,b,dp,st,s,w,bn=t; f=np.array([F.get(g,0) for g in o.g[a]]); same=o.par[a]==o.par[b]
            print(n,"identical out" if io else "","| words apart 0-8,8-25,25-45,45-70,70-100,100-140")
            for lab,m in(("same page same par",(dp==0)&same),("same page other par",(dp==0)&~same),("over the turn",dp==1)): print("   %-20s"%lab,[round(1000*((s-f*w)[m&(bn==k)].sum()/max(1,w[m&(bn==k)].sum())),1) for k in range(6)],"pairs",[int((m&(bn==k)).sum()) for k in range(6)])
