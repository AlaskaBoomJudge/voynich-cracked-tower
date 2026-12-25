"""Added after seeing linestart.txt: (1) are the program's words simply newer everywhere? (2) does a mixture of adding and choosing sit where the book sits?"""
from linestart import *
def un_in(text):
    Sh=[[[(t,[S(w) for w in l]) for t,l in p["lines"]] for p in b["pages"]] for b in text]; ins=[Counter(w for p in b for t,l in p if not t and len(l)>2 for w in l[1:-1]) for b in Sh]; tot=sum(ins,Counter())
    return 100*np.mean([tot[w]-own[w]<=0 for b,own in zip(Sh,ins) for p in b for t,l in p if not t and len(l)>2 for w in l[1:-1] if w[0] in ADDS and len(w)>2])
def j2(a):
    p,s=a; t=make("scribe",(ex,p,"V",None),ALL,s); return {**lsm(t,s),"in":un_in(t)}
if __name__=="__main__":
    K=["drop_first","second_sign","bare_bench","unknown","page"]; r={**lsm(ALL),"in":un_in(ALL)}; o=[{**lsm(ALL[:i]+ALL[i+1:]),"in":un_in(ALL[:i]+ALL[i+1:])} for i in range(len(ALL))]
    print("book",{k:round(r[k],2) for k in K+["in"]})
    with ProcessPoolExecutor(2) as pool:
        for m in (0,.25,.5,.75,1):
            A=list(pool.map(j2,[({**HIS,"prefer":m},70000+i) for i in range(50)],chunksize=5)); f=lambda k:np.array([a[k] for a in A])
            d=np.array([a["unknown"]-a["in"] for a in A]); do=np.array([x["unknown"]-x["in"] for x in o]); ed=math.sqrt((len(o)-1)/len(o)*((do-do.mean())**2).sum()); rd=r["unknown"]-r["in"]
            print(f"existing word in {100*m:.0f}% of the marked lines, added sign in the rest: "+" ".join(f"{k} {f(k).mean():.2f} (z {(f(k).mean()-r[k])/math.hypot(se(o,k),f(k).std()):+.1f})" for k in K)+f" | unknown inside {f('in').mean():.1f} v {r['in']:.1f} | first minus inside {d.mean():.1f} v {rd:.1f} (z {(d.mean()-rd)/math.hypot(ed,d.std()):+.1f})",flush=True)
