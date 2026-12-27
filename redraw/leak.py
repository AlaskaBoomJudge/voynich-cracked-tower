"""Do line share, pieces and line ends still follow the page's ink, and do they alone match by sheet? python leak.py KEYDIR [pickle]"""
import sys,json,pickle,itertools
from scipy.stats import spearmanr
import draw,numpy as np
from measure import SH,PAGES,FOL,stat,tables,zs
K=sys.argv[1];R=pickle.load(open(K+'/'+(sys.argv[2] if len(sys.argv)>2 else 'pages.pkl'),'rb'));M=json.load(open(draw.C.H+'/measures.json'))
N=['share','pieces','endrate'];g=lambda p,k:np.log(R[p]['meas'][k]) if R[p] else np.nan
def loops(p):
    # small closed cells per length of line: beads and mesh, a trace of weak ink seen by eye (added after looking, not in the frozen list)
    if not R[p]:return np.nan
    l,n=draw.nd.label(R[p]['line']>128);c=np.bincount(l.ravel(),minlength=n+1)[1:];return np.log(.3+1000*((c>3)&(c<250)).sum()/R[p]['meas']['len'])
V=np.array([[g(p,k) for k in N+['boxshare','size']]+[loops(p)] for p in PAGES])
I=np.array([[np.mean(M[p]['draw'][1:4]),np.log(M[p]['draw'][0])] if M[p].get('draw') else [np.nan]*2 for p in PAGES])   # tone: lower = darker ink
np.seterr(all='ignore');import warnings;warnings.simplefilter('ignore')
lf=lambda x:np.nanmean(x.reshape(42,2,-1),1)
VL,IL=lf(V),lf(I);nm=N+['share of box','plant size on page','small loops']
def c(x,y):
    k=~np.isnan(x+y);a=spearmanr(x[k],y[k]);return f"{a[0]:6.2f} (p {a[1]:.3f})"
print(f"rank correlation         {'darkness, pages':>18}{'line width, pages':>19}{'darkness, leaves':>19}{'line width, leaves':>19}")
for j,n in enumerate(nm):print(f"{n:24}",'  '.join(c(a[:,j],s*b[:,i]) for a,b in((V,I),(VL,IL)) for i,s in((0,-1),(1,1))))
ns=[sum(s['k'][0]==b for s in SH) for b in 'ABCDEFG'];p=[np.array(list(itertools.permutations(range(n)))) for n in ns]
G=np.indices([len(x) for x in p]).reshape(7,-1);DL=[x[i] for x,i in zip(p,G)]
def t(n,X):
    X=zs(X).reshape(21,2,-1);out=[]
    for u in(None,np.arange(21)>0):
        T=tables(X[:,0],X[:,1],u)
        P=DL if u is None else None
        if u is not None:
            q=[np.array(list(itertools.permutations(range(len(a[0]))))) for a in T];gg=np.indices([len(x) for x in q]).reshape(len(q),-1);P=[x[i] for x,i in zip(q,gg)]
        x=stat(T,P);out.append(f"diff {x[0]:6.3f} p {(x[1:]>=x[0]-1e-9).mean():.4f}")
    print(f"{n:42}",' | '.join(out))
print('\nmatch by sheet from numbers alone, all deals inside booklets                (right: first sheet left out)')
t('share + pieces + ends (THE LEAK CHECK)',VL[:,:3])
for j in range(6):t('  '+nm[j]+' alone',VL[:,[j]])
A=np.c_[np.ones(42),IL];Z=VL[:,:3]-A@np.linalg.lstsq(A,VL[:,:3],rcond=None)[0];t('three, ink and width taken out',Z)
t('three + small loops',VL[:,[0,1,2,5]]);t('box share + pieces + ends',VL[:,[3,1,2]]);t('three, only the part that follows ink',A@np.linalg.lstsq(A,VL[:,:3],rcond=None)[0]);t('ink darkness + line width themselves',IL)
print('\nspread between leaves (sd of log):',dict(zip(nm,VL.std(0).round(2).tolist())))
