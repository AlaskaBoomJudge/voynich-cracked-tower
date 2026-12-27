import csv,sys; import numpy as np; from collections import defaultdict
M=sys.argv[1] if len(sys.argv)>1 else 'starink/measure.csv'; NEW=len(sys.argv)<2
R=list(csv.DictReader(open(M,encoding='utf8'))); PG=list(dict.fromkeys(r['page'] for r in R)); OLD=('f104v','f115r','f105r'); FR=[p for p in PG if p not in OLD]; N=10000; f=float
def det(v,y):
    """take out the straight top-to-bottom line"""
    g=np.isfinite(v)
    return v-np.polyval(np.polyfit(y[g],v[g],1),y) if g.sum()>3 else v*np.nan
D={}
for p in PG:
    S=sorted([r for r in R if r['page']==p and r['kind']=='star'],key=lambda r:f(r['y'])); L=defaultdict(list)
    for r in R:
        if r['page']==p and r['kind']=='word': L[int(r['line'])].append(r)
    K=sorted(k for k in L if min(int(r['j']) for r in L[k])<=3); n={k:int(L[k][0]['n']) for k in K}; me=lambda k,c,q: np.mean([f(r[c]) for r in L[k] if q(int(r['j']))] or [np.nan])
    Z=dict(first=lambda k:lambda j:j<=3,mid=lambda k:lambda j:4<=j<=6,last=lambda k:(lambda j:j>n[k]-3) if n[k]>=7 else (lambda j:False))
    ly=np.array([me(k,'y',Z['first'](k)) for k in K]); sy=np.array([f(r['y']) for r in S]); near=np.argsort(abs(sy[:,None]-ly),1)[:,:2]
    d=dict(raw=dict(star=np.mean([f(r['dark']) for r in S]),words=np.nanmean([me(k,'dark',lambda j:1) for k in K]),sskin=np.mean([np.log(f(r['skin'])) for r in S]),wskin=np.log(np.nanmean([me(k,'skin',lambda j:1) for k in K]))),red=np.array([r['color']=='RED' for r in S]),near=near,ly=ly)
    d['star']=det(np.array([f(r['dark']) for r in S]),sy); d['sskin']=det(np.log([f(r['skin']) for r in S]),sy)
    if NEW: d['top'],d['bot']=[det(np.array([f(r[c]) for r in S]),sy) for c in('top','bottom')]
    for z in Z:
        l=det(np.array([me(k,'dark',Z[z](k)) for k in K]),ly); d['L'+z]=l; b=det(np.log(np.array([me(k,'skin',Z[z](k)) for k in K])),ly); d['K'+z]=b
        d[z]=np.nanmean(l[near],1); d['k'+z]=np.nanmean(b[near],1); d['one'+z]=l[near[:,0]]
    d['prev']=np.r_[np.nan,d['star'][:-1]]; d['wprev']=np.r_[np.nan,d['first'][:-1]]; d['wnext']=np.r_[d['first'][1:],np.nan]; D[p]=d
def clean(P,ks): 
    """columns, page by page, page mean out"""
    o=[]
    for p in P:
        X=np.array([D[p][k] for k in ks],float); X=X[:,np.isfinite(X).all(0)]
        if X.shape[1]>=4: o.append(X-X.mean(1,keepdims=True))
    return o
def pc(O):
    X=np.concatenate(O,1); 
    if len(X)>2: Q=X[2:]; X=X[:2]-(X[:2]@Q.T)@np.linalg.pinv(Q@Q.T)@Q
    return (X[0]@X[1])/np.sqrt((X[0]@X[0])*(X[1]@X[1]))
