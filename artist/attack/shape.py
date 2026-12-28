"""4. No AI readers. FIXED BEFORE any group difference in these eight measures was computed (2026-12-27).
Not blind: I had already seen the picture sorted by scribe and the group table of meas.json (width, line length, solid share), so
I knew that scribe 2 plants look heavy at the root. Width and amount of line are therefore kept apart (set SIZE), and for set SHAPE
every plant shadow is first stretched to one box, 600 wide by 900 high, so that width itself is gone.
SIZE : width/height; line length at height 900.
SHAPE: fill (dark share of the box); sym (overlap with its mirror image); neck (thinnest dark width, 10th of 100, rows 20 to 80%);
       rootspan (left to right reach, lowest 15%); rootmass (share of dark in lowest 25%); topmass (highest 25%);
       edge (outline length / root of area); pieces (separate parts over 500 px).
Sheet = mean of 4 pages, then z over the 16 sheets. Likeness of a pair = minus distance. Frozen score, 576 deals.
Second test: nearest group mean, learned on three booklets, tried on the fourth; balanced share right; same 576 deals, learned anew.
python shape.py PAGES.PKL"""
import sys,pickle
from base import *
from PIL import Image
from scipy import ndimage as nd
R=pickle.load(open(sys.argv[1],'rb'))
def one(p):
    m=np.asarray(Image.fromarray(R[p]['shape']).resize((600,900),Image.BILINEAR))<128;w=m.sum(1);t=m.sum();l,n=nd.label(m);c=np.bincount(l.ravel())[1:]
    lo=np.where(m[765:].any(0))[0];e=(m&~nd.binary_erosion(m)).sum()
    return [m.mean(),(m&m[:,::-1]).sum()/(m|m[:,::-1]).sum(),np.percentile(w[180:720],10),np.ptp(lo) if len(lo) else 0,m[675:].sum()/t,m[:225].sum()/t,e/np.sqrt(t),(c>500).sum()]
NA='fill sym neck rootspan rootmass topmass edge pieces'.split()
V=np.array([np.mean([one(p) for p in PG[s]],0) for s in SH]);SZ=np.array([mean('wh'),mean('len')]).T
z=lambda v:(v-v.mean(0))/v.std(0)
def dist(Z):return np.array([-np.linalg.norm(Z[a]-Z[b]) for a,b in PA])
B=np.array([s[0] for s in SH])
def loo(Z,o):
    y=np.isin(range(16),list(o));h=np.zeros(16,bool)
    for b in 'DEFG':
        tr=B!=b;m1=Z[tr&y].mean(0);m0=Z[tr&~y].mean(0);h[~tr]=((np.linalg.norm(Z[~tr]-m1,axis=1)<np.linalg.norm(Z[~tr]-m0,axis=1))==y[~tr])
    return (h[y].mean()+h[~y].mean())/2,h
for n,v in(('SIZE',SZ),('SHAPE',V),('BOTH',np.c_[SZ,V]),('SHAPE without root measures (look)',V[:,[0,1,2,5,6,7]]),('width only',SZ[:,:1]),('line length only',SZ[:,1:])):
    Z=z(v);s,p=test(rk(dist(Z)));b,h=loo(Z,T);q=np.mean([loo(Z,o)[0]>=b-1e-9 for o in DE]);print(f'{n:36s} score {s:+.3f} p {p:.4f} | left-out booklet {b:.2f} right, p {q:.4f}, wrong:',' '.join(SH[i] for i in np.where(~h)[0]),'| likeness to readers',' '.join(f'{d} {np.corrcoef(rk(dist(Z)),x)[0,1]:+.2f}' for d,x in X.items()))
print('\nSINGLE MEASURES (8 looks; .05/8 = .006)');[print(f'{n:9s} scribe 1 {V[[ix[s] for s in S1],j].mean():.3f}  scribe 2 {V[[ix[s] for s in S2],j].mean():.3f}  F1 {V[ix["F1"],j]:.3f}  p {two(V[:,j]):.4f}') for j,n in enumerate(NA)]
def out(x,Z):Z=np.column_stack([np.ones(120),*Z]);return x-Z@np.linalg.lstsq(Z,x,rcond=None)[0]
zs=[rk(dist(z(SZ)[:,[j]])) for j in(0,1)];zv=[rk(dist(z(V)[:,[j]])) for j in range(8)]
print('\nREADERS with it taken out');[print(f'{d:9s} size out {"%+.3f p %.4f"%test(out(x,zs))} | shape out {"%+.3f p %.4f"%test(out(x,zv))} | both out {"%+.3f p %.4f"%test(out(x,zs+zv))}') for d,x in X.items()]
print('SHAPE with size taken out %+.3f p %.4f'%test(out(rk(dist(z(V))),zs)))
