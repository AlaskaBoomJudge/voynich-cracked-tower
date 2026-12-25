"""Simple closing rules on circular text and labels, plus residual tests."""
from rings import *
from closing import taildata
def flags(w):
    if w.endswith(('ly','ry','sy')):return 'tail'
    if w.endswith(('m','g')):return 'mg'
    return 'other'
def neighbors(code='ZL',join=False):
    test=list(testcases(code,join))
    train=list(sample_lines(code,join))
    weights=locate.fit(train,[g for r,v,g in test],'ESCW')
    stats=defaultdict(list)
    for (r,clean,g),p in zip(test,weights):
        grp=r.kind
        if not clean and grp!='C':continue
        for mask in ('none','tail','tail+mg','model-no-tail','model-no-both','model'):
            if mask=='none':score=np.ones(len(p))
            elif mask in ('tail','tail+mg'):
                kinds=('tail',) if mask=='tail' else ('tail','mg')
                score=np.array([int(flags(e.a) in kinds) for e in g])
            else:score=p
            allowed=np.ones(len(score),bool)
            if mask=='model-no-tail':allowed=np.array([flags(e.a)!='tail' for e in g])
            if mask=='model-no-both':allowed=np.array([flags(e.a)=='other' for e in g])
            if not allowed[0] or sum(allowed)<2:continue
            score=score[allowed]
            high=np.max(score)
            val=(float(abs(score[0]-high)<1e-9)/sum(abs(score-high)<1e-9),1/len(score))
            stats[grp,mask].append(val)
            if grp=='C' and clean:stats['Cclean',mask].append(val)
    for (grp,mask),vs in sorted(stats.items()):
        print(code,join,grp,mask,len(vs),'hit %.2f baseline %.2f'%tuple(np.sum(vs,0)))
def test_y():
    for code in sources:
        z=list(taildata(code));pg={x.page for x in z if x.pos=='gap'}
        ds=[x for x in z if x.page in pg and x.base.endswith(('r','l','s')) and x.pos in ('plain','gap')]
        # Compare all eligible ordinary/gap tokens by page. Use clustered bootstrap.
        m=defaultdict(lambda:np.zeros((2,2)))
        for x in ds:m[x.page][int(x.pos=='gap'),x.sign]+=1
        V=np.array(list(m.values()));boot=V[np.random.default_rng(72).integers(0,len(V),(9999,len(V)))].sum(1)
        frequency=boot[:,:,1]/boot.sum(2)
        print(code,'interval pp',100*np.quantile(frequency[:,1]-frequency[:,0],[.025,.975]))
        for role in ('gap','wrap','plain'):
            c=Counter(flags(x.w) for x in z if x.page in pg and x.pos==role)
            print(role,c)
    print('width sample')
    import json
    img=json.loads((root.parent/'results/ink/aligned.json').read_text())
    d=defaultdict(list)
    for row in img:
        for a,b in zip(row['words'],row['words'][1:]):
            if a['index']+1==b['index'] and max(a['fit'],b['fit'])<=.25:
                d[flags(a['text'])].append(b['x0']-a['x1'])
    for k,vs in d.items():print(k,len(vs),np.median(vs))
if __name__=='__main__':
    test_y()
    for code in sources:neighbors(code)
    neighbors(join=True)
