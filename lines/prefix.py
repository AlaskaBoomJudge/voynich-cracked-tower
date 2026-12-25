"""Same word remainder: does the prefix still depend on the line above?"""
from wheel import *
def variants(w):
    if w.startswith(('qo','o')):
        yield 'o',w.removeprefix('q'),int(w.startswith('q'))
    if w.startswith(('ch','sh','dch','dsh','ych','ysh')):
        bare=w.startswith(('ch','sh'))
        yield 'bench',w if bare else w[1:],int(bare)
    if w.startswith(('da','sa')):
        yield 'a',w[1:],int(w[0]=='d')
    if w.startswith(('yk','ok','ot','yt')):
        yield 'gallows',w[1:],int(w[0]=='y')
    if w.startswith(('dch','dsh','ych','ysh')):
        yield 'dy',w[1:],int(w[0]=='d')
def pairs(ps,first=0,fuse=False):
    for p in ps:
        for i,(r,s) in enumerate(zip(p,p[1:])):
            u,v=r.words(not fuse)[0],s.words(not fuse)[0]
            if not (voynich.is_clean(u) and voynich.is_clean(v)):continue
            for family,stem,choice in variants(v):
                yield dict(family=family,stem=stem,value=choice,prev=labels[code(units(u)[0])],hand=group(p)[2],
                          grp=group(p),page=r.page,fold=split(p),parity=i%2,sheet=sheet(p),line=r.locus,
                          pos=i,length=len(p),para=p[0].locus,word=v,upper=u)
def matched(data,contrast,fields):
    # Compare the two contexts only in strata that contain both. Weight in
    # proportion to nA*nB/(nA+nB). No independence assumption across adjacent
    # lines in the descriptive rate estimates.
    groups=defaultdict(lambda:np.zeros((2,2)))
    for row in data:
        if row['prev'] not in contrast:continue
        k=tuple(row[f] for f in fields)
        groups[k][contrast.index(row['prev']),row['value']]+=1
    diffs=[];rates=[];weights=[];counts=np.zeros((2,2))
    for k,t in groups.items():
        n=t.sum(axis=1)
        if np.min(n)==0:continue
        counts+=t;weights.append(n.prod()/n.sum());rates.append(t[:,1]/n)
    if not weights:return '-'
    avg=np.average(rates,weights=weights,axis=0)
    return '%3d strata %4d examples %5.1f vs %5.1f, diff %+.1f'%(len(weights),counts.sum(),*(avg*100),100*(avg[0]-avg[1]))
def run():
    ps=clean_paras()
    data=list(pairs(ps))
    for family,contrast in [('o','oq'),('bench','qs'),('a','sd'),('gallows','oy'),('dy','yd')]:
        pool=[r for r in data if r['family']==family]
        print(family,len(pool))
        for x in labels:
            a=[r['value'] for r in pool if r['prev']==x]
            if a: print(x,'%d/%d=%.2f'%(sum(a),len(a),np.mean(a)),end='  ')
        print()
        for fields in [('grp',),('stem',),('grp','stem'),('page','stem')]:
            print(fields,contrast,matched(pool,contrast,fields))
        for i in (0,1):
            print('fold',i,matched([r for r in pool if r['fold']==i],contrast,('grp','stem')))
        if family=='o':
            for h in ['1','2','3']:
                print(h,matched([r for r in pool if r['hand']==h],contrast,('grp','stem')))
            for i in [0,1]:
                print('parity',i,matched([r for r in pool if r['parity']==i],contrast,('grp','stem')))
            print('fuse',matched([r for r in pairs(ps,fuse=True) if r['family']==family],contrast,('grp','stem')))
            for stem,count in Counter(r['stem'] for r in pool if r['prev'] in contrast).most_common(12):
                print(stem,Counter((r['prev'],r['word']) for r in pool if r['prev'] in contrast and r['stem']==stem))
if __name__=='__main__':run()