def test(P,a,b,ctl=(),show='',seed=1,draws=N,O=None,sub=None):
    """correlate a with b (given ctl); null: slide a (with its own skin, if given) round each page"""
    O=O or clean(P,(a,b)+tuple(ctl)); own=[0]+[2+i for i,c in enumerate(ctl) if c=='sskin']; r=pc(O); g=np.random.default_rng(seed); E=[]
    # a page-by-page table of cross products for every shift makes the draws quick
    T=[]
    for X in O:
        t=[]
        for k in range(X.shape[1]): Y=X.copy(); Y[own]=np.roll(X[own],k,1); t.append(Y@Y.T)
        T.append(np.array(t))
    G=sum(t[g.integers(0,len(t),draws)] for t in T)
    if len(O[0])>2: G=G[:,:2,:2]-G[:,:2,2:]@np.linalg.pinv(G[:,2:,2:])@G[:,2:,:2]
    e=G[:,0,1]/np.sqrt(G[:,0,0]*G[:,1,1]); pv=(1+(e>=r-1e-12).sum())/(draws+1)
    if show: print(f"  {show:58s} r {r:+.3f}  null {e.mean():+.3f} sd {e.std():.3f}  p {pv:.4f}  n {sum(x.shape[1] for x in O)}")
    return r,pv,e
print(f"{M}: {len(PG)} pages, {sum(len(D[p]['star']) for p in PG)} stars; fresh {len(FR)} pages, {sum(len(D[p]['star']) for p in FR)} stars. One-sided p (more alike than chance).")
print("\nMAIN"); r0,p0,_=test(FR,'star','first',show='star ~ first three words, 20 fresh pages')
print("\nTEXT CONTROL"); test(FR,'Lfirst','Lmid',show='words 1-3 ~ words 4-6, every line'); test(FR,'onemid','first',show='pretend star = words 4-6 of nearest line ~ words 1-3')
test(FR,'onelast','first',show='pretend star = last three words of nearest line ~ words 1-3')
print("  spread inside pages after trend: star %.3f, words 1-3 per line %.3f"%tuple(np.sqrt(np.mean(np.concatenate(clean(FR,(k,k)),1)[0]**2)) for k in ('star','Lfirst')))
if NEW: r=test(FR,'top','bot',show='star top half ~ star bottom half (noise check)')[0]; print(f"    -> whole-star reliability about {2*r/(1+r):.2f}")
print("\nRIVAL 1: skin, light"); test(FR,'sskin','kfirst',show='star skin ~ word skin'); test(FR,'star','sskin',show='star ink ~ own skin'); test(FR,'star','first',('sskin','kfirst'),'star ~ first three, both skins out')
test(FR,'star','last',show='star ~ LAST three words, same lines'); test(FR,'star','last',('sskin','klast'),'star ~ last three, skins out'); test(FR,'star','mid',show='star ~ words 4-6'); test(FR,'star','first',('last',),'star ~ first three given last three'); test(FR,'star','first',('last','sskin','kfirst','klast'),'star ~ first three given last three and skins')
test(FR,'star','wprev',show="star ~ words of the star above"); test(FR,'star','wnext',show='star ~ words of the star below')
print("\nRIVAL 2: down the margin in one go"); r=pc(clean(FR,('star','prev'))); g=np.random.default_rng(3); X=clean(FR,('star','star')); e=[]
for _ in range(N): e.append(pc([np.stack([(y:=g.permutation(x[0]))[1:],y[:-1]]) for x in X]))
r=pc([np.stack([x[0][1:],x[0][:-1]]) for x in X]); print(f"  star ~ star above: r {r:+.3f}, stars shuffled inside the page {np.mean(e):+.3f} sd {np.std(e):.3f}, p {(1+(np.array(e)>=r).sum())/(N+1):.4f}")
test(FR,'star','first',('prev',),'star ~ first three given the star above'); 
def rw(k):
    X=clean(FR,(k,k)); return pc([np.stack([x[0][1:],x[0][:-1]]) for x in X])
print(f"  for scale, own words ~ words of star above {rw('first'):+.3f}; line ~ next line {rw('Lfirst'):+.3f}")
print("\nRIVAL 3: paint color")
for nm,c in (('red',1),('pale',0)):
    O=[]
    for p in FR:
        m=D[p]['red']==c; X=np.array([D[p]['star'][m],D[p]['first'][m]]); X=X[:,np.isfinite(X).all(0)]
        if X.shape[1]>=3: O.append(X-X.mean(1,keepdims=True))
    test(FR,'star','first',O=O,show=nm+' centers only')
