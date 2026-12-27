"""Added after the Voynich result (not in the protocol): could the test have seen real private words if they were written in Voynich words?
Real books in pamphlet order, every book word replaced by a fixed Voynich word of the same frequency rank (a code book). mix = share of tokens left in place, the rest trade places inside their group."""
import sys; sys.path[:0]=["sheetwords"]; from run import *
def job(j):
    n,mix=j; r=random.Random(n); P=fill(books()[n],FULL,"pamphlet",n+"full0")
    if not P: return None
    y=Lay(ZL); g=np.random.default_rng(5); O,kx=Rivals(y,g).chain(False,3,True); A="?"+"".join(sorted({c for w in y.W for c in w})); v=Counter(y.W); rk=lambda c:sorted(c,key=lambda w:(-c[w],zlib.crc32(w.encode())))
    V=rk(v); seen=set(V)
    for pos,x in kx:
        for row in x.reshape(-1,26)[::3]:
            w="".join(A[c] for c in row if c)
            if w not in seen: seen.add(w); V.append(w)
    B=rk(Counter(w for p in P for l in P[p] for w in l)); M=dict(zip(B,V[:len(v)]+r.sample(V[len(v):],len(V)-len(v)))); P={p:[[M[w] for w in l] for l in L] for p,L in P.items()}
    if mix<1:
        for grp in {PS[p][1] for p in P}:
            q=[(p,i,k) for p in P if PS[p][1]==grp for i,l in enumerate(P[p]) for k in range(len(l)) if r.random()>mix]; w=[P[p][i][k] for p,i,k in q]; r.shuffle(w)
            for (p,i,k),x in zip(q,w): P[p][i][k]=x
    return j,analyze(P,str(j))
def kept(P):
    """how often re-dealt halves give back a rare word of that same leaf"""
    y=Lay(P); V=Rivals(y,np.random.default_rng(0)); c=Counter(V.id.tolist()); own=[{h for h in V.id[y.leaf==i].tolist() if LOW<=c[h]<=HIGH} for i in range(len(y.L))]; O=V.halves(10); return np.mean([sum(h in own[l] for h,l in zip(o.tolist(),y.leaf)) for o in O])/sum(LOW<=c[h]<=HIGH for h in V.id.tolist())
if __name__=="__main__":
    from concurrent.futures import ProcessPoolExecutor; import types; Q=types.SimpleNamespace(); exec("".join(open("sheetwords/report.py",encoding="utf8").read().split("def yes(d):")[1:]).split("SC=")[0].join(["def yes(d):",""]),Q.__dict__)
    B=[n for n,W in books().items() if len(W)>=31190]
    print(f"rare words of a leaf that rival b gives back on the same leaf: Voynich {kept(ZL):.0%}, books {np.mean([kept(fill(books()[n],FULL,'pamphlet',n+'full0')) for n in B]):.0%}")
    with ProcessPoolExecutor(4) as p: X=[x for x in p.map(job,[(n,m) for m in(1,.5,.3) for n in B]) if x]
    pickle.dump(X,open(OUT/"power.pkl","wb"))
    for m in(1,.5,.3):
        d=[d for (n,k),d in X if k==m]; f=lambda i,k:np.mean([x["p_"+k][i]<=.05 for x in d]); print(f"kept in place {m:.0%}: {len(d)} books, Q1 size {np.mean([x['obs'][0] for x in d]):.2f} (a {np.mean([x['a'][0] for x in d]):.2f} b {np.mean([x['b'][0] for x in d]):.2f}); seen by a {f(0,'a'):.2f}, by b {f(0,'b'):.2f}, full rule {np.mean([Q.yes(x)['q1']<=.05 for x in d]):.2f}; clear private words {np.mean([x['obs'][4] for x in d]):.0f} (b {np.mean([x['b'][4] for x in d]):.0f}); Q2 alone {np.mean([Q.yes(x)['alone']<=.05 for x in d]):.2f}, crowded near-copies {np.mean([x['q2']['p_crowd']<=.05 for x in d]):.2f} (x{np.mean([x['q2']['crowd'] for x in d]):.2f}); Q3 sheet {np.mean([Q.yes(x)['travel_sheet']<=.05 for x in d]):.2f} any {np.mean([Q.yes(x)['travel_any']<=.05 for x in d]):.2f}")
