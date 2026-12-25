"""Main numbers again with own measures: test half, fitting half, uncertain spaces joined up. usage: home2.py comma|nocomma|swap"""
from own import *; from concurrent.futures import ProcessPoolExecutor
def one(a): ex,lay,ref,s=a; return all_(plain(vs.Scribe(ex,HIS,random.Random(s)).write(lay)),ref)
if __name__=="__main__":
    m=sys.argv[1]; h=sheets(comma=m!="nocomma",raw=T.load(ROOT/"replication/IT2a-n.txt") if m=="IT" else RAW); a,b=h[0::2],h[1::2]
    if m=="swap": a,b=b,a
    ex=T.words_of(a[:1]); ref=table(plain(a)); r,e=jackk(plain(b),ref); fr=all_(plain(a[1:]),table(plain(b)))
    print(m,"model page",len(ex),"judged",len(T.words_of(b)),"sheets",len(b))
    with ProcessPoolExecutor(1) as p: X=list(p.map(one,[(ex,b,ref,9000+i) for i in range(60)]))
    for k in r: v=np.array([x[k] for x in X]); print(f"{k:18s} book {r[k]:7.3f} +-{e[k]:.3f} | other half {fr[k]:7.3f} | program {v.mean():7.3f} ({v.std(ddof=1):.3f}) z {(v.mean()-r[k])/math.hypot(e[k],v.std(ddof=1)):+.1f}",flush=True)
