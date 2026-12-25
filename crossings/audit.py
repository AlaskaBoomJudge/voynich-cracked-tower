"""Recount the core comparisons from the individual rows. Build the local photo index."""
import csv, json
from pathlib import Path
from collections import Counter, defaultdict

here = Path(__file__).resolve().parent
def rows(name):
    with (here / (name+'.csv')).open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f))
def group(seq, *fields):
    d = defaultdict(list)
    for r in seq:
        d[tuple(r[k] for k in fields)].append(r)
    return d.values()
def ids(seq):
    return {(r['page'],r['line'],r['j']) for r in seq}
def odds(groups, label):
    x=y=ex=obs=n=h=0
    for g in groups:
        m=sum(int(r['hit']) for r in g);k=sum(r['typ']==label for r in g)
        a=sum(r['hit']=='1' and r['typ']==label for r in g)
        x+=a*(len(g)-m-k+a)/len(g); y+=(k-a)*(m-a)/len(g)
        ex+=m*k/len(g);obs+=a;n+=len(g);h+=m
    return n,h,obs,round(ex,3),round(x/y,3)

def check():
    data=rows('contexts');subset=rows('prior_only')
    assert len(data)==len(ids(data))==16422
    assert all(r['hit']==r['above'] and r['tail']==r['text'][2:] for r in data)
    benches=[r for r in data if r['typ'] in ('ch','sh')]
    assert ids(benches)==ids(subset) and len(benches)==len(subset)==4644
    assert Counter((r['typ'],r['hit']) for r in data)=={
        ('ch','1'):603,('sh','1'):188,('ch','0'):2516,('sh','0'):1337,
        ('tall','1'):117,('tall','0'):1193,('other','1'):1359,('other','0'):9109}
    varied=[g for g in group(data,'page','role','prev') if len({r['hit'] for r in g})==2]
    assert len(varied)==666
    assert odds(varied,'ch')==(2476,814,227,173.178,1.986)
    assert odds(varied,'sh')==(2476,814,71,77.299,.852)
    assert round(sum(odds(varied,t)[3] for t in ('ch','sh')),3)==250.477
    matched=[g for g in group(benches,'page','role','tail') if len({r['hit'] for r in g})==len({r['typ'] for r in g})==2]
    assert len(matched)==143 and odds(matched,'sh')[:3]==(813,226,77)
    assert odds(matched,'sh')[4]==.575
    upper=[r for r in rows('upper_pairs') if r['edge']=='q']
    assert all(r['upper']==('q' if int(r['hit']) else '')+r['root'] for r in upper)
    assert len(group(upper,'page','role','root'))==76
    assert Counter((r['hit'],r['typ']=='ch') for r in upper)=={
        ('1',True):37,('1',False):81,('0',True):16,('0',False):83}
    exact=[g for g in group(upper,'page','role','root') if len({r['typ']=='ch' for r in g})==2]
    assert len(exact)==37 and odds(exact,'ch')[:3]==(121,67,35) and odds(exact,'ch')[4]==2.656
    assert len(rows('estimated'))==4130 and len(rows('overhead'))==4983
    print('Positions, faces, sheets',len(data),len({r['page'] for r in data}),len({r['sheet'] for r in data}))
    print('Matched ch, sh, upper q pairs',odds(varied,'ch'),odds(varied,'sh'),odds(exact,'ch'))
    print('Matched by hand',Counter(g[0]['hand'] for g in varied))
    print('Observed upper prefix controls',Counter((r['hit'],r['typ']=='ch') for g in exact for r in g))
    print('Main bench test by hand',sorted(Counter((r['hand'],r['hit'],r['typ']) for r in benches).items()))
    print('Photo search and source checks')
    log=''.join((here/'first_pass.txt').read_text().split())
    candidates=rows('search')
    assert len(candidates)==len(log)==190 and Counter(log)==dict(V=142,A=24,X=24)
    assert len({r['page'] for r in candidates})==106
    out=[]
    for i,r in enumerate(candidates):
        assert int(r['id'])==i+1
        assert (here.parent/'data/raw/beinecke_half'/(r['page']+'.jpg')).is_file()
        out.append([i+1,r['page'],r['locus'],r['a'],r['b'],int(r['x2']),int(r['y']),log[i],r['reason']])
    (here/'catalog.js').write_text('const candidates = '+json.dumps(out,indent=None)+';\n',encoding='utf8')
    print('OK',len(out),'photo windows')
if __name__=='__main__':check()
