"""Refit word boxes to the photo by where ink is (yes/no mask), never by how dark. -> starink/maps.json (x=a+b*bx+c*by, y=d+e*bx+f*by, 1400-wide frame)"""
import sys; sys.path[:0]=["human/pen","starink"]
from angle import *; import csv; from measure import BX,MP,PG
from scipy.optimize import minimize
def one(p):
    a=load(D1+p+".jpg"); d,pt,k=dark(a); m=textmask(d,pt,k).astype(float); S=nd.gaussian_filter(m,3); B=np.array([b[1:] for b in BX[p]],float); u,v=np.meshgrid(np.linspace(.05,.95,7),np.linspace(.15,.85,4)); X=(B[:,0,None]+B[:,2,None]*u.ravel()).ravel(); Y=(B[:,1,None]+B[:,3,None]*v.ravel()).ravel()
    ge=(np.r_[B[:,0]-3,B[:,0]+B[:,2]+3],np.r_[B[:,1]+B[:,3]/2]*1.); GX=ge[0]; GY=np.r_[ge[1],ge[1]]
    f=lambda M,q,x,y: nd.map_coordinates(M,[q[3]+q[4]*x+q[5]*y,q[0]+q[1]*x+q[2]*y],order=1).mean()
    sc=lambda q,M=S: f(M,q,X,Y)-.4*f(M,q,GX,GY)
    q=MP[p]; o=np.array([q['x0'],q['sx'],0,q['y0'],0,q['sy']]); cand=[(sc(o),tuple(o))]
    P=np.arange(len(X))[::9]; pr=nd.gaussian_filter(m,5); xs=B[:,0].min(); 
    for s in np.arange(1.56,2.0,.03):
        for r in (1,1.012):
            for x0 in np.arange(-60,330,14):
                for y0 in np.arange(-10,160,9):
                    t=(x0,s,0,y0,0,s*r); cand.append((nd.map_coordinates(pr,[y0+s*r*Y[P],x0+s*X[P]],order=1).mean(),t))
    top=sorted(cand[1:],reverse=True)[:12]; best=(sc(o),o)
    for _,t in [(0,o)]+top:
        r=minimize(lambda z:-sc(z*W+t),np.zeros(6),method='Nelder-Mead',options=dict(initial_simplex=np.vstack([np.zeros(6),np.eye(6)]),maxiter=900,xatol=.01,fatol=1e-6)) if [W:=np.array([12,.03,.02,8,.02,.02])] is not None else 0
        z=r.x*W+t; best=max(best,(-r.fun,z),key=lambda c:c[0])
    return p,sc(o),best[0],[float(v) for v in best[1]]
if __name__=="__main__":
    with ProcessPoolExecutor(6) as ex: R=list(ex.map(one,PG))
    for r in R: print(r[0],round(r[1],4),round(r[2],4),np.round(r[3],3))
    json.dump({r[0]:r[3] for r in R},open('starink/maps.json','w'))
