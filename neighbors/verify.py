"""Reload public-facing CSVs, validate counts and reconstruct the source spellings."""
from restore import *
from closing import taildata
from rings import testcases, sample_lines, circle
from panels import panels, clean
from pathlib import Path
import re,ast
import locate
def read(name):
    with (root/name).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def main():
    lines={loc(r):r for r in records('ZL')}
    words=read('spellings.csv');actual={(row['page'],row['locus'],int(row['position'])):row for row in words}
    original={(x.r.page,x.r.locus,x.i+1):x.w for x in items()}
    assert len(words)==len(original)==len(actual)==34163
    assert set(original)==set(actual)
    for k,w in original.items():
        d=actual[k]
        seq=[d[col] for col in ('skeleton','prefix','end','bench','tall')]
        assert put(*seq)==w==d['source']
        assert int(d['correct'])==(d['predicted']==w)
        assert d['skeleton']==separate(d['predicted'])[0],(k,d)
    print('spellings completely reversible',len(words),'predicted',sum(int(r['correct']) for r in words))
    assert sum(int(r['correct']) for r in words)==19995
    assert sum(int(r['has_choice']) for r in words)==30005
    for b in ('aiin','KaL','Bedy'):
        sel=[d for d in words if d['skeleton']==b]
        print(b,len(sel),len(set(d['source'] for d in sel)),sum(int(d['correct']) for d in sel))
    for i,m in enumerate((137,75,61,51,39)):
        z=Counter(coarse(w,i) for w in original.values());assert measures(z)[9]==m
    z=Counter(coarse(w[:-1] if w.endswith(('ly','ry','sy')) else w,4) for w in original.values())
    print('also dropping possible terminal y after l/r/s',measures(z))
    assert len(read('families.csv'))==5100
    for d in read('matches.csv'):
        a=int(d['after']);assert lines[d['page'],d['locus']].tokens[a-1:a+1]==[d['left'],d['right']]
    print('pair examples',len(read('matches.csv')))
    four=read('four.csv')
    assert len(set(r['skeletons'] for r in four))==17
    for d in four:
        ts=lines[d['page'],d['locus']].tokens;j=int(d['word'])-1
        assert ' '.join(ts[j:j+4])==d['text']
        assert ' '.join(map(lambda x:coarse(x,4),ts[j:j+4]))==d['skeletons']
    print('four-word records',len(four))
    pairs=read('contrasts.csv');assert len(pairs)==64
    for condition in (True,False):
        gs=[d for d in pairs if d['before_drawing'].endswith('y')==condition]
        print('closing-y',condition,len(gs),'sites',len({(r['page'],r['gap_locus'],r['gap_pos']) for r in gs}),'pages',len(set(r['page'] for r in gs)))
    for d in pairs:
        assert d['ordinary_word'].removesuffix('y')==d['before_drawing'].removesuffix('y')
        assert d['ordinary_word']!=d['before_drawing']
    log=read('before.csv')
    for role,n,y in [('gap',260,55),('plain',3602,80),('wrap',387,90),('final',59,14)]:
        sub=[r for r in log if r['position']==role];assert len(sub)==n and sum(int(r['has_y']) for r in sub)==y
    hidden=read('../replication/hidden.csv');assert len(hidden)==490
    raw=rawbody('ZL')
    for d in hidden:
        parts=segments(raw[d['page'],d['locus']])
        assert len(parts)==2 and len(parts[0])==int(d['actual_after']) and sum(parts,[])==d['line'].split()
        assert abs(sum(map(float,d['probabilities'].split()))-1)<.0001
    scores=read('erased.csv')
    for k in ('word','raw','s_both'):
        z=[float(r['accuracy_credit']) for r in scores if r['model']==k]
        print(k,len(z),sum(z))
        assert len(z)==490
    for q in ('ZL','IT','RF'):
        sets=[{meta[r.page]['sheet'] for p in paragraphs(records(q)) for r in p if fold[r.page]==h} for h in (0,1)]
        assert not (sets[0]&sets[1])
        print(q,'disjoint sheet counts',list(map(len,sets)))
    est=read('rings.csv')
    a=[r for r in est if r['model']=='ordinary'];assert len(a)==73
    assert sum(int(x['rank'])==1 for x in a)==14
    # The actual seam is position 0 in testcases. Rotate each row so it is elsewhere.
    # The predicted vector must rotate with it, including all the imperfect readings.
    cases=[g for r,v,g in testcases('ZL') if r.kind=='C']
    train=list(sample_lines('ZL',False))
    pred=locate.fit(train,cases,'ESCW')
    from dataclasses import replace
    rot=[[replace(e,pos=i,tag='plain') for i,e in enumerate(g[2:]+g[:2])] for g in cases]
    pred2=locate.fit(train,rot,'ESCW')
    assert all(np.allclose(np.roll(x,-2),y) for x,y in zip(pred,pred2))
    print('ring rotation invariance',len(cases))
    for case,ps,row in zip(cases,pred,a):
        assert abs(float(row['probability'])-ps[0])<1e-6
        assert row['page']==case[0].page
    labels=read('../labels/readings.csv');assert len(labels)==299
    for group in (labels[:149],labels[149:]):
        usable=[r for r in group if int(r['readable'])]
        print('zodiac group',len(usable),'only e',sum(int(r['e']) and not int(r['a']) for r in usable))
    linkcount=0
    for group in ['sequences','labels','replication','neighbors']:
        for p in (root.parent/group).glob('*.py'):ast.parse(p.read_text(encoding='utf8'))
        for p in (root.parent/group).glob('*.md'):
            for u in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf8')):
                if u.startswith('http'):continue
                assert (p.parent/u).exists(),(p,u)
                linkcount+=1
    start=root.parent/'START_HERE.md'
    for u in re.findall(r'\]\(([^)]+)\)',start.read_text(encoding='utf8')):
        if u.startswith('http'):continue
        assert (start.parent/u).exists(),u
        linkcount+=1
    print('report links',linkcount)
    from retouch import patch
    edits=read('retouch.csv');targets=set();control=set()
    for e in edits:
        p=e['page'];targets.add((p,e['real_locus']));control.add((p,e['control_locus']))
        left,right=segments(raw[p,e['real_locus']])
        assert [left[-1],right[0]]==[e['real_before'],e['real_after']]
        j=int(e['after_word'])
        a,b=lines[p,e['control_locus']].tokens[j-1:j+1]
        assert (a,b)==(e['control_before'],e['control_after'])
        assert patch(a,b)==(e['edited_before'],e['edited_after'])
    assert len(targets)==173 and len(control)==332
    print('simulated pairs',len(edits),'targets',len(targets),'controls',len(control))
if __name__=='__main__':main()
