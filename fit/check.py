"""Recompute manual estimates from the coordinates and test other groups with clear comparisons."""
from contrast import *
import json
def run():
    manual=read('ruler');z=read('groups')
    assert len(manual)==141 and len(z)==52 and sum(int(r['n']) for r in z)==140
    assert len(set(a['id'] for a in manual))==141
    assert len(set((a['page'],a['text']) for a in manual))==52
    assert len(set(a['sheet'] for a in manual))==13
    raw=json.loads((base/'catalog.js').read_text().split('=',1)[1].strip().rstrip(';'))
    assert len(raw['rows'])==141
    lookup={r['case']:r for r in manual};D=[]
    for g in z:
        def get(side):
            x=[]
            for id in g[side].split():
                a=lookup[id];assert (a['page'],a['text'],a['side'])==(g['page'],g['text'],side)
                p,l,o,k=map(int,[a['p'],a['l'],a['o'],a['k']]);x.append([k-p,l-p,o-l,k-o])
                assert (scans/(a['page']+'.jpg')).is_file()
            return np.mean(x,axis=0)
        d=get('left')-get('right');D.append(d)
        assert abs(d[0]-float(g['location']))<1.e-6
    mean=np.mean(D,axis=0);assert np.allclose(mean,[2.938,1.692,.663,.582],atol=.00051)
    print('Checked components',mean)
    print('Faces',len(set(a['page'] for a in manual)))
    used={(a['page'],a['text']) for a in manual}
    cases=read('aligned_sites')
    tests=[]
    for mode in ['other','all']:
        g=[a for a in cases if mode=='all' or (a['page'],a['text']) not in used]
        for q in ['.60','.65','.70','loose']:
            v=use(g,q)
            for h in ['all','1','2','3','5']:
                sub=[a for a in v if h=='all' or a['hand']==h]
                for keys in ['page text','page text prior']:
                    for side in ['a_','o_','ref_','far_','plus_','minus_']:
                        w=[a for a in sub if side!='ref_' or not int(a['a_n'])]
                        if side=='far_':
                            w=[a for a in w if a['far_n']!='0' or int(a['line'])>=3]
                        r=estimates(matrix(w,side,'three'),['gap','word','location','span','open_space','feet','lean'],'three',keys)
                        for a in r:tests.append(dict(sample=mode,quality=q,hand=h,match=keys,source=side,**a))
    save('supplement',tests)
    for a in tests:
        if a['sample']=='other' and a['quality']=='.65' and a['match']=='page text' and a['hand']=='all' and a['effect']=='lr' and a['outcome'] in ('location','span'):
            print(a['source'],a['outcome'],a['n'],a['diff'],a['lo'],a['hi'])
if __name__=='__main__':run()
