from firsts import *
def g(t): x=sh(t); return x["ydst"],x["o"]+x["q"]
for nme,lay in (("test half",te),("fitting half",tr[1:]),("all 23",h[1:])):
    r=np.array(g(lay)); J=np.array([g(lay[:i]+lay[i+1:]) for i in range(len(lay))]); se=np.sqrt((len(J)-1)/len(J)*((J-J.mean(0))**2).sum(0)); X=np.array([g(vs.Scribe(ex,HIS,random.Random(i)).write(lay)) for i in range(60)]); print(nme,"y,d,s,t and o,q share of ordinary line starts: book",(100*r).round(0),"+-",(100*se).round(1),"program",(100*X.mean(0)).round(0),"z",((X.mean(0)-r)/np.hypot(se,X.std(0,ddof=1))).round(1))
