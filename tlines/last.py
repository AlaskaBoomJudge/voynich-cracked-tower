"""Post hoc: paragraph shuffle for book pairs; scribes with the stricter shuffle; false-alarm check of the whole method"""
import sys; sys.argv=["x","none"]; exec(open("tlines/more.py",encoding="utf8").read())
def lt(P): 
    pr=letterpairs(P); return table(P,{a+"/"+b:(a,b) for a,b in pr})
for nm,g in [("scribe "+h,lambda p,h=h:p["H"]==h) for h in "123"]:
    Q=[p for p in V if g(p)]; T=table(Q,{"t/k":CH["t/k"]},"tk"); e,z,p,n=excess(Q,T,R=2000,how="par"); print(nm,"paragraph shuffle",n,"| t/k",fmt(e[0],z[0],p[0]),"| t rate",fmt(e[1],z[1],p[1]),"| k rate",fmt(e[2],z[2],p[2]))
E=[]
for F in sorted(glob.glob("data/raw/medieval_books/*.txt")):
    if "SOURCE" in F: continue
    w=tok(open(F,encoding="utf8",errors="replace").read())
    if len(w)<20000: continue
    P=pour(w,V); E.append(excess(P,lt(P),R=200,how="par")[0])
E=np.concatenate(E); x=excess(V,lt(V),R=200,how="par")[0]; print("paragraph shuffle, book letter pairs",len(E),"mean",E.mean(),"95%",np.percentile(E,95),"share at or above t/k .0184",(E>=.0184).mean(),"| Voynich pairs mean",x.mean(),"share at or above .0184",(x>=.0184).mean())
# false alarms: 200 books with lines shuffled inside pages; planted: none
rng=np.random.default_rng(8); f=[]
for q in range(200):
    P=[]
    for p in V: o=perms(p,"page",1,rng)[0]; P.append(dict(p,W=[p["W"][i] for i in o]))
    e,z,pv,n=excess(P,table(P,{"t/k":CH["t/k"]}),R=200,seed=q); f.append(pv[0]<.05)
print("false alarms at .05 in 200 line-shuffled books",np.mean(f))
