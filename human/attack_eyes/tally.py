"""How often a planted scribe lands at or under the book; paragraph contrast with line role held fixed."""
from core import *
R=json.load(open("human/attack_eyes/fakes.json")); bk=dict(count=(.21,.23),raw=(.77,.24),ink=(.17,.26))
print("share of fakes with peak at or under the book's; gap in fake spreads; gap with the book's own redraw error added")
for n,x in R.items():
    print(f"{n:32s}",end="")
    for k,(b,s) in bk.items(): v=np.array([r[k][0] for r in x]); print(f" | {k} {(v<=b).sum()}/{len(v)} {(v.mean()-b)/v.std(ddof=1):+.1f} {(v.mean()-b)/np.hypot(v.std(ddof=1),s):+.1f}",end="")
    v=np.array([r["count"][1] for r in x]); print(f" | slope<=.19 {(v<=.19).sum()}/{len(v)} {(v.mean()-.19)/v.std(ddof=1):+.1f}")
print("largest paragraph contrast at 2 lines in any fake",max(r["para"][0] for x in R.values() for r in x),"of",sum(map(len,R.values())))
O=[]
for g in GR:
    for p,_ in book(g):
        L=p["lines"];w=[];li=[]
        for i,(ps,l) in enumerate(L):
            if ps: continue
            for j in range(1,len(l)-1):
                if len(l[j])>1 and not bad(l[j]): w.append(l[j]);li.append(i)
        if len(w)<30: continue
        C=sim(w,"pairs");li=np.array(li);F=abs(li[None]-li[:,None])>=4;n=F.sum(1)
        if (n==0).any(): continue
        m=(C*F).sum(1)/n;V=C-m[:,None]-m[None]+C[F].mean();T=[i for i,(ps,_) in enumerate(L) if ps]; end=[t-1 for t in T if t]; sec=[t+1 for t in T]; q=np.zeros((4,2))
        def add(k,a,b): z=V[np.ix_(li==a,li==b)]; q[k]+=z.sum(),z.size
        for e in end:
            for s in sec:
                if s==e+2: add(0,e,s)
                elif abs(s-e)>=4: add(1,e,s)
            if not {e,e-1,e-2}&set(T): add(2,e-2,e)
        for s in sec:
            if s+2<len(L) and not {s+1,s+2}&set(T): add(3,s,s+2)
        O.append(q)
O=np.array(O);f=lambda t:100*t[:,0]/t[:,1];r=np.random.default_rng(1);b=np.array([f(O[r.integers(0,len(O),len(O))].sum(0)) for _ in range(2000)])
for i,n in enumerate(("last line -> 2nd line of NEXT paragraph (2 apart)","last line -> 2nd line of a paragraph 4+ lines away","inside: last line and the line 2 above it","inside: 2nd line and the line 2 below it")): print(n,round(f(O.sum(0))[i],2),np.round(np.percentile(b[:,i],[2.5,97.5]),2),int(O.sum(0)[i,1]))
print("inside (mean of both) minus across",np.round(np.percentile((b[:,2]+b[:,3])/2-b[:,0],[2.5,50,97.5]),2))
