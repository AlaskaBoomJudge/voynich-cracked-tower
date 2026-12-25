"""Validate source examples, simulations, and exported predictions."""
from tracks import *
from pulse import trails
from bags import check
def read(name):
    with (folder/(name+'.csv')).open(encoding='utf8') as f:return list(csv.DictReader(f))
def main():
    check()
    assert folder.name=='sequences'
    raw={(r.page,r.locus):r.tokens for p in allparas() for r in p}
    rows=read('streams');assert len(rows)==34163
    assert sum(bool(r['head']) for r in rows)==9965 and sum(bool(r['wide']) for r in rows)==19550
    for r in rows:
        assert raw[r['page'],r['locus']][int(r['position'])-1]==r['source']
    print('rejoined source rows',len(rows))
    ab=read('alternations');assert len(ab)==214
    for r in ab:
        i=int(r['position'])-1;t=raw[r['page'],r['locus']][i:i+4]
        assert t==r['raw_words'].split()
        a,b,c,d=[parse(w)[1] for w in t]
        assert a==c and b==d and (a in HEADS[:2])!=(b in HEADS[:2])
    print('ABAB by half',Counter(r['half'] for r in ab))
    assert raw['f43r','11'][1:9]==['ty','shol','toldy','shody','oteedy','shdy','otolol','shd']
    print('f43r.11',[(w,parse(w)) for w in raw['f43r','11'][1:9]])
    q=read('quick')
    assert len(q)==16384
    assert max(abs(1-sum(float(r['P_'+k]) for k in HEADS)) for r in q)<.000003
    print('forecasts verified',len(q))
    assert len(read('memory'))==19550 and len(read('pulse'))==180
    streams=build()
    rng=np.random.default_rng(234)
    n=0
    for key in ('wide','head','ending','prefix','q','terminal','length'):
        for z in seq(streams[key]):
            codes={v:i for i,v in enumerate(sorted(set(z)))}
            t=[codes[a] for a in z]
            expect=Counter(zip(t,t[1:]))
            for v in trails(t,rng,3):
                assert Counter(zip(v,v[1:]))==expect
                n+=1
    print('trails checked',n)
    assert not {x.sheet for x in sample() if x.half} & {x.sheet for x in sample() if not x.half}
if __name__=='__main__':main()
