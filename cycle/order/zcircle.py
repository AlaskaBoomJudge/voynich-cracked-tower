# Could ANY use of the 'closing up' number tell a circle from a slow wander on 12 panels? No word noise at all: the best possible case.
from zodiac import *
rng=np.random.default_rng(3); un=lambda a:a/np.sqrt((a**2).mean()); i,j=np.triu_indices(12,1); D=d[i,j]; far=D>=7; mid=(D>=4)&(D<=6)
def sc(y): y=y-y.mean(0); P=(y[i]*y[j]).sum(1)/(y**2).sum(1).mean(); return P[far].mean()-P[mid].mean()
r=lambda:rng.standard_normal(8)
def circ(c): t=2*np.pi*S/12; y=np.cos(t)[:,None]*r()+np.sin(t)[:,None]*r(); return np.sqrt(c)*un(y)+np.sqrt(1-c)*rng.standard_normal((12,8))
C={"wander, any directions":lambda:np.cumsum(rng.standard_normal((12,8)),0),"wander, two directions":lambda:np.cumsum(rng.standard_normal((12,2)),0)@rng.standard_normal((2,8)),"straight":lambda:PO[:,None]*r()[None],"horseshoe (gradient bent by saturation)":lambda:(PO/11.)[:,None]*r()[None]+(4*(PO/11.)*(1-PO/11.))[:,None]*r()[None],"random":lambda:rng.standard_normal((12,8))}
O={k:np.array([sc(f()) for _ in range(4000)]) for k,f in C.items()}
for c in(1,.5):
    z=np.array([sc(circ(c)) for _ in range(4000)]); print("true circle, share",c,"median closing-up %.2f"%np.median(z)); [print("   beats 95%% of [%s]: %.0f%% of circles"%(k,100*np.mean(z>np.quantile(o,.95)))) for k,o in O.items()]
