"""Distinguish choosing a break within fixed lines from changes to whole-line composition.
All counts and scores are blind to the physical location of the break.
"""
from sides import *
from breaks import Edge
from simple import flags
import locate
def study(code='ZL',join=False):
    ds=[];body=rawbody(code)
    for para in paragraphs(records(code)):
        for i,r in enumerate(para):
            ts=r.words(not join)
            # Skip if segmentation could amount to an interruption outside the row.
            blocks=segments(body[loc(r)],join)
            if min(map(len,blocks))==0 or len(ts)<4 or not all(map(ok,ts)):continue
            n=len(ts);ngaps=len(blocks)-1
            total=sum(flags(w)=='tail' for w in ts)
            eligible=sum(w.removesuffix('y').endswith(('l','r','s')) for w in ts[:-1])
            internal=sum(flags(w)=='tail' for w in ts[:-1])
            # Blind scoring features. No gap label, page or position enters the fit.
            pairs=[Edge(r.page,r.locus,r.hand,j,n,ts[j-1],ts[j],'plain',False) for j in range(1,n)]
            slot=('first' if not i else 'final' if i==len(para)-1 else 'middle')
            ds.append(dict(page=r.page,locus=r.locus,half=fold[r.page],pid=loc(para[0]),slot=slot,n=n,g=ngaps,
                           total=total,internal=internal,eligible=eligible,final=total-internal,found=int(bool(internal)),
                           mg=sum(flags(w)=='mg' for w in ts[:-1]),pairs=pairs))
    return ds
def blinded(ds,code,join):
    gs=list(locate.candidates(code,join))
    for h in (0,1):
        train=[g for g in gs if g[0].half!=h];test=[d for d in ds if d['half']==h]
        # Utility is defined only up to a constant. A fixed reference junction through
        # a and o is appended equally to each test row, only at prediction time.
        ref=Edge('ref','ref','',1,2,'a','o','plain',False)
        pred=locate.fit(train,[d['pairs']+[ref] for d in test],'ESCW')
        for d,p in zip(test,pred):
            d['evidence']=math.log2(np.mean(p[:-1])/p[-1])
            d['peak']=math.log2(np.max(p[:-1])/p[-1])
def compare(ds,key,label,include=1):
    groups=defaultdict(lambda:[[],[]])
    for d in ds:
        if d['g']==0 or d['g']==include:groups[key(d)][int(d['g']>0)].append(d)
    pages=defaultdict(list);used=0;base=0
    fields=['total','internal','final','found','eligible','mg','evidence']
    for a,b in groups.values():
        if not a or not b:continue
        p=a[0]['page'];assert all(x['page']==p for x in a+b)
        an=len(a);bn=len(b);used+=bn;base+=an;w=an*bn/(an+bn)
        A=np.array([[x[k] for k in fields] for x in a]);B=np.array([[x[k] for k in fields] for x in b])
        delta=B[:,-1,None]-A[None,:,-1]
        rate=(np.mean(delta>1e-9)+.5*np.mean(np.abs(delta)<=1e-9))
        pages[p].append(w*np.r_[1,A.mean(0),B.mean(0),rate])
    if not pages:return
    Z=np.array([np.sum(g,0) for g in pages.values()]);V=Z.sum(0);V=V[1:]/V[0]
    ix=np.random.default_rng(72).integers(0,len(Z),(9999,len(Z)))
    boot=Z[ix].sum(1);boot=boot[:,1:]/boot[:,0,None]
    print(label,'g',include,'vs 0 panels',len(pages),'interrupted',used,'ordinary',base)
    for j,k in enumerate(fields):
        if label!='page n role' and k not in ('total','internal'):continue
        i=j+len(fields)
        print(' ',k,'ordinary %.4f gap %.4f change %+.4f [%.4f %.4f]'%(V[j],V[i],V[i]-V[j],*np.quantile(boot[:,i]-boot[:,j],[.025,.975])))
    print('  pair accuracy %.4f [%.4f %.4f]'%(V[-1],*np.quantile(boot[:,-1],[.025,.975])))
def main(code,join=False):
    ds=study(code,join)
    blindpages={e['page'] for e in ds if e['g']}
    ds=[e for e in ds if e['page'] in blindpages];blinded(ds,code,join)
    print(code,join,'N',len(ds))
    for gap in (0,1,2,3):
        sub=[e for e in ds if e['g']==gap]
        print('g',gap,len(sub),'internal tails',sum(x['internal'] for x in sub),'total',sum(x['total'] for x in sub))
    for i in ((1,2) if code=='ZL' and not join else (1,)):
        compare(ds,lambda e:(e['page'],e['n'],e['slot']),'page n role',i)
    compare(ds,lambda e:(e['pid'],e['n']),'paragraph n')
    compare(ds,lambda e:(e['page'],e['n'],e['eligible']),'page n eligible')
    compare([e for e in ds if e['slot']=='middle'],lambda e:(e['page'],e['n']),'nonedge n')
    if code=='ZL' and not join:
        with (root/'blind.csv').open('w',newline='') as f:
            wr=csv.DictWriter(f,fieldnames=[k for k in ds[0] if k!='pairs'],extrasaction='ignore');wr.writeheader();wr.writerows(ds)
if __name__=='__main__':
    for code in sources:main(code)
    main('ZL',True)
