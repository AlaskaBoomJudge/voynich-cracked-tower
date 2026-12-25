"""Check every example against the original loci, and reproduce headline comparisons."""
from orient import *
from rejoin import runs
import re
def read(k):
    with (out/(k+'.csv')).open(newline='') as f:return list(csv.DictReader(f))
def ident(r):return r['page'],r['locus']
def main():
    assert hashlib.sha256(gzip.decompress(file.read_bytes())).hexdigest()=='270141790d16151199af5ee1bf532c7a1e1a25ba48204b774ddd154de170d39c'
    print('Coordinate cache hash OK')
    raw=rawbody('ZL');ref={loc(r):segments(raw[loc(r)]) for p in paragraphs(records('ZL')) for r in p}
    ms=read('multiple');s=read('slide')
    assert len(ms)==len(s)==92 and len(list(locate.candidates()))==490
    assert sum(int(r['gaps']) for r in ms)==216 and sum(int(r['correct']) for r in ms)==136
    assert sum(int(r['exact']) for r in ms)==26
    for r,t in zip(ms,s):
        assert ident(r)==ident(t)
        ss=ref[ident(r)]
        assert sum(ss,[])==r['line'].split()
        y=set(np.cumsum(list(map(len,ss)))[:-1])
        assert set(map(int,r['actual_after'].split()))==y
        z=set(map(int,r['predicted_after'].split()))
        assert len(y&z)==int(r['correct']) and (y==z)==int(r['exact'])
    assert sum(float(r['choices'])>1 for r in s)==91
    assert [sum(float(r[k+'_slide']) for r in s) for k in ('PL','ESCW','PESCW')]==[30,59,61]
    print('92 multi-break lines and fixed interval placements OK')
    o=read('orient');hist=Counter()
    for r in o:
        a,b=ref[ident(r)];assert (a,b)==(r['left'].split(),r['right'].split())
        assert cue(a)==int(r['left_points']) and cue(b)==int(r['right_points'])
        assert sign(cue(a)-cue(b))==sign(float(r['rule']))
        hist[sign(cue(a)-cue(b)),sign(len(a)-len(b))]+=1
    assert sum(hist.values())==424 and sum(v for (k,j),v in hist.items() if k>0)==172
    assert (hist[1,0],hist[-1,0],hist[0,0])==(20,2,24)
    assert sum(v for (k,j),v in hist.items() if (k or j)>0)==345
    print('424 fragment orders OK')
    xs=read('rejoin');assert len(xs)==331
    assert [(r['page'],r['row1'],r['row2']) for r in xs]==[(a[0].page,a[0].locus,b[0].locus) for g in runs() for a,b in zip(g,g[1:])]
    for k in ('contact','left_inside','right_inside','peel'):
        f=Counter(sign(float(r[k])) for r in xs if r[k]);print(k,f)
    same=[r for r in xs if r['left_inside'] and r['right_inside']]
    print('same rows with all three joins',len(same))
    for k in ('contact','left_inside','right_inside'):
        h=Counter(sign(float(r[k])) for r in same)
        print(k,h,'accuracy',(h[1]+.5*h[0])/len(same))
    v=read('measured');boxes=get()
    for r in v:
        key=ident(r);g=ref[key];k=int(r['pos'])
        assert sum(g,[])[k-1:k+1]==[r['a'],r['b']]
        assert int(r['marked'])==int(k in np.cumsum(list(map(len,g)))[:-1])
        a,b=boxes[key[0]][int(r['left_box']):int(r['right_box'])+1]
        assert (a[0],b[0])==(r['a'],r['b'])
        assert abs((b[1]-a[1]-a[3])/float(r['scale'])-float(r['distance']))<1e-9
    print(len(v),'coordinates and marked locations OK')
    vs=read('scaling');assert len(vs)==584
    bins=[[v for v in vs if a<=float(v['distance'])<b and int(v['right0'])>=0] for a,b in [(0,.5),(.5,1),(1,2),(2,100)]]
    assert [(sum(int(t['right0']) for t in z),len(z)) for z in bins]==[(2,30),(16,82),(14,50),(13,27)]
    for r in vs:
        assert int(r['right0'])==flag(r['b'],'right') and int(r['left0'])==flag(r['a'],'left')
    stock=read('stock');assert len(stock)==399*6
    for r in stock:
        assert int(r['events'])==int(r['at'])+int(r['elsewhere'])<=int(r['opp'])
    print('Width bins and within-line counts OK')
    lines=json.loads((out/'lines.js').read_text(encoding='utf8').removeprefix('const observations = ').removesuffix(';'))
    assert len(lines)==516
    for t in lines:
        assert t['words']==sum(ref[tuple(t['id'].split('.',1))],[])
        if t['scan']:assert (out/t['scan']).is_file()
    print('All viewer rows and scan paths OK')
    for p in [out/'FINDINGS.md',out/'METHODS.md',out.parent/'START_HERE.md']:
        for link in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf8')):
            if not link.startswith('http'):assert (p.parent/link).exists(),link
    print('Local report links OK')
if __name__=='__main__':main()
