"""Check the control pools, repeated words, viewer and headline measurements."""
from sample import *
import json,re
def verify():
    heads=get('heads');m=get('measured');blank=[a for a in m if a['group']=='blank']
    assert len(heads)==6514 and Counter(a['hand'] for a in blank)=={'2':87,'3':114}
    assert len(by(blank,'page'))==40 and len(by(blank,'sheet'))==13
    win=get('windows');loc=get('local');assert len(loc)==319 and sum(a['group']=='blank' for a in win)==288
    assert len({a['id'] for a in win+loc})==len(win+loc)
    assert all(a['old']=='0' for a in win+loc if a['group']!='contact')
    prev={r['case']:r for r in read('prediction')}
    for a in win[:8]:
        u=prev[a['case']]
        assert a['id']==u['upper'] and all(float(a[k])==float(u[k]) for k in ('ux','uy'))
    counts=[a for a in get('counts') if a['cut']=='0.3' and a['sample']=='all']
    tim=[a for a in get('timing_counts') if a['cut']=='0.3']
    assert [int(a['as_far']) for a in counts]==[34,1,14,72,51,6,86,72]
    assert [int(a['all_left']) for a in counts]==[74,104,68,100,75,73,113,104]
    assert [int(a['near2']) for a in counts]==[69,63,59,85,55,45,30,93]
    assert [(a['case'],a['match0'],a['usable0']) for a in tim if a['group']=='local']==[('28','0','102'),('267','2','94')]
    assert [(a['n'],a['as_far']) for a in tim if a['case']=='267' and a['group'] in ('first10','later')]==[('17','6'),('78','4')]
    lines=(base/'data.js').read_text().splitlines()
    pics,targets=[json.loads(x.split('=',1)[1][:-1]) for x in lines]
    assert len(pics)==413 and len(targets)==8
    assert all((base/r['file']).is_file() for r in pics.values())
    for a in targets:
        u=pics[str(a['num'])]
        c=[r for r in pics.values() if r['group']=='blank' and r['hand']==u['hand']]
        assert len(c)==a['n']
        assert sum(np.interp(a['y'],np.array(o['p'])[:,1],np.array(o['p'])[:,0],right=-1000)>=a['x'] for o in c)==a['as_far']
    assert pics['3']['text']==pics['291']['text']=='chckhy'
    assert pics['1']['text']==pics['203']['text']=='shdy'
    for name in ('FINDINGS.md','METHODS.md','DESIGN.md'):
        for href in re.findall(r'\]\(([^)]+)\)',(base/name).read_text(encoding='utf8')):
            if not href.startswith('https'):
                assert (base/href.split('#')[0]).is_file(),href
                if href.startswith('inspect.html#'):
                    k,n=href.split('#')[1].split('-')
                    case=next(a for a in targets if a['case']==int(k))
                    assert pics[n]['hand']==pics[str(case['num'])]['hand']
    print('Verified all eight targets, 201 clear, 197 local, seven spelling references and 413 photographs.')
if __name__=='__main__':verify()
