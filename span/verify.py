"""Source-level checks for page spans, matches, predictions and generator inventory."""
from material import *
from direction import frames
from placement import margin,replace,layout
from bench import rawreps,collect,prepare
from scipy.special import logsumexp
import re
def data(file,**constraints):
    with (root/(file+'.csv')).open(encoding='utf8',newline='') as f:
        rows=list(csv.DictReader(f))
    return [r for r in rows if all(r[k]==str(v) for k,v in constraints.items())]
def single(file,**kw):
    r=data(file,**kw)
    assert len(r)==1,(file,kw,len(r))
    return r[0]
def verify():
    w,d=samples();assert len(d)==22035
    idx=indices()[1]
    with (root.parent/'interruptions/measured.csv').open(newline='') as f:
        seen=set()
        for r in csv.DictReader(f):
            i=idx.get((r['page'],r['locus'],int(r['pos'])))
            if i is None or int(r['marked']):continue
            assert i in d and (w[i].text,w[i+1].text)==(r['a'],r['b'])
            assert d[i].w==int(r['w']) and abs(d[i].gap-float(r['distance']))<1.e-9
            seen.add(i)
    assert seen==set(d)
    assert sum(w[i].text[-1] in 'slr' for i in d)==7588
    assert len(pixel())==1320
    print('All 22,035 eligible adjacent rectangles match the previous coordinate table')
    assert len(w)==32127
    for c,j in readings:
        v=stream(c,j);x=rawbody(c)
        for p,l,s in [('f103v','19','daiin.chey.lkeey'),('f103v','36','saiin.shey.qokeey'),('f106r','20','cheey.qokaiin'),('f106r','40','sheey.lkaiin')]:
            assert s in x[p,l]
        common=[set(frames(v,t,'shared')) for t in [-2,-1,1,2]]
        assert all(t==common[0] for t in common)
        if not j and c=='ZL':assert len(common[0])==4294
        r=single('direction',reading=name(c,j),offset=1,window='free',control='page',hand='all',panel='all')
        assert float(r['mh_odds'])>1.8
        assert float(single('switches',reading=name(c,j),outcome='rl_noq',control='strict',hand='all')['mh_odds'])<.6
        assert float(single('placement',reading=name(c,j),model='signed',baseline='q',hand='all')['bits'])>0
    g=defaultdict(list)
    for i,(a,b) in enumerate(zip(w,w[1:])):
        if b.before=='plain' and a.text[:2] in ('sh','ch'):
            g[a.page,a.text[2:],a.role,b.role].append((a.text[:2],b.text[0]))
    assert sum(map(len,g.values()))==7244
    for s in ('q','lr'):
        o=ex=0
        for seq in g.values():
            n=len(seq);k=sum(x=='sh' for x,y in seq);m=sum(y in s for x,y in seq)
            if k in (0,n) or m in (0,n):continue
            ex+=k*m/n;o+=sum(x=='sh' and y in s for x,y in seq)
        assert (o,round(ex,1))==((388,324.4) if s=='q' else (42,73.4))
    print('Lag anchors, matched counts and examples across readings OK')
    pairs=data('lines');test=data('lines',selected=True)
    assert len(pairs)==70 and len(test)==len({(r['page'],r['locus']) for r in test})==60
    assert sum(r['q_rule_correct']=='True' for r in test)==42
    assert sum(r['word1'].startswith('sh') for r in test)==33
    for r in pairs:
        a,b=[idx[r['page'],r['locus'],int(r[k])] for k in ('pos1','pos2')]
        assert b>=a+2 and w[a].line==w[b].line and w[a].text[2:]==w[b].text[2:]
        for i,k in [(a,'1'),(b,'2')]:
            assert w[i].text==r['word'+k] and w[i+1].text==r['next'+k] and w[i+1].before=='plain'
        assert (r['word1'].startswith('sh')==r['next1'].startswith('q'))==(r['q_rule_correct']=='True')
    for r in data('twins',reading='ZL'):
        assert r['source1'][2:]==r['source2'][2:] and {r['source1'][:2],r['source2'][:2]}=={'sh','ch'}
        assert r['target1'].removeprefix('qo').removeprefix('l')==r['target2'].removeprefix('qo').removeprefix('l')
    print('Line selection and twin spelling contrasts OK')
    for t in itertools.product(range(4),repeat=3):
        for n in range(1,sum(t)):
            X,lw=margin(*t,n)
            assert abs(logsumexp(lw)-math.log(math.comb(sum(t),n)))<1e-8
    ws,ed,ids,_=prepare()
    trial,=rawreps(1,['parts'])
    orig=collect(trial,ids,len(ws))
    blocks=list(layout(ws,orig,'fold'))
    coef={h:np.log([float(single('placement',reading='ZL',baseline='even',model='signed',hand=h)[k]) for k in ('q_multiplier','rl_multiplier')]) for h in '123'}
    y=replace(orig,blocks,coef,162009)
    assert Counter(orig)==Counter(y) and all(x.startswith('q')==a.startswith('q') for x,a in zip(orig,y))
    assert Counter((a.hand,a.half,a.role,x) for a,x in zip(ws,orig))==Counter((a.hand,a.half,a.role,x) for a,x in zip(ws,y))
    for mode,result in [('manuscript',69.5),('original',50.7),('signed',66.2)]:
        rs=data('synthetic',mode=mode)
        assert len(rs)==(1 if mode=='manuscript' else 32)
        assert round(100*sum(int(t['correct']) for t in rs)/sum(int(t['lines']) for t in rs),1)==result
    for i in range(32):
        r=data('synthetic',run=i)
        assert len(r)==4 and len({(z['ch'],z['sh']) for z in r})==1
        for f in ['q','rl','k','qok','lk']:
            assert len({int(z['ch'+f])+int(z['sh'+f]) for z in r})==1
    print('Conditional normalization, preserved inventory, q positions and trial totals OK')
    for f in (root/'FINDINGS.md',root/'METHODS.md',root.parent/'START_HERE.md'):
        for v in re.findall(r'\]\(([^)]+)\)',f.read_text(encoding='utf8')):
            if '://' in v or f.parent!=root and not v.startswith('span/'):continue
            assert (f.parent/v).is_file(),v
    print('All new local links OK')
if __name__=='__main__':verify()
