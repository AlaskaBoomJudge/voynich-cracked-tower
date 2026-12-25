"""Write the auditable line pairs and the selected prefix-test counts."""
import csv
from switch import *
from wheel import labels,code
out=Path(__file__).parent
def export():
    ps=clean_paras()
    with (out/'pairs.csv').open('w',newline='',encoding='utf8') as f:
        writer=csv.writer(f)
        writer.writerow(['folio','upper_locus','lower_locus','hand','currier','section','fold','upper_word','lower_word','upper_unit','lower_unit','o_qo_test'])
        for p in ps:
            sec,lang,hand=group(p)
            for a,b in zip(p,p[1:]):
                u,v=bit(a),bit(b)
                test='ineligible' if None in (u,v) else 'switch' if u!=v else 'repeat'
                if not all(voynich.is_clean(r.tokens[0]) for r in [a,b]):test='unclear'
                writer.writerow([a.page,a.locus,b.locus,hand,lang,sec,split(p),a.tokens[0],b.tokens[0],opening(a),opening(b),test])
    pool=list(examples(ps))
    print('eligible',len(pool),'distinct pages',len({p[0].page for p,*_ in pool}))
    for h in ('1','2','3'):
        sub=[row for row in pool if group(row[0])[2]==h]
        print(h,len(sub),len({p[0].page for p,*_ in sub}),len({sheet(p) for p,*_ in sub}))
    print('conservative same remainder')
    groups=defaultdict(list)
    for p,a,b,i,j in pool:groups[group(p),p[j].tokens[0].removeprefix('q')].append((a,b))
    matched=[v for v in groups.values() if len(set(a for a,b in v))==2]
    print('strata',len(matched),'pooled',Counter(x for v in matched for x in v))
    print('scan examples')
    for p in ps:
        if p[0].page=='f108v' and p[0].locus=='16':
            print([r.tokens[0] for r in p])
if __name__=='__main__':export()
