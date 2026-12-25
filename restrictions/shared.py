"""Learn depleted cells from the other hands, then score the held-out hand's whole rows."""
from atlas import *
from paths import draw
allhands='12345'
def panel(ws,keys):
    K=keys.split('>')
    vals=[reduce([w.text for w in ws],k) for k in K]
    names=[sorted(set(q)) for q in vals];sizes=list(map(len,names))
    a,b=[np.searchsorted(n,q) for n,q in zip(names,vals)]
    e=sets(ws)[0];g=encode(groupkey(ws,e,'page'));sid=encode([w.sheet for w in ws])
    return names,(a,b,e,g,sid),moments(g,a[e],b[e+1],*sizes)
def test(ws,variable,N,save=False):
    # One vocabulary across hands. Expectations and selection are separate by hand.
    keys=variable.split('>');all_x=[w.text for w in ws]
    values=[reduce(all_x,k) for k in keys];names=[sorted(set(q)) for q in values]
    a,b=[np.searchsorted(n,q) for n,q in zip(names,values)]
    size=tuple(map(len,names));models=[]
    each=[np.flatnonzero([w.hand==h for w in ws]) for h in allhands]
    for ix in each:
        part=[ws[i] for i in ix];e=sets(part)[0]
        g=encode(groupkey(part,e,'page'))
        models.append(moments(g,a[ix][e],b[ix][e+1],*size))
    observed,ex,var=np.stack(models).transpose(1,0,2,3)
    print('panel',variable)
    reports=[];rules=[]
    for k,h in enumerate(allhands):
        ix=each[k];part=[ws[i] for i in ix];e=sets(part)[0];X=a[ix];Y=b[ix]
        A=observed.sum(0)-observed[k];E=ex.sum(0)-ex[k];V=var.sum(0)-var[k]
        keep=(E>=20)&(A<=E/3)&(A+3*np.sqrt(V)<=E)
        for i,j in zip(*np.where(keep)):
            rules.append([variable,h,names[0][i],names[1][j],int(A[i,j]),round(E[i,j],4),int(observed[k,i,j]),round(ex[k,i,j],4)])
        q=int(observed[k][keep].sum());exp=ex[k][keep].sum()
        assert q==int(keep[X[e],Y[e+1]].sum())
        permutations={'page_role':[(w.page,w.role) for w in part],'within_stretch':[(w.segment,w.role if w.role not in ('second','inside') else 'inner') for w in part]}
        vals=[]
        for mode,group in permutations.items():
            perm=draw(group,np.random.default_rng(751+k));scores=[]
            for _ in range(N):
                p=perm();scores.append(keep[X[p[e]],Y[p[e+1]]].sum())
            scores=np.array(scores)
            vals+=[round(scores.mean(),3),*np.percentile(scores,[2.5,97.5]).round(2),round((1+sum(scores<=q))/(N+1),4)]
        row=[variable,h,len(e),int(keep.sum()),q,round(exp,3),*vals]
        reports.append(row)
        print(h,len(e),int(keep.sum()),q,'vs %.2f'%exp,'shuffle',*vals[:4],'stretch',*vals[4:])
        if variable=='end>start':print('  ',*[''.join([names[0][i],'>',names[1][j]]) for i,j in zip(*np.where(keep))])
    if save:
        for i,j in product(*[range(n) for n in size]):
            if ex[:,i,j].sum()<5:continue
            z=[variable,names[0][i],names[1][j]]
            for k in range(5):z.extend([int(observed[k,i,j]),round(ex[k,i,j],4)])
            yield z
    yield (reports,rules)
def run():
    stats=[];rr=[];atlas=[]
    for cd,j in [('ZL',False),('ZL',True),('IT',False),('RF',False)]:
        ws=stream(cd,j);main=cd=='ZL' and not j
        print(cd,j,flush=True)
        assert sum(len({w.sheet for w in ws if w.hand==h}) for h in allhands)==len({w.sheet for w in ws})
        for x in (['end>start','last>head','head>head','tail2>head','last>front2'] if main else ['end>start','last>head']):
            *rows,(s,r)=test(ws,x,999 if main else 199,main)
            stats.extend([[cd,j,*v] for v in s])
            if main:rr.extend(r);atlas.extend(rows)
    with (base/'held_out.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow('reading joined panel test_hand joins rules hits conditional_expectation page_mean page_lo page_hi page_p_low segment_mean segment_lo segment_hi segment_p_low'.split());wr.writerows(stats)
    with (base/'rules.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow('panel test_hand left right train_hits train_expected test_hits test_expected'.split());wr.writerows(rr)
    with (base/'by_hand.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow(['panel','left','right',*[k+h for h in allhands for k in ['observed','expected']]]);wr.writerows(atlas)
if __name__=='__main__':run()
