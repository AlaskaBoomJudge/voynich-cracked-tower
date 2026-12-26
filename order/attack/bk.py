"""Books: how often do two measures give the same order whether or not it is true; copied text, all three seeds on disk."""
import books; from books import *; from core import *; import controls as K
g5,g6="bathing, scribe 2","stars, scribe 3"; ns=sorted(p.stem for p in Path("data/raw/medieval_books").glob("*.txt") if p.stat().st_size>150000)
W={n:book(n) for n in ns}; W.update({f"copied {s}":[w for l in K.self_citation(s) for w in l] for s in(1,2,3)})
def sample(n,g,k):
    need=sum(x for s in SH[g] for p in s for x in p)
    if len(W[n])<need: return None
    r=random.Random(f"x{n}{g}{k}"); return cut(W[n],SH[g],r.randrange(len(W[n])-need+1))
eq=lambda a,b:a==b or a==b[::-1]
for g in(g5,g6):
    for lab,N,m in(("normal books",ns,6),("copied text",["copied 1","copied 2","copied 3"],25)):
        A=[];X=[];Y=[];B=defaultdict(list);wrong=[]
        for n in N:
            for k in range(m):
                s=sample(n,g,k)
                if not s: continue
                S=sims([[l for p in x for l in p] for x in s]); p={k:best(v) for k,v in S.items()}; t=list(range(len(s)))
                o=[eq(p["threes"],p[k]) for k in p if k!="threes"]; A.append(np.mean(o)); w=[near(p["threes"],p[k]) for k in p if k!="threes"]; Y.append(np.mean(w)); B[n].append((eq(p["threes"],t),near(p["threes"],t)))
                if not eq(p["threes"],t): wrong.append(np.mean(o))
        v=np.array([np.mean(x,axis=0) for x in B.values()])
        print(f"{g} {lab} n {len(A)}: threes agrees exactly with another measure {np.mean(A):.2f} (also when the order is wrong {np.mean(wrong):.2f}), shared neighbors {np.mean(Y):.2f} | true order exact {v[:,0].mean():.2f}, true neighbors {v[:,1].mean():.2f}, by text from {v[:,1].min():.2f} to {v[:,1].max():.2f}",flush=True)
for g in("plants B, scribe 2","plants A, scribe 1"):
    for lab,N,m in(("copied text",["copied 1","copied 2","copied 3"],25 if "B" in g[:9] else 4),):
        q=[]
        for n in N:
            for k in range(m):
                s=sample(n,g,k)
                if s: p=path(matrix([[l for pp in x for l in pp] for x in s],"threes"),tries=8); q.append((eq(p,list(range(len(s)))),near(p,list(range(len(s))))))
        print(g,lab,"n",len(q),"exact %.2f neighbors %.2f"%tuple(np.mean(q,axis=0)),"chance neighbors %.2f"%(2/len(SH[g])),flush=True)