print(f"  red minus pale star ink, same page: {np.mean([D[p]['star'][D[p]['red']].mean()-D[p]['star'][~D[p]['red']].mean() for p in FR if 0<D[p]['red'].sum()<len(D[p]['red'])]):+.3f}")
O=[]
for p in FR:
    m=D[p]['red']; s=D[p]['star'].copy()
    for c in (m,~m):
        if c.any(): s[c]-=s[c].mean()
    X=np.array([s,D[p]['first']]); O.append(X-X.mean(1,keepdims=True))
test(FR,'star','first',O=O,show='star ink with page-and-color mean out')
print("\nPOWER: planted link of known size, 300 trials each"); B=clean(FR,('star','first')); g=np.random.default_rng(5)
for t in (.1,.15,.2,.25,.3,.4):
    h=0
    for i in range(300):
        O=[]
        for X in B:
            s=np.roll(X[0],g.integers(X.shape[1])); w=X[1]/np.sqrt(np.concatenate(B,1)[1].var()); sd=np.sqrt(np.concatenate(B,1)[0].var()); O.append(np.stack([s*np.sqrt(1-t*t)+t*sd*w,X[1]]))
        h+=test(FR,0,0,O=O,seed=i,draws=1000)[1]<=.05
    print(f"  true r {t:.2f}: found {h/3:.0f}%")
print("\nEXTRAS, not in the protocol")
for j in range(1,7):
    for p in FR:
        d=D[p]; L=defaultdict(list)
        for r in R:
            if r['page']==p and r['kind']=='word' and int(r['j'])==j: L[int(r['line'])]=f(r['dark'])
        K=sorted({int(r['line']) for r in R if r['page']==p and r['kind']=='word' and int(r['j'])<=3}); v=det(np.array([L.get(k,np.nan) for k in K],float),d['ly']); d['w%d'%j]=np.nanmean(v[d['near']],1)
    test(FR,'star','w%d'%j,show=f'star ~ word {j} alone')
for o in range(-4,5):
    for p in FR:
        d=D[p]; i=d['near'][:,0]+o; v=np.r_[d['Lfirst'],np.nan]; d['o']=v[np.where((i>=0)&(i<len(v)-1),i,len(v)-1)]
    test(FR,'star','o',show=f'star ~ words 1-3 of the line {o:+d} from its level')
O=[]
for X in clean(FR,('star','first')): O.append(np.array([(np.argsort(np.argsort(x))-(len(x)-1)/2)/len(x) for x in X]))
test(FR,'star','first',O=O,show='ranks inside each page')
print("\nPAGE BY PAGE (fresh, then the three known)")
for p in FR+list(OLD): print(f"  {p} r {pc(clean([p],('star','first'))):+.2f}  words 1-3~4-6 {pc(clean([p],('Lfirst','Lmid'))):+.2f}  stars {len(D[p]['star'])}")
v=[pc(clean([p],('star','first'))) for p in FR]; print(f"  fresh pages above zero {sum(x>0 for x in v)}/20, median {np.median(v):+.2f}"); test(list(OLD),'star','first',show='three known pages')
g=np.random.default_rng(7); B=clean(FR,('star','first')); b=[pc([B[i] for i in g.integers(0,len(B),len(B))]) for _ in range(4000)]; print("  fresh, resampling pages: 95%% range %+.2f to %+.2f"%tuple(np.percentile(b,[2.5,97.5])))
v=[test([q for q in FR if q!=p],'star','first',draws=2000)[:2]+(p,) for p in FR]; print("  leave one page out: lowest r %+.3f (p %.3f, without %s), highest p %.3f"%(*min(v),max(x[1] for x in v)))
print("\nPAGE LEVEL, 23 pages"); X=np.array([[D[p]['raw'][k] for k in('star','words','sskin','wskin')] for p in PG]).T; X=X-X.mean(1,keepdims=True); print(f"  star ~ words {pc([X[:2]]):+.2f}; skins out {pc([X]):+.2f}"); g=np.random.default_rng(9)
Q=X[2:]; A=X[:2]-(X[:2]@Q.T)@np.linalg.pinv(Q@Q.T)@Q; print(f"  shuffle p {np.mean([pc([np.stack([g.permutation(A[0]),A[1]])])>=pc([A])-1e-12 for _ in range(N)]):.4f} (pages treated as separate)")
print("  mean darkness: stars %.3f, words %.3f"%tuple(np.mean([D[p]['raw'][k] for p in PG]) for k in('star','words')))
