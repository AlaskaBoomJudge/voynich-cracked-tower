"""Checks on the slope measurement and on the exact subset used for posts."""
from slant import *
def run():
    patches=np.load(folder/'patches.npz')['small']
    g=data()
    ix=arr(g,'index');u=patches[ix];light=np.percentile(u,88,axis=(1,2));v=np.maximum(light[:,None,None]-u,0)
    # Independently pick a peak in each of two fixed horizontal bands.
    # No predicted angle, search history or supplied centerline below the head.
    shifts=[];valid=[]
    for k,l,r in [(32,33,47),(44,24,47)]:
        pr=nd.gaussian_filter1d(v[:,k-1:k+2,:].mean(1),.87,axis=1)
        col=np.argmax(pr[:,l:r],axis=1)+l
        win=col[:,None]+np.arange(-3,4)
        mass=np.take_along_axis(pr,win,axis=1)
        center=(mass*win).sum(1)/np.maximum(.001,mass.sum(1))
        shifts.append(center);valid.append((col>l)&(col<r-1)&(mass.max(1)>14))
    m=valid[0]&valid[1]
    take=[dict(**a,alt=float(d)) for a,d,ok in zip(g,(shifts[0]-shifts[1])/2,m) if ok]
    print('different estimator',len(take),np.corrcoef(arr(take,'sweep'),arr(take,'alt'))[0,1])
    out=summary(analyze('two_bands','alt',sample=take))
    p=load('posts');keep={a['id'] for a in rows('remeasured')}
    out+=summary(analyze('posts_subset',sample=[a for a in p if a['id'] in keep]))
    for v in ['sweep','pen','bend']:
        valid=arr(g,v)
        for q in by(g,'page').values():
            # Remove a low-order spatial trend for each face. Compare like pairs with similarly filtered alternatives.
            x=arr(q,'ux')/600-1;y=arr(q,'uy')/800-1
            X=np.stack([x,y,x*x,x*y,y*y],axis=1)
            X-=X.mean(0)
            z=arr(q,v);beta=np.linalg.solve(X.T@X+1.0*np.eye(X.shape[1]),X.T@z)
            for a,b in zip(q,z-X@beta):a['flat_'+v]=b
        out+=summary(analyze('trend','flat_'+v,sample=g))
    put('robust',out)
if __name__=='__main__':run()
