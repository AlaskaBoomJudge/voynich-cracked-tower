"""Run after the studies. Fail loudly on changes in data, filters, lists, comparisons or links."""
from atlas import *
from moves import rawbody,records,loc,segments,ok
from simulate import ruleset
from sequences import build
from statistics import mean
import re

def rows(file,**filters):
    with (base/(file+'.csv')).open(newline='',encoding='utf-8-sig') as f:
        return [r for r in csv.DictReader(f) if all(r[k]==str(v) for k,v in filters.items())]
def main_rows(file,**filters):return rows(file,reading='ZL',joined=False,**filters)
def check():
    w=stream();e,t=sets(w)
    assert (len(w),len(e),len(t))==(32127,27683,23424)
    assert [len({a.sheet for a in w if a.hand==h}) for h in '12345']==[27,11,8,2,2]
    assert all(w[i].segment==w[i+1].segment for i in e)
    assert {i for i in e}=={i for i in range(len(w)-1) if w[i].segment==w[i+1].segment}
    assert len(set(a.where() for a in w))==len(w)
    print('Positions and sheet totals OK')
    d=Counter();r=ruleset();hits=Counter();rev=0;letters=Counter()
    for i in e:
        a,b=w[i:i+2];x,y=a.text,b.text
        if x[-1] in 'slr':
            k=min(4,len(units(x)));d[k]+=1;d[-k]+=int(y.startswith('q'))
            if k==1:letters[x]+=1
        rev+=x.startswith('q') and y in ('s','l','r')
        hits[a.hand]+=(units(x)[-1],units(y)[0]) in r[a.hand]
    assert [d[k] for k in (1,2,3,4,-1,-2,-3,-4)]==[489,1303,2623,5321,0,28,139,458]
    assert rev==66 and letters==Counter(s=221,l=156,r=112)
    assert len(rows('agreement'))==120
    assert sum(q['crossing']=='plain' for q in rows('isolated'))==489
    assert sum(q['crossing']=='wrap' and q['right'].startswith('q') for q in rows('isolated'))==7
    assert [hits[h] for h in '12345']==[369,75,215,3,7]
    assert set.intersection(*r.values())=={tuple(s) for s in 'nk nl nr rl rr rt sd sq ya'.split()}
    for q in rows('held_out',panel='end>start'):
        assert float(q['segment_p_low'])<=.005 and float(q['page_p_low'])<=.005
        if q['reading']=='ZL' and q['joined']=='False':assert hits[q['test_hand']]==int(q['hits'])
    assert sum(int(r['observed'+h]) for r in rows('by_hand',panel='end>start',left='y',right='a') for h in '12345')==97
    assert all(float(q['gain_bits'])>0 for q in rows('length_validation',choice='all',min_width=1))
    print('Boundary, q, length and held-out counts OK')
    p=build(w,'centrole')
    assert len(p.i)==16956 and len(set(p.i)|set(p.j))==9251
    assert all(w[i].page==w[j].page and w[i].line!=w[j].line and w[i].text==w[j].text and w[i].role==w[j].role for i,j in zip(p.i,p.j))
    assert all(float(q['avg_bits'])<0 for q in main_rows('sequences',control='centrole',test_hand='all',model='all_edits'))
    assert sum(q['bare_after']=='l' and q['hand'] in ('2','3') for q in main_rows('same_line',overlap=False))==9
    assert [int(q['observed_l']) for q in main_rows('prefix',control='role_width',target='k')]==[1,15,25,0,1]
    ref=main_rows('variety',control='strict',test_hand=3,section='S')
    assert [q['page'] for q in ref if q['currier']=='A' and float(q['bits_favor_hand2'])<0]==['f58r','f58v']
    assert sum(q['currier']=='B' and float(q['bits_favor_hand2'])>0 for q in ref)==20
    for cd in ('ZL','IT','RF'):
        raw=rawbody(cd)
        for page,line,chunk in [('f46r','4','chol.kaldy.chckhy.qokaldy'),('f115r','20','chockhy.chedy.qokchedy'),('f81r','4','ol.ol.'),('f81r','26','oteol.qol.'),('f58v','31','okal.qokeey'),('f58v','38','qoky.keey')]:
            assert chunk in raw[page,line],(cd,page,line,chunk)
        found=[];n=0
        for row in records(cd):
            if row.kind!='P' or row.subkind not in ('0','1'):continue
            for s in segments(raw[loc(row)]):
                for a,b,c in zip(s,s[1:],s[2:]):
                    if not all(map(ok,(a,b,c))):continue
                    n+=1;x,y=edit(a,b),edit(b,c)
                    if x.side=='I' and x.old and x.new and y.side=='L' and not y.old:
                        found.append((row.page,row.locus,row.hand))
        assert found==[('f115r','20','')]
        if cd=='ZL':assert n==24793
    print('Separate-row test, page scores and examples in all three readings OK')
    a=rows('simulation',mode='parts',hand='123');b=rows('short',condition='parts',hand='123')
    assert len(a)==len(b)==32 and all(x['rare']==y['rare'] and x['solo_q']==y['q1'] and x['run']==y['run'] for x,y in zip(a,b))
    c=rows('short',condition='length',hand='123');d=rows('short',condition='random',hand='123')
    assert len(c)==len(d)==32 and all(x['q']==y['q'] for x,y in zip(c,d))
    assert [round(mean(int(x['q1']) for x in v),1) for v in (b,d,c)]==[26.7,23.6,1.6]
    print('Paired generator seeds, deletion totals and means OK')
    for page in [base/'FINDINGS.md',base/'METHODS.md',base.parent/'START_HERE.md']:
        for target in re.findall(r'\]\(([^)]+)\)',page.read_text(encoding='utf-8')):
            if '://' in target or (page.parent!=base and not target.startswith('restrictions/')):continue
            assert (page.parent/target).is_file(),target
    print('All new local report links OK')
if __name__=='__main__':check()
