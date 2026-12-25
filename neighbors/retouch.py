"""Counterfactual breaks on intact lines from the same page.
The edits below are fixed and do not use any random choices.
"""
from placement import *
from readers import spelling
from breaks import Edge
from simple import flags
def patch(a,b):
    original=b
    if b.startswith('qo'):b=b[1:]
    elif b[0] in 'ktpf':b='y'+b
    elif b[0]=='a':b='d'+b
    if b!=original and a.endswith(('l','s','r')):a+='y'
    return a,b
def metrics(a,b):
    return np.array([flags(a)=='tail',flags(a)=='mg',a.endswith('y'),b.startswith('qo'),spelling(b)=='bare',spelling(b)=='y',
                     b.startswith('a'),b.startswith(('dch','dsh','sch','ssh','ych','ysh')),b.startswith(('ch','sh')),
                     b.startswith('o'),end(a)==start(b)],float)
names='ly/ry/sy m/g last-y qo bare-tall y-tall a marked-bench bench o same-symbol'.split()
def main(code='ZL',join=False,tol=2,save=False):
    data=study(code,join)
    gaps=[d for d in data if d['g']==1]
    controls=defaultdict(list)
    for d in data:
        if d['g']==0:controls[d['page'],d['slot']].append(d)
    train=list(locate.candidates(code,join))
    probs={}
    for h in (0,1):
        cases=[c for group in controls.values() for c in group if c['half']==h]
        for c,pr in zip(cases,locate.fit([g for g in train if g[0].half!=h],[c['pairs'] for c in cases],'ESCW')):
            probs[c['page'],c['locus']]=pr
    raw=rawbody(code);population=[];rows=[];unique=set()
    for g in gaps:
        peers=[c for c in controls[g['page'],g['slot']] if abs(c['n']-g['n'])<=tol]
        if not peers:continue
        first,second=segments(raw[g['page'],g['locus']],join)
        observed=metrics(first[-1],second[0]);comp=[]
        for c in peers:
            unique.add((c['page'],c['locus']))
            boundary=max(1,min(c['n']-1,int(len(first)*c['n']/g['n']+.5)))
            E=c['pairs'][boundary-1]
            a,b=E.a,E.b
            u,v=patch(a,b)
            freq=np.array([metrics(x.a,x.b) for x in c['pairs']])
            p=probs[c['page'],c['locus']]
            best=np.isclose(p,p.max(),rtol=0,atol=1e-10)
            comp.append(np.vstack([observed,metrics(a,b),p@freq,freq[best].mean(0),metrics(u,v),freq.max(0)]))
            if save:rows.append([g['page'],g['locus'],first[-1],second[0],c['locus'],boundary,a,b,u,v,len(peers)])
        population.append((g['page'],np.mean(comp,0)))
    print(code,join,'tolerance',tol,'targets',len(population),'distinct controls',len(unique),'pages',len(set(k for k,v in population)))
    print('percent across all breaks: real fixed-site weighted-choice top-choice fixed-site-retouched max-existing-at-any-site')
    z=np.mean([v for k,v in population],axis=0)*100
    for j,name in enumerate(names):print(' %-13s'%name,*['%5.1f'%t for t in z[:,j]])
    # Compare the most favorable possible site per unchanged control with the real line
    # for each feature separately. The different maxima cannot generally coexist.
    page=defaultdict(list)
    for k,v in population:page[k].append(v[0]-v[-1])
    z=np.array([np.r_[len(v),sum(v)] for v in page.values()])
    boot=z[np.random.default_rng(222).integers(0,len(z),(5000,len(z)))].sum(1)
    for j in (0,7):
        print(names[j],'observed minus max available, page interval pp',np.round(100*np.percentile(boot[:,j+1]/boot[:,0],[2.5,97.5]),2))
    if save:
        with (root/'retouch.csv').open('w',newline='') as f:
            wr=csv.writer(f);wr.writerow(['page','real_locus','real_before','real_after','control_locus','after_word','control_before','control_after','edited_before','edited_after','peers']);wr.writerows(rows)
if __name__=='__main__':
    main(save=True)
    for n in (0,1):main(tol=n)
    for code in ('IT','RF'):main(code)
    main(join=True)
