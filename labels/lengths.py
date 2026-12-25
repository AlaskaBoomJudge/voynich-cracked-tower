"""Sensitivity of the zodiac length effect to label length and measuring choices."""
from angles import *
def length_check(mode='total',skip=None,n=19999):
    rng=np.random.default_rng(289)
    num=np.zeros((n+1,4));den=np.zeros(n+1);pairs=0;corr=[]
    for p,j,t,a in blocks_of():
        if p==skip:continue
        if skip=='early' and j<16:continue
        if skip=='late' and j>=16:continue
        k=len(a)
        z=np.vstack((np.arange(k),rng.random((n,k)).argsort(1)))
        vals=np.array([len(w) if mode=='EVA' else len(units(w)) for w in a],float)
        valid=np.array([ok(w) for w in a])
        if mode=='cap':vals=np.minimum(vals,8)
        if mode=='cut':valid&=vals<=8
        if mode=='single':valid&=np.array([w in singles[p] for w in a])
        if valid.sum()<2:continue
        u=vals[valid];mean=u.mean()
        if mode=='scaled':vals=(vals-mean)/(u.std() or 1);mean=0
        # For angle check use clock gaps only on near-complete rings.
        if max(np.diff(sorted(t)+[min(t)+720]))<300:
            delta=(np.diff(np.r_[t,t[0]])%720);size=(np.roll(delta,1)+delta)/2
            if np.std(size[valid])>0 and np.std(vals[valid])>0:
                corr.append(np.corrcoef(vals[valid],size[valid])[0,1])
        v=(vals-mean)[z];x,y=v[:,:-1],v[:,1:]
        mask=valid[z[:,:-1]]&valid[z[:,1:]]
        den+=mask.sum(1)
        num[:,0]+=(mask*x*y).sum(1)
        num[:,1]+=(mask*abs(x-y)).sum(1)
        num[:,2]+=(mask*(x==y)).sum(1)
        num[:,3]+=(mask*(abs(x-y)<=1)).sum(1)
    ratio=num/den[:,None]
    print(mode,skip,'n',int(den[0]),'mean spacing r=%.3f'%np.mean(corr))
    for m,q in enumerate(('product','abs distance','exact','within 1')):
        r=ratio[:,m]
        print(' %-12s observed %.4f mean %.4f p %.5f'%(q,r[0],r[1:].mean(),np.mean(r<=r[0]+1e-10) if m==1 else np.mean(r>=r[0]-1e-10)))
if __name__=='__main__':
    singles={p:set(clean([l for l in g if l.kind=='L'],'single')) for p,g in panels('Z').items()}
    for m in ('total','EVA','cap','cut','scaled','single'):length_check(m)
    for p in ('f70v1','early','late'):length_check(skip=p)
    for lab in ('r','v'):
        rows=[rr for page,rr in panels('Z').items() if page.startswith('f72'+lab)]
        for k in ('L','C'):
            print('f72',lab,k,counts(list(clean([r for rr in rows for r in rr if r.kind==k],'concat' if k=='L' else 'token'))))
