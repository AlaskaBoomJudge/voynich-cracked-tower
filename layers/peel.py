"""Reversible edits to line openings. All other positions retained."""
import sys, csv
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'lines'))
from base import *
from wheel import difference
ps=clean_paras()
def words(r,merge=False):return r.words(not merge)
def ok(w):return bool(w) and voynich.is_clean(w)
def token(r,idx=0,merge=False):
    t=words(r,merge)
    return t[idx] if len(t)>idx and ok(t[idx]) else ''
def strip(w,policy):
    if not w:return ''
    if policy=='intact':return w
    if policy=='one':return w[len(units(w)[0]):]
    if policy=='q':return w[1:] if w.startswith('qo') else w
    if policy=='bench':return w[1:] if w.startswith(('dch','dsh','ych','ysh','sch','ssh')) else w
    if policy=='qo+bench':return strip(w,'q') if w.startswith('q') else strip(w,'bench')
    if policy=='yds':return w[1:] if units(w)[0] in ('y','d','s') and len(w)>1 else w
    if policy=='four':return strip(w,'q') if w.startswith('q') else strip(w,'yds')
    raise KeyError(policy)
policies=['intact','q','bench','qo+bench','yds','four','one']
def tables(merge=False):
    ref=[Counter(),Counter()]
    for r in corpus.primary_lines():
        ref[1-fold[r.page]].update(x for x in words(r,merge)[1:-1] if ok(x))
    return ref
def candidates(j,merge=False):
    return [(r,token(r,j,merge)) for p in ps for r in p if len(words(r,merge))>j+1 and token(r,j,merge)]
def stats(merge=False):
    ref=tables(merge)
    print('join uncertain',merge)
    for j in [0,1]:
        pairs=candidates(j,merge)
        print('word',j+1,len(pairs),'changed, empty, forms, mean EVA length, % seen, % common (3+), gained, lost')
        for policy in policies:
            hit=common=plus=minus=0;forms=[]
            for r,w in pairs:
                v=strip(w,policy);forms.append(v)
                c=ref[fold[r.page]]
                hit+=c[v]>0;common+=c[v]>=3;plus+=c[v]>0 and c[w]==0;minus+=c[w]>0 and c[v]==0
            print(policy,sum(w!=u for (_,w),u in zip(pairs,forms)),forms.count(''),len(set(forms)-{''}),round(np.mean(list(map(len,forms))),2),round(hit/len(pairs)*100,2),round(common/len(pairs)*100,2),plus,minus)
        if merge:continue
        print('prefix n %original %without, %3+ %3+without, common transformations')
        for x,n in Counter(units(w)[0] for r,w in pairs).most_common(12):
            pool=[(r,w) for r,w in pairs if units(w)[0]==x and w!=x]
            cts=np.array([(ref[fold[r.page]][w],ref[fold[r.page]][strip(w,'one')]) for r,w in pool])
            print(x,len(pool),*(np.mean(cts>=k,axis=0).round(3) for k in [1,3]),Counter(w for r,w in pool if ref[fold[r.page]][w]==0 and ref[fold[r.page]][strip(w,'one')]>=3).most_common(4))
def save():
    ref=tables()
    with (here/'stripped.csv').open('w',encoding='utf-8',newline='') as f:
        wr=csv.writer(f)
        wr.writerow(['page','locus','hand','section','currier','paragraph_after_first','sheet_fold','literal_first','status','removed_one','after_one','removed_four','after_four','interior_freq_raw','interior_freq_one','interior_freq_four','line_after_four','bench_prefix','bench_remainder','line_after_bench'])
        for p in ps:
            for i,r in enumerate(p):
                t=r.tokens;w=token(r);v=strip(w,'one');b=strip(w,'four');c=ref[fold[r.page]]
                z=strip(w,'bench')
                wr.writerow([r.page,r.locus,r.hand,r.section,r.language,i+1,fold[r.page],t[0],'ok' if w else 'unclear',w[:len(w)-len(v)],v,w[:len(w)-len(b)],b,c[w] if w else '',c[v] if v else '',c[b] if b else '', ' '.join([b or t[0]]+t[1:]),w[:len(w)-len(z)],z,' '.join([z or t[0]]+t[1:])])
    with (here/'streams.txt').open('w',encoding='utf8') as f:
        for p in ps:
            s=[token(r) for r in p]
            f.write(f'{p[0].page}.{p[0].locus}  hand {p[0].hand}\n')
            f.write('written   '+' '.join(w or '?' for w in s)+'\n')
            f.write('initial   '+' '.join(units(w)[0] if w else '?' for w in s)+'\n')
            f.write('removed   '+' '.join((w[:len(w)-len(strip(w,"four"))] or '-') if w else '?' for w in s)+'\n')
            f.write('remainder '+' '.join(strip(w,'four') or '?' for w in s)+'\n\n')
if __name__=='__main__':
    stats()
    stats(True)
    save()
