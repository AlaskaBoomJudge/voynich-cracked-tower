"""Does a model of interrupted lines transfer to a different attributed hand?"""
from scaling import *
from slide import features
from dataclasses import replace
def train_cross(gs,h,j,herb=False):
    def sample(hand):
        return [g for g in gs if g[0].hand==hand and (not herb or meta[g[0].page]['group'][0]=='H')]
    test=sample(j);target={meta[g[0].page]['sheet'] for g in test}
    tr=[g for g in sample(h) if meta[g[0].page]['sheet'] not in target]
    assert h!=j and all(g[0].hand==h for g in tr)
    hidden=[[replace(e,tag='plain') for e in g] for g in test]
    by=defaultdict(list)
    for g in test:by['uniform'].append(1/len(g))
    orig=locate.design
    try:
        locate.design=features
        for model in ['PL','ESCW','PESCW']:
            for g,p in zip(test,locate.fit(tr,hidden,model)):
                i=next(k for k,e in enumerate(g) if e.tag=='gap')
                best=abs(p-max(p))<1e-9
                by[model].append(float(best[i])/sum(best))
    finally:locate.design=orig
    sheet=defaultdict(lambda:np.zeros(2))
    for i,g in enumerate(test):
        sheet[meta[g[0].page]['sheet']]+=[1,by['PESCW'][i]-by['PL'][i]]
    print(h,'to',j,'herbal' if herb else 'all',len(tr),len(test),len(target),*[round(float(sum(v)),2) for v in by.values()],'gain vs PL',compare(sheet))
    for i,g in enumerate(test):
        yield [h,j,'herbal' if herb else 'all',*g[0].line,len(g),next(e.pos for e in g if e.tag=='gap'),*[round(v[i],7) for v in by.values()]]
def run(code='ZL',join=False,w=None):
    print(code,join)
    ps=paragraphs(records(code));body=rawbody(code)
    gap_pages={r.page for p in ps for r in p if '<->' in body[loc(r)]}
    counts=defaultdict(Counter)
    for p in ps:
        for i,r in enumerate(p):
            if not i or r.page not in gap_pages:continue
            for j,s in enumerate(segments(body[loc(r)],join)):
                for t,b in enumerate(s):
                    tag='inside' if t else 'gap' if j else 'start'
                    for k in ['tall','right','q']:
                        z=flag(b,k)
                        if z>=0:counts[r.hand][k,tag,z]+=1
    print('on interrupted pages, later lines. For each feature: inside, gap, true start')
    xs=prepare(code,join)
    for h,c in sorted(counts.items()):
        for k in ['tall','right','q']:
            print(h,k,*['%d/%d'%(c[k,t,1],c[k,t,1]+c[k,t,0]) for t in ['inside','gap','start']])
        z=[t for t in xs if t['hand']==h and t['right0']>=0]
        print(h,'distance <1, >=1',*['%d/%d'%(sum(t['right0'] for t in group),len(group)) for group in [[v for v in z if (v['distance']>=1)==q] for q in [False,True]]])
        if h in '12':print('  per doubling within page',gradient(z,'right0',lambda t:t['page']))
    gs=list(locate.candidates(code,join))
    print('train/test lines, test sheets, hits uniform PL ESCW PESCW, gain per line and descriptive 95% resampling test sheets')
    for h,j,herb in [('1','2',False),('2','1',False),('1','2',True),('2','1',True),('1','3',False),('1','4',False),('1','5',False)]:
        rows=list(train_cross(gs,h,j,herb))
        if w:w.writerows(rows)
if __name__=='__main__':
    with (out/'hands.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow('trained_on tested_on sample page locus choices true_after chance length_position spelling combined'.split())
        run(w=w)
    for code in ['IT','RF']:run(code)
    run(join=True)
