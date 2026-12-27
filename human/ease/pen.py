import sys; sys.path[:0]=["interruptions","human","drawings"]
from rules import *; import gzip,difflib
BX=json.loads(gzip.decompress(open("interruptions/boxes.json.gz","rb").read())); D=[]
for p,L in R.items():
    if p not in BX: continue
    rows=[]; tk=[]
    raw=[(l["first"],[s for s in l["segs"]]) for l in common.read("ZL") if l["page"]==p] if False else None
    for f,w,gap in L:
        for i,x in enumerate(w): tk.append("".join(x) if x else "?"); rows.append((f,i,len(w),gap))
    b=BX[p]; sm=difflib.SequenceMatcher(None,tk,[v[0] for v in b],autojunk=False); mp={i+k:(j+k,n) for i,j,n in sm.get_matching_blocks() for k in range(n)}
    for i,(f,k,n,gap) in enumerate(rows):
        if i in mp and mp[i][1]>=4 and 0<k<n-1 and not f and tk[i]!="?":
            j=mp[i][0]; x=b[j]; g=None
            if i-1 in mp and mp[i-1][0]==j-1 and k>1 and not gap and abs(b[j-1][2]-x[2])<30: g=x[1]-b[j-1][1]-b[j-1][3]
            if x[3]>0: D.append((p,u(tk[i]),x[3],g,u(tk[i-1]) if g is not None else None))
CT=defaultdict(Counter); ALL=Counter()
for p,L in PG.items():
    for _,l in L:
        for w in l:
            if w: CT[key(p)][w]+=1; ALL[w]+=1
def fr(p,w): return ALL[w]-CT[key(p)][w] if True else 0
def fit(X,y,pg,lam=3.):
    """ridge after taking off page means"""
    P=sorted(set(pg)); ix={p:i for i,p in enumerate(P)}; g=np.array([ix[p] for p in pg]); n=np.bincount(g); c=lambda v:v-(np.bincount(g,v)/n)[g]; Xc=np.column_stack([c(X[:,j]) for j in range(X.shape[1])]); yc=c(y); return yc-Xc@np.linalg.solve(Xc.T@Xc+lam*np.eye(X.shape[1]),Xc.T@yc),Xc,yc
def run(D,joins):
    pr=Counter(z for _,w,*_ in D for z in zip(("#",)+w,w+("#",))); sg=Counter(z for _,w,*_ in D for z in w); F=[s for s,c in sg.items() if c>=20]+([z for z,c in pr.items() if c>=40] if joins else []); ix={f:i for i,f in enumerate(F)}; X=np.zeros((len(D),len(F)+1))
    for r,(p,w,*_) in enumerate(D):
        for s in w:
            if s in ix: X[r,ix[s]]+=1
            else: X[r,-1]+=1
        if joins:
            for z in zip(("#",)+w,w+("#",)):
                if z in ix: X[r,ix[z]]+=1
    pg=[d[0] for d in D]; med=defaultdict(list); [med[d[0]].append(d[2]) for d in D]; med={p:np.mean(v) for p,v in med.items()}; y=np.array([d[2]/med[d[0]] for d in D]); e,_,_=fit(X,y,pg); return e,y,X,pg,len(F)
def bins(e,y,f,pg,tag):
    B=[("0 (nowhere else)",f==0),("1 to 2",(f>0)&(f<3)),("3 to 9",(f>2)&(f<10)),("10 to 49",(f>9)&(f<50)),("50 or more",f>=50)]; print(tag); K=sorted(set(pg)); ip=defaultdict(list); [ip[p].append(i) for i,p in enumerate(pg)]; g=np.random.default_rng(1)
    d=lambda I:100*(e[I][f[I]>=50].mean()-e[I][f[I]<3].mean()); v=[d(np.concatenate([ip[K[k]] for k in g.integers(0,len(K),len(K))])) for _ in range(500)]
    for n,m in B: print(f"   seen {n:18s} on other sheets: {100*e[m].mean():+.2f}% of a mean word width  ({m.sum()} words)")
    print("   common minus rare: %+.2f [%+.2f, %+.2f]"%(d(np.arange(len(e))),*np.percentile(v,[2.5,97.5])),flush=True)
if __name__=="__main__":
    print(len(D),"words with boxes on",len({d[0] for d in D}),"pages"); f=np.array([fr(d[0],d[1]) for d in D])
    for j in (False,True): e,y,X,pg,k=run(D,j); bins(e,y,f,pg,f"\nTEST 4 word width, after {'signs and their joins' if j else 'signs only'} ({k} features), fit R2 {1-e.var()/y.var():.2f}")
    for n in (4,5,6): m=np.array([len(d[1])==n for d in D]); bins(e[m],y[m],f[m],[p for p,q in zip(pg,m) if q],f"  only words of {n} signs")
    G=[d for d in D if d[3] is not None and -30<d[3]<60]; md=defaultdict(list); [md[d[0]].append(d[2]) for d in D]; y=np.array([d[3]/np.mean(md[d[0]]) for d in G]); pr=Counter((d[4][-1],d[1][0]) for d in G); F=[z for z,c in pr.items() if c>=20]; ix={z:i for i,z in enumerate(F)}; X=np.zeros((len(G),len(F)+2))
    for r,d in enumerate(G): X[r,ix.get((d[4][-1],d[1][0]),len(F))]=1; X[r,-1]=len(d[1])/5
    e,_,_=fit(X,y,[d[0] for d in G]); bins(e,y,np.array([fr(d[0],d[1]) for d in G]),[d[0] for d in G],f"\nTEST 4b space before the word, after the two facing signs, length and page")
