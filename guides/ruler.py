import unicodedata
import match2 as M2, exam as X
from exam import *
def gnorm(s): return re.findall(r"[^\W\d_]+","".join(c for c in unicodedata.normalize("NFD",s.lower()) if not unicodedata.combining(c) or "\u1100"<=c<="\u11ff").replace("j","i").replace("v","u"))
def gbible(l):
    if l in("Latin","Italian","German"): return bible(l)
    t=open(f"{TX}/bible/{l}.xml",encoding="utf-8",errors="replace").read(); return {m[1]:gnorm(m[2]) for m in re.finditer(r'''<seg id=["']b\.([A-Z0-9]+\.\d+\.\d+)["'][^>]*>(.*?)</seg>''',t,re.S)}
def gospel(l,n): return cut(books(gbible(l),lambda b:b in NT),n)
def old(l): return books(gbible(l),lambda b:b in OT)
def own(T1,Y):  # half 1 predicts half 2, words known
    ix=np.arange(len(T1.names)); return quad(Y,T1,ix)
def pairup(s,b=500,K=130):
    A,B=halves(s,b); out=[]
    for P_,Q_ in((A,B),(B,A)):
        T1=S(P_,K); Z=S(Q_,10**6); inb=set(Z.names); keep=[i for i,w in enumerate(T1.names) if w in inb]; t=sub(T1,len(T1.names)); t.names=[T1.names[i] for i in keep]; Y=like(t,Z); u=np.array(keep); t.C=[c[np.ix_(u,u)] for c in T1.C]; t.f=T1.f[u]; out.append((T1,t,Y,u))
    return out
def ruler(s,gd,pool,seed=1,islands=6,n0=40,b=500):
    G=gd if isinstance(gd,S) else S(gd,220); g=o=n=0; ag=[]; sols=[]
    for k,(T1,t,Y,u) in enumerate(pairup(s,b)):
        R=sorted(pool.map(island,[(T1,G,seed*1000+100*k+q,n0,((40,60),(80,130),(130,220))) for q in range(islands)],chunksize=1),key=lambda z:-z[0]); c=R[0][1]; g+=quad(Y,G,c[u]); o+=own(t,Y); n+=sum(x.sum() for x in Y.C); ag.append(agree(R,4)[:100].mean()); sols.append({T1.names[i]:G.names[c[i]] for i in range(len(c))})
    both=[w for w in list(sols[0])[:100] if w in sols[1]]; return dict(gain=1000*g/n,own=1000*o/n,ratio=g/o,agree=float(np.mean(ag)),halves=float(np.mean([sols[0][w]==sols[1][w] for w in both])))
def fmt(r): return f"ruler {r['ratio']:+.2f} (gain {r['gain']:+.0f}, own {r['own']:.0f} per 1000 pairs) | searches agree {r['agree']:.2f}, halves agree {r['halves']:.2f}"
def hide(s): return disguise(s,7)[0]
def shuf(s,seed=3):
    r=random.Random(seed); o=[]
    for i,x in s: x=list(x); r.shuffle(x); o.append((i,x))
    return o
if __name__=="__main__":
    guard={}
    def G(k):
        if k not in guard: guard[k]=S(k[1]() if callable(k[1]) else old(k[1]),220)
        return guard[k]
    LAT=("Latin nature books",lambda:pl()+P("celsus*.tess")+ISI()); m=__import__("families").mods() if False else None
    with Pool(int(sys.argv[1])) as p:
        for n in(20000,9000):
            print(f"\n== {n} words",flush=True)
            J=[("Columella from "+LAT[0],cut(P("columella*.tess"),n),LAT),("same, words shuffled in sections",shuf(cut(P("columella*.tess"),n)),LAT)]
            J+=[(f"{l} from Latin Bible",gospel(l,n),("b","Latin")) for l in("Latin","Italian","Spanish","German","English","Hungarian","Finnish","Turkish","Hebrew","Korean")]
            J+=[("Italian from Spanish Bible",gospel("Italian",n),("b","Spanish")),("English from Korean Bible",gospel("English",n),("b","Korean")),("Korean from English Bible",gospel("Korean",n),("b","English"))]
            for nm,s,g in J: print(f"{nm:42s}",fmt(ruler(hide(s),G(g),p)),flush=True)
