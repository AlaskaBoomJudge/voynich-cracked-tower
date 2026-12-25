"""Leave whole sheets out. Is there an advantage to remembering recent choices?"""
from tracks import *
from choice import predict, design

def make(groups,g):
    h=tuple(x for x in HEADS if x not in g)
    for pid,events in groups.items():
        history={g:[],h:[]}
        for a,x in events:
            use=g if a in g else h
            if use==g:
                p,head,s=parse(x.w)
                own=history[g];other=history[h]
                def same(seq):return [v for v in seq if v[1].r.locus==x.r.locus]
                local=same(own);cross=same(other)
                # Signs encode only previously observed choices in text order.
                def sign(a,z=g):return 1 if a==z[1] else -1
                def last(seq,z=g):return sign(seq[-1][0],z) if seq else 0
                lag=x.i-local[-1][1].i if local else 0
                mask='first' if not own else 'line' if not local else 'next' if lag==1 else 'gap'
                older=local[:-1]
                contrast=bool(older and sign(older[-1][0])!=last(local))
                prev=x.prev
                cov={'base':{'tail'+s:1,'pre'+p:1,'leftend'+end(prev):1,'hand'+x.r.hand:1,'currier'+x.r.language:1,
                    'section'+x.r.section:1,'slot'+x.pos:1,'lag'+str(min(lag,4)):1,'side'+mask:1,
                    'handtail'+x.r.hand+s:.65,'handpre'+x.r.hand+p:.65,'lastpre'+end(prev)+p:.65},
                    'last':{'recent':last(local)},
                    'cross':{'other':last(cross,h)},
                    'old':{'past':last(older),'past3':sum(sign(v[0]) for v in older[-3:])/3},
                    'across':{'above':last(own) if not local else 0},
                    'detail':{'when'+mask:last(local)}}
                yield (x.half,x.sheet,pid,int(a==g[1]),cov),x,mask,contrast
            history[use].append((a,x))

def prob_gain(data,models):
    y=np.array([r[3] for r in data]);foldid=np.array([r[0] for r in data])
    results={}
    for model,terms in models.items():
        z=design(data,terms);out=np.zeros(len(y))
        for k in (0,1):
            test=foldid==k
            use=np.count_nonzero(z[~test],axis=0)>=8
            out[test]=predict(z[:,use],y,test)
        results[model]=out
    return y,foldid,results
def stats(groups,g,save=None):
    records=list(make(groups,g));data=[v[0] for v in records]
    masks=np.array([v[2] for v in records])
    same=np.isin(masks,['next','gap'])
    models={'base':['base'],'last':['base','last'],'other':['base','cross'],'both':['base','last','cross'],
            'earlier':['base','last','old'],'above':['base','across'],'detail':['base','last','detail']}
    y,half,results=prob_gain(data,models)
    loss={k:-np.log2(np.where(y,p,1-p)) for k,p in results.items()}
    totals=defaultdict(list)
    sheets=sorted({v[1] for v in data})
    sheetid=np.array([sheets.index(v[1]) for v in data])
    counts=np.random.default_rng(641).multinomial(len(sheets),[1/len(sheets)]*len(sheets),4000)
    print(g,'model, subset, n, baseline and new accuracy, bit gain vs baseline [95% paired interval], half gains')
    for model,ref in [('last','base'),('other','base'),('both','last'),('earlier','last'),('above','base'),('detail','last')]:
        subs=[('same-line',same)] if model!='above' else [('line',masks=='line')]
        if model=='last':subs+=[(m,masks==m) for m in ['next','gap']]
        if model=='earlier':subs=[('2+ same-line',np.array([bool(r[4]['old']['past']) for r in data]))]
        for label,ix in subs:
            d=loss[ref]-loss[model]
            rep=(counts@np.bincount(sheetid,weights=d*ix,minlength=len(sheets)))/(counts@np.bincount(sheetid,weights=ix,minlength=len(sheets)))
            print(model,ref,label,ix.sum(),*[round(100*((results[m][ix]>.5)==y[ix]).mean(),2) for m in (ref,model)],round(d[ix].mean(),5),
                  np.round(np.percentile(rep,[2.5,97.5]),5),*[round(d[ix&(half==k)].mean(),5) for k in (0,1)])
    if save:
        for i,(r,x,mask,contrast) in enumerate(records):
            save.writerow([where(x),r[0],x.r.hand,x.w,'/'.join(g),mask,r[4]['last']['recent'],int(contrast),int(y[i]),*[round(p[i],5) for p in results.values()]])
    # Same line, latest two alternative choices were different.
    ix=np.array([z[3] for z in records])
    last=np.array([v[4]['last']['recent']>0 for v in data])
    print('last two disagree: follows latest / total',sum((y==last)&ix),ix.sum(),'by fold',*[round(np.mean((y==last)[ix&(half==k)]),3) for k in (0,1)])
    # Is the older choice influential once the most recent is held fixed?
    for j in (0,1):
        t=[(r[4]['old']['past'],r[3]) for r in data if r[4]['last']['recent']==2*j-1 and r[4]['old']['past']]
        print('older ending in',g[j],[(g[int(k==1)],sum(a==k and b==j for a,b in t),sum(a==k for a,b in t)) for k in (-1,1)])
if __name__=='__main__':
    with (folder/'memory.csv').open('w',encoding='utf8',newline='') as f:
        wr=csv.writer(f);wr.writerow(['location','test_half','hand','word','alternatives','last_use','last_sign','conflict','second_choice','p_base','p_last','p_cross','p_both','p_earlier','p_above','p_detail'])
        for merge in [False,True]:
            groups=build(merge)['wide']
            print('merge',merge)
            for g in [HEADS[:2],HEADS[2:]]:stats(groups,g,None if merge else wr)
