"""How often does the arrow test fire: (1) no direction, front tops just loosely tied to the rest; (2) no direction, one ink switch on two leaves; (3) a true front-to-back chain. 11 or 9 leaves."""
import numpy as np,itertools; from stars import SH,LV
g=np.random.default_rng(3); SG={k:np.array(list(itertools.product((1,-1),repeat=k)),np.int8) for k in(5,6,9,11)}
def test(X,lv):
    x=X-X.mean(0); x/=x.std(0); d=x[:,1]*x[:,2]-x[:,3]*x[:,0]; sh=[SH[l] for l in lv]; u=sorted(set(sh)); s=np.array([d[[q==w for q in sh]].sum() for w in u]); f=lambda v:np.mean(abs(SG[len(v)]@v)>=abs(v.sum())-1e-9); return d.mean(),f(d),f(s)
def go(tag,C,lv,extra=None,n=4000):
    L=np.linalg.cholesky(np.array(C)+1e-9*np.eye(4)); R=[]
    for _ in range(n):
        X=g.standard_normal((len(lv),4))@L.T
        if extra: X=extra(X)
        R.append(test(X,lv))
    R=np.array(R); print(f"{tag:66s} n {len(lv)} mean arrow {R[:,0].mean():+.2f} | right sign {np.mean(R[:,0]>0):.2f} | leaf p<=.05 pointing forward {np.mean((R[:,1]<=.05)&(R[:,0]>0)):.3f} | sheet p<=.05 {np.mean((R[:,2]<=.05)&(R[:,0]>0)):.3f} | arrow >= .67 {np.mean(R[:,0]>=.67):.3f}")
one=lambda l:np.outer(l,l)+np.diag(1-np.square(l)); ch=lambda a,l=.95:np.array([[1 if i==j else l*l*a**abs(i-j) for j in range(4)] for i in range(4)])
L9=[l for l in LV if l not in(104,115)]
for lv in(LV,L9):
    go("no direction, all ends equal .87",one([.87]*4),lv); go("no direction, front tops loose (.4)",one([.4,.88,.88,.88]),lv); go("no direction, front tops unrelated (0)",one([0,.88,.88,.88]),lv)
    go("true chain, .85 a step",ch(.85),lv); go("true chain, .75 a step",ch(.75),lv); go("true chain, .60 a step",ch(.60),lv)
def sw(X):
    X=X.copy(); X[1,3]+=4; X[-1,0]+=5; return X   # 104 back foot and 115 front top turned dark, as measured
go("no direction (.87) + dark 104v foot and 115r top",one([.87]*4),LV,sw)
def anysw(X):
    X=X.copy(); 
    for _ in range(2): X[g.integers(len(X)),g.integers(4)]+=4.5
    return X
go("no direction (.87) + two dark ends anywhere",one([.87]*4),LV,anysw)
