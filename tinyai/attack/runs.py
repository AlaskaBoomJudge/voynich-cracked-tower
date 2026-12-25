"""Clue 3 (own statistic) and clue 6 (own leftovers)."""
from common import *; import pickle
rng=np.random.default_rng(21); TOP=[c for c,_ in Counter(c for n,s,W in P for _,_,w,_,_ in W for c in w).most_common(20)]
def lines(n):
    L=defaultdict(list)
    for i,j,w,a,e in dict((m,W) for m,_,W in P)[n]: L[i].append(w)
    return [L[i] for i in sorted(L)]
def M_signs(L): return np.array([[sum(w.count(c) for w in l) for c in TOP] for l in L],float)
END=["in","dy","ey","ol","or","al","ar","am","hy"]; endk=lambda w:"dy" if w[-2:]=="dy" else w[-2:] if w[-2:] in END else "?"
def M_words(L): return np.array([[sum(w[-2:]==e for w in l) for e in("in","dy","ey","ol","or","al","ar")]+[sum(w[0]==c for w in l) for c in "oqdCSyslt"] for l in L],float)
def scan(M,T):   # likelihood ratio of two multinomials (run / rest)
    n=len(M); c=np.r_[np.zeros((1,M.shape[1])),M.cumsum(0)]; t=np.r_[0,T.cumsum()]; a,b=np.triu_indices(n+1,4); k=(b-a<=n-4); a,b=a[k],b[k]
    i=c[b]-c[a]; o=c[-1]-i; ti=(t[b]-t[a])[:,None]; to=t[-1]-ti; p=c[-1]/t[-1]
    x=lambda k_,m_:k_*np.log(np.maximum(k_,1e-9)/(m_*np.maximum(p,1e-9)))+(m_-k_)*np.log(np.maximum(m_-k_,1e-9)/(m_*np.maximum(1-p,1e-9)))
    g=(x(i,ti)+x(o,to)).sum(1); q=g.argmax(); return g[q],a[q],b[q]
def test(n,f,NP):
    L=lines(n); M=f(L); T=np.array([sum(map(len,l)) if f is M_signs else len(l) for l in L],float); M=M[:,M.sum(0)>=8]; g,a,b=scan(M,T); c=1
    for r in range(NP): q=rng.permutation(len(L)); c+=scan(M[q],T[q])[0]>=g
    return c/(NP+1),a+1,b,len(L)
big=[n for n in ORDER if len(lines(n))>=10]
for nm,f in(("signs",M_signs),("word starts and ends",M_words)):
    r={n:test(n,f,200) for n in big}; p=np.array([x[0] for x in r.values()]); print(nm,"pages",len(p),"p<.05",round((p<.05).mean(),2),"p<.01",round((p<.01).mean(),2))
    c=sorted(r,key=lambda n:r[n][0])[:14]; c=list(dict.fromkeys(c+["f107r","f116r","f76v","f86v3","f81v"])); q={n:test(n,f,8000) for n in c}
    for n in sorted(c,key=lambda n:q[n][0]): print("  ",n,"lines",q[n][1],"-",q[n][2],"of",q[n][3],"p",round(q[n][0],5),"x",len(p),"=",round(min(1,q[n][0]*len(p)),3))
print("== neighbors")
rows,ln=pickle.load(open("tinyai/attack/rows.pkl","rb")); y=np.array([r[4] for r in rows]); c2=np.array([r[6] for r in rows]); wf=np.log2(np.array([r[9] for r in rows])+1.); pg=np.array([r[0] for r in rows]); li=np.array([r[1] for r in rows]); q=np.array([r[2] for r in rows])
_,pi=np.unique(pg,return_inverse=True); _,lk=np.unique([f"{a}|{b}" for a,b in zip(pg,li)],return_inverse=True); nl=np.bincount(lk)[lk]; mid=(q>1)&(q<nl-2)
def left(cols):
    X=np.column_stack([np.ones(len(y)),*cols]); X=X[mid]; r=np.full(len(y),np.nan); r[mid]=np.clip(y[mid]-X@np.linalg.lstsq(X,y[mid],rcond=None)[0],-3,3); return r
base=[ln==k for k in range(1,9)]
for nm,cols in(("length out",base),("length, word count, chain out",base+[wf,c2,c2**2])):
    r=left(cols); g=[np.where((lk==l)&mid)[0] for l in range(lk.max()+1)]; g=[x for x in g if len(x)>2]; 
    z=np.concatenate([r[x]-r[x].mean() for x in g]); off=np.cumsum([0]+[len(x) for x in g]); nb=np.ones(len(z)-1,bool); nb[off[1:-1]-1]=False; st=lambda v:(v[:-1]*v[1:])[nb].mean()/v.var()
    s=[]; lab=np.repeat(np.arange(len(g)),[len(x) for x in g])
    for _ in range(300): o=np.lexsort((rng.random(len(z)),lab)); s.append(st(z[o]))
    print(nm,"middle words, shuffled inside the line: link",round(st(z),4),"shuffled",round(np.mean(s),4),"above",round(st(z)-np.mean(s),4),"z",round((st(z)-np.mean(s))/np.std(s),1))
