import sys; sys.path[:0]=['starink/attack','starink']
from test import *; from PIL import Image
B=load('starink/attack/own.csv'); A=load('starink/measure.csv'); C=json.load(open('sheet_survey/centers.json')); pg=[p for p in dict.fromkeys(r['page'] for r in B) if p not in OLD]
print('1. how often does pure smooth drift reach r .226, two independent drifts, noise .5'); P=table(A)
for tau in (.1,.2,.4):
    e=[]
    for _ in range(4000):
        O=[]
        for p in pg:
            s=P[p]; y=s['sy']/(s['bot']-s['top']); ch=s.setdefault(tau,np.linalg.cholesky(np.exp(-abs(y[:,None]-y)/tau)+1e-6*np.eye(len(y)))); O.append(cen(np.array([poly(ch@rng.normal(size=len(y))+.5*rng.normal(size=len(y)),y) for _ in (0,1)])))
        e.append(pc(O))
    print(f'  drift {tau}: sd {np.std(e):.3f}, share at or above .226: {np.mean(np.array(e)>=.226):.4f}')
def cols(R,v,sk='star'):
    D={}
    for p in pg:
        W=defaultdict(dict)
        for r in R:
            if r['page']==p and r['kind']=='word': W[int(r['line'])][int(r['j'])]=(f(r[v]),r['y'],int(r['n']))
        K=[k for k in sorted(W) if min(W[k])<=3]; y=np.array([np.mean([W[k][j][1] for j in W[k] if j<=3]) for k in K]); n=[max(W[k]) for k in K]; g=lambda fn:poly(np.array([np.mean([W[k][j][0] for j in W[k] if fn(j,m)] or [np.nan]) for k,m in zip(K,n)]),y)
        up=lambda a:np.r_[np.nan,a[:-1]]; dn=lambda a:np.r_[a[1:],np.nan]
        d=dict(first=g(lambda j,m:j<=3),w1=g(lambda j,m:j==1),mid=g(lambda j,m:4<=j<=6),last=g(lambda j,m:m>=7 and j>m-3),l1=g(lambda j,m:m>=7 and j==m)); d['up']=up(d['last']); d['upl1']=up(d['l1']); d['dnl1']=dn(d['l1'])
        S=sorted([r for r in R if r['page']==p and r['kind']==sk],key=lambda r:r['y']); st={c['id']:c['start'] for c in C if c['p']==p}; i=np.array([K.index(st[r['id']]) if st[r['id']] in K else -1 for r in S]); s=poly(np.array([f(r[v]) for r in S]),np.array([r['y'] for r in S])); at={k:np.where(i>=0,a[i],np.nan) for k,a in d.items()}; D[p]=(d,at|{'star':s})
    return D
for nm,R,v in (('helper pixels',A,'dark'),('own pixels',B,'dG')):
    D=cols(R,v); O=lambda a,b,t=1:[cen(np.array([D[p][t][a],D[p][t][b]])) for p in pg]
    print('2. place or time,',nm); show('star ~ last three of line before entry',O('star','up')); show('CEILING: word 1 of the entry line itself ~ same',O('w1','up')); show('CEILING: words 1-3 of the entry line ~ same',O('first','up'))
    show('star ~ words 1-3 of the entry line',O('star','first')); show('star ~ words 4-6 of the entry line',O('star','mid')); show('word 1 of the entry line ~ words 4-6',O('w1','mid'))
    show('every line: word 1 ~ last word of the line ABOVE',O('w1','upl1',0)); show('every line: word 1 ~ last word of ITS line',O('w1','l1',0)); show('every line: word 1 ~ last word of the line BELOW',O('w1','dnl1',0))
    X=[(a:=np.array([D[p][0][k] for k in('w1','upl1','l1')]))[:,np.isfinite(a).all(0)] for p in pg]; X=[x-x.mean(1,keepdims=True) for x in X]; q=lambda Z:pc([z[[0,1]] for z in Z])-pc([z[[0,2]] for z in Z]); b=[q([X[i] for i in rng.integers(0,20,20)]) for _ in range(4000)]; print(f'  above minus own, pages resampled: {q(X):+.3f} range {np.percentile(b,2.5):+.3f} to {np.percentile(b,97.5):+.3f}')
D=cols(A,'dark'); O=[cen(np.array([D[p][1]['star'],D[p][1]['up']])) for p in pg]; O=[o for o in O if o.shape[1]>=4]; Z=np.concatenate(O,1).std(1)
print('3. power of the time check (star ~ last three before the entry), planted'); 
for t in (.05,.1,.15,.2,.3):
    h=sum(shift([np.stack([np.roll(o[0],rng.integers(o.shape[1]))*np.sqrt(1-t*t)+t*Z[0]*o[1]/Z[1],o[1]]) for o in O],n=300)[1]<=.05 for _ in range(200)); print(f'  true r {t}: found {h/2:.0f}%',flush=True)
print('4. page level'); 
for nm,R,v in (('helper',A,'dark'),('own',B,'dG')):
    al=list(dict.fromkeys(r['page'] for r in R)); m=lambda p,k,c:np.mean([f(r[c]) for r in R if r['page']==p and r['kind']==k])
    for lab,Q in (('23 pages',al),('20 pages',pg)):
        X=np.array([[m(p,'star',v),m(p,'word',v),np.log(m(p,'star','skin')) if nm=='helper' else m(p,'star','skin'),np.log(m(p,'word','skin')) if nm=='helper' else m(p,'word','skin')] for p in Q]).T; X=X-X.mean(1,keepdims=True); print(f'  {nm} {lab}: r {pc([X[:2]]):+.2f}, skins out {pc([X]):+.2f}')
print('5. word boxes: share of box area holding ink, stored map against refit'); from measure import BX,MP,HR; M=json.load(open('starink/maps.json')); bad=[]
for p in pg+list(OLD):
    g=np.log(np.asarray(Image.open(HR[p]).convert('L')).astype(float)+5); k=g.shape[1]/1400; b=np.array([x[1:] for x in BX[p]],float); from scipy import ndimage as nd
    ink=(nd.uniform_filter(g,61)-g)>.25; o=[]
    for q in ([MP[p]['x0'],MP[p]['sx'],0,MP[p]['y0'],0,MP[p]['sy']],M[p]):
        u,v=np.meshgrid(np.linspace(.05,.95,9),np.linspace(.2,.8,5)); x=(b[:,0,None]+b[:,2,None]*u.ravel()).ravel(); y=(b[:,1,None]+b[:,3,None]*v.ravel()).ravel(); o.append(nd.map_coordinates(ink.astype(float),[k*(q[3]+q[4]*x+q[5]*y),k*(q[0]+q[1]*x+q[2]*y)],order=0).mean())
    print(f'  {p} {o[0]:.3f} -> {o[1]:.3f}',end='')
print()
