"""Follow-up 2: what could each block have shown at the page turn, and do plants and stars really differ?"""
import sys; sys.path[:0]=["jumpslide"]
from run import *
def blocks(t):
    W=t.pieces(5); o={}
    for g in G:
        K=5 if g in LONG else 2; q=[]
        for s,ns in G[g].items():
            u={UNIT[n]["pos"]:n for n in ns if n in W and UNIT[n]["ok"]}; A=Acc()
            for n in ns:
                if n in W: [A.add("in",float(W[n][0][i]@W[n][0][i+1]),W[n][1][i]*W[n][1][i+1]) for i in range(K-1)]
            for a,c in(("af","ab"),("bf","bb")):
                if a in u and c in u: A.add("t",float(W[u[a]][0][-1]@W[u[c]][0][0]),W[u[a]][1][-1]*W[u[c]][1][0])
            if "t" in A: q.append((A.r("in")-A.r("t"),1/(1/A["in"][1]+1/A["t"][1])**.5))
        o[g]=q
    return o
def f(a): l,k=a; return l,blocks(Text(*make(KINDS[l],k)))
if __name__=="__main__":
    L=["a key per page, weak","a key per page, matched","a key per side, matched","c copy fresh, matched","c copy page, matched","c copy carry, matched","a key per sheet, matched","d drift, one page"]; R=defaultdict(list); rng=np.random.default_rng(2)
    with PPE(5) as p:
        for l,o in p.map(f,[(l,k) for l in L for k in range(34)]): R[l].append(o)
    print("share of known texts with a page-turn jump at p <= .05, block by block (mean jump x1000)")
    for l in L: print(f"{l:28s}","  ".join(f"{g[:8]} {np.mean([flip(*zip(*o[g]),rng,1000)[1]<=.05 for o in R[l]]):.2f} ({1e3*np.mean([flip(*zip(*o[g]),rng,10)[0] for o in R[l]]):+.1f})" for g in G))
    for s in("ZL","IT"):
        o=blocks(Text(load(s))); w=lambda q:np.average([x for x,_ in q],weights=[y for _,y in q]); print(s,{g:round(float(w(q))*1e3,2) for g,q in o.items()})
        S=o["stars, scribe 3"]; print("   stars sheet by sheet",[round(float(x)*1e3,1) for x,_ in S]); print("   stars, 90% range from redrawn sheets",np.quantile([w([S[i] for i in rng.integers(0,len(S),len(S))]) for _ in range(4000)],[.05,.95]).round(4)*1e3)
        for nm,A in(("plants A",o["plants A, scribe 1"]),("plants A+B",o["plants A, scribe 1"]+o["plants B, scribe 2"]),("all others",sum([q for g,q in o.items() if g!="stars, scribe 3"],[])),("bathing",o["bathing, scribe 2"])):
            d=w(A)-w(S); X=A+S; z=[]
            for _ in range(5000): i=rng.permutation(len(X)); z.append(w([X[j] for j in i[:len(A)]])-w([X[j] for j in i[len(A):]]))
            print(f"   {nm} minus stars {d*1e3:+.2f} two-sided p {(1+(abs(np.array(z))>=abs(d)).sum())/5001:.3f}")
