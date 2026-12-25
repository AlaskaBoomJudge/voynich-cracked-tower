"""Check the numerical claims and the saved gallery against the original tables."""
from locations import *
import json
def verify():
    refs=read('forms');anchors=read('anchors');sites=read('prediction')
    earlier=read('../touch/readings')
    assert not {a['id'] for a in refs}&{r[k] for r in earlier for k in ['id','upper']}
    assert len(refs)==282 and len(anchors)==393 and len(sites)==338
    main=[a for a in sites if a['clean']=='1']
    assert len(main)==226 and len(by(main,'page'))==47 and len(by(main,'sheet'))==15
    shapes=Counter((a['hand'],a['sign']) for a in refs)
    assert sum(shapes[a['hand'],a['kind']]*shapes[a['hand'],a['letter']] for a in main)==295749
    for a in sites:
        assert abs(sum(float(a[k]) for k in 'LRB')-float(a['p']))<.00003
        assert a['zone']==earlier[int(a['case'])-1]['zone']
    lr=[a for a in main if a['firm']=='1' and a['zone'] in 'LR']
    assert len(lr)==118 and sum(a['zone']==a['side'] for a in lr)==106
    assert sum((float(a['other_R'])>float(a['other_L']))==(a['zone']=='R') and a['other_R']!=a['other_L'] for a in lr)==105
    assert sum(a['firm']=='1' for a in main)==128
    assert len(read('rays'))==76
    assert len(read('curves'))==24
    d=read('direction')
    assert len(d)==205 and sum(int(a['distinct']) for a in d)==100
    assert sum(int(a['toward'])*int(a['distinct']) for a in d)==47
    assert len(read('transfer'))==38
    lines=(here/'data.js').read_text(encoding='utf8').splitlines()
    templates,pics=[json.loads(x.split('=',1)[1][:-1]) for x in lines]
    assert len(templates)==282 and len(pics)==264
    for a in pics:
        assert (here/a['file']).is_file()
        assert len([r for r in sites if r['case']==str(int(a['case'])) and abs(float(r['p'])-a['p'])<.00001])==1
    for f in ['FINDINGS.md','METHODS.md','DESIGN.md']:
        for path in re.findall(r'\]\(([^)]+)\)',(here/f).read_text(encoding='utf8')):
            if not path.startswith('https://'):assert (here/path.split('#')[0]).exists(),path
    print('Verified 226 primary sites, 282 independent shapes, 295749 placements, 118 lateral joins and 264 gallery entries.')
if __name__=='__main__':verify()
