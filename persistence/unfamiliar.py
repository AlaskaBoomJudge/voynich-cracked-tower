"""Do the pairwise models transfer to slots occupied by forms unseen in that hand's training sample?"""
from cuts import *
def check(c,j,save=False):
    ws=corpus(c,j);a,b,wt,z=test(ws,export=True)
    f=np.array([w.half for w in ws]);s=encode([w.sheet for w in ws])[a];n=s.max()+1
    other={(w.hand,w.half,core(w.text)) for w in ws}
    unseen=np.array([(w.hand,1-w.half,core(w.text)) not in other for w in ws],int)
    nr=unseen[a]+unseen[b]
    wts=np.random.default_rng(8195).multinomial(n,[1/n]*n,size=4999)
    data={}
    for model in ('word','first','all_cuts'):
        k=models[model]
        feats=z[:,[3*j+d for j in k for d in range(3)]].astype(float)
        v=np.zeros(len(a))
        for fold in (0,1):
            t=f[a]==fold;coef=estimate(feats[~t],wt[~t],list(range(len(k))))
            v[t]=feats[t]@coef
        data[model]=v
    print(c,j)
    for group in (0,1,2):
        q=nr==group;w=wt*q
        den=wts@np.bincount(s,weights=w)
        print(group,'unseen',q.sum(),'swaps',len(set(a[q])|set(b[q])),'slots')
        for m,v in data.items():
            g=1-np.logaddexp(0,-v)/math.log(2)
            u=1000*w*g
            ci=np.percentile((wts@np.bincount(s,weights=u))/den,[2.5,97.5])
            right=np.where(v>1e-8,1,np.where(v< -1e-8,0,.5))
            acc=np.percentile(100*(wts@np.bincount(s,weights=w*right))/den,[2.5,97.5])
            print(m,'%.2f [%.2f,%.2f] accuracy w ties %.2f [%.2f,%.2f]'%(u.sum()/w.sum(),*ci,100*np.average(right,weights=w),*acc))
    if save:
        with (ROOT/'unfamiliar.csv').open('w',newline='') as file:
            wr=csv.writer(file);wr.writerow(['first','second','first_raw','second_raw','weight','word_score','first_score','all_cuts_score'])
            for t in np.flatnonzero(nr==2):
                i,l=a[t],b[t]
                wr.writerow([ws[i].where(),ws[l].where(),ws[i].text,ws[l].text,wt[t],*[round(v[t],6) for v in data.values()]])
if __name__=='__main__':
    for c,j in [('ZL',False),('IT',False),('RF',False),('ZL',True)]:check(c,j,c=='ZL' and not j)
