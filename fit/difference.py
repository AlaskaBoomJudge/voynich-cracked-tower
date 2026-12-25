"""Difference between Hands 2 and 3 in the additional repeated words, in raw scan pixels."""
from contrast import *
def run():
    used={(r['page'],r['text']) for r in read('ruler')}
    sites=[r for r in read('aligned_sites') if (r['page'],r['text']) not in used and r['hand'] in '23']
    ms=['span','gap','word','location','open_space','feet','lean']
    res=[]
    for quality in ['.60','.65','.70','loose']:
        for keys in ['page text','page text prior']:
            for side in ['a_','o_']:
                sel=use(sites,quality)
                blocks=defaultdict(lambda:np.zeros((2,2,len(ms)+2)))
                for g in group(sel,keys).values():
                    vals=matrix(g,side,'three')
                    if len(vals)<2:continue
                    A=np.array([x+[float(r[k])*float(r['s'])/100 for k in ms] for r,x in vals])
                    A-=A.mean(0)
                    if (A[:,:2]**2).sum()<1.e-9:continue
                    blocks[g[0]['sheet']][int(g[0]['hand'])-2]+=A[:,:2].T@A
                def stat(M):
                    aa=M[...,0,0:1];bb=M[...,1,1:2];ab=M[...,0,1:2]
                    den=aa*bb-ab**2;den=np.where(den>1.e-8,den,np.nan)
                    return ((bb+ab)*M[...,0,2:]-(aa+ab)*M[...,1,2:])/den
                m=np.stack(list(blocks.values()))
                # Pooled comparison for these two hands, plus their difference.
                def stack(A):
                    v=stat(A);both=stat(A.sum(axis=-3))
                    return np.concatenate((v[...,0,:],v[...,1,:],v[...,0,:]-v[...,1,:],both),axis=-1)
                s=stack(m.sum(0));B=12000
                w=np.random.default_rng(405).multinomial(len(m),[1/len(m)]*len(m),size=B)
                b=stack((w@m.reshape(len(m),-1)).reshape(B,*m.shape[1:]))
                lo,hi=np.nanquantile(b,[.025,.975],axis=0)
                for j,v in enumerate(s):
                    res.append(dict(quality=quality,match=keys,source=side,hand=['2','3','2-3','both'][j//len(ms)],outcome=ms[j%len(ms)],
                            diff=norm(v),lo=norm(lo[j]),hi=norm(hi[j])))
    save('other_hands',res)
    for r in res:
        if r['quality']=='.65' and r['source']=='a_' and r['outcome']=='span':print(*r.values())
if __name__=='__main__':run()
