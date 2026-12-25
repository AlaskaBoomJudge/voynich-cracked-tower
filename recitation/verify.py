"""Cross-check published counts, the packaged app and locations in the manuscript."""
from test_order import *
import json,re,subprocess
def read(name):
    with (base/(name+'.csv')).open() as f:return list(csv.DictReader(f))
def main():
    template=(base/'template.html').read_text(encoding='utf8')
    for k in ['ui','machine','styles']:
        template=template.replace('/*'+k.upper()+'*/',(base/(k+'.js')).read_text(encoding='utf8'))
    assert template==(base/'generator.html').read_text(encoding='utf8')
    assert not re.search(r'<script [^>]*src=',template)
    print('Offline generator contains the checked engine, profiles and controls')
    ref={}
    for h in '123':
        for r,gs,_ in rows(h):
            ref[r.page+'.'+r.locus]=(h,flat(gs))
    sample=read('shared_pairs');total=0
    for r in sample:
        for h in '123':
            for ex in r['sample'+h].split(' / '):
                if not ex:continue
                label,w,v=ex.split()
                place,idx=label.split('#')
                hand,t=ref[place]
                assert hand==h and t[int(idx)-1:int(idx)+1]==[w,v]
                assert {core(w),core(v)}=={r['a'],r['b']}
                total+=1
    assert len(sample)==1486
    print(len(sample),'shared pairs and',total,'example locations checked')
    r=[t for t in sample if min(int(t['f'+h])+int(t['r'+h]) for h in '23')>0]
    assert len(r)==1050
    v=Counter(int(np.sign(math.prod(int(t['f'+h])-int(t['r'+h]) for h in '23'))) for t in r)
    assert v=={1:533,0:210,-1:307}
    print('Cross-hand agreement verified')
    table=read('twice')
    for h in '123':
        counts=defaultdict(list)
        for r,gs,_ in rows(h):
            for s in gs:
                for a,b in zip(s,s[1:]):
                    a,b=core(a),core(b)
                    if a!=b:counts[tuple(sorted((a,b)))].append((a,loc(r)))
        res=[z[0][0]==z[1][0] for z in counts.values() if len(z)==2 and z[0][1]!=z[1][1]]
        t=next(t for t in table if t['hand']==h and t['book']=='Voynich' and t['method']=='core' and t['subset']=='separate')
        assert sum(res)==int(t['same_order']) and len(res)==int(t['pairs'])
        print('Hand',h,'confirmed by explicit count',sum(res),len(res))
    for book in ['Pliny','Caesar']:
        ts=[t for t in table if t['hand']=='1' and t['book']==book and t['method']=='syllable' and t['subset']=='separate']
        print(book,sum(int(t['same_order']) for t in ts),sum(int(t['pairs']) for t in ts))
    sims=read('benchmark');assert len(sims)==292
    for label in ('1split','2split','1to2','2to1'):
        group=[r for r in sims if r['test']==label];assert len(set(r['tokens'] for r in group))==1
        for name in ('source','sound','manual','interval','mixed','vowels','scrambled','free','echo'):
            z=[t for t in group if t['mode']==name]
            assert len(z)==8
            if name in ('sound','manual','interval','mixed'):assert all(int(t['cores'])<=175 for t in z)
            for t in z:
                if name in ('sound','manual'):
                    c=next(v for v in group if v['mode']=='source' and v['sample']==t['sample'])
                    assert all(t[key]==c[key] for key in ['cores','same_order','core_repeat','pairs'])
    print('288 generated samples plus four reference rows. Sound-table inversion invariants checked.')
    for p in [base/'FINDINGS.md',base/'METHODS.md',base.parent/'START_HERE.md']:
        for link in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf8')):
            if not link.startswith('http'):assert (p.parent/link).exists(),link
    print('Local report links checked')
if __name__=='__main__':main()
