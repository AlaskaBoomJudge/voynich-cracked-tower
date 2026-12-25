"""Independent checks of exported comparisons and the state filter."""
from moves import *
import re
from states import dataset,evaluate,K
def read(file):
    with (out/file).open() as f:return list(csv.DictReader(f))
def check():
    ws=stream();assert all(w.hand in list('12345') for w in ws)
    lookup={w.where():i for i,w in enumerate(ws)}
    assert len(ws)==len(lookup)==32127
    assert len(set(w.sheet for w in ws))==50 and all(len(set(w.sheet for w in ws if w.half==q))==25 for q in (0,1))
    assert all((''.join(units(v))==v) for w in ws for v in [w.text,core(w.text)])
    for u,w in zip(ws,ws[1:]):
        assert w.before=='break' or (w.page==u.page and w.hand==u.hand and w.para==u.para)
    lines=read('transitions.csv');assert len(lines)==sum(w.before!='break' for w in ws)
    for l in lines:
        i=lookup[l['start']];assert ws[i+1].where()==l['finish']
        for a,b,k in [('a','b','operation'),('a_reduced','b_reduced','reduced_operation')]:
            x,y=l[a],l[b];e=edit(x,y)
            assert codeof(e)==l[k] and replay(x,e)==y and replay(y,edit(y,x))==x
    print('Verified both directions at',len(lines),'joins, in both readings.')
    for label,fun in [('literal',str),('reduced',core)]:
        cat=read('catalog_'+label+'.csv')
        assert sum(int(r['count']) for r in cat)==27683
        assert len(set(v['operation'] for v in cat))==len(cat)
        events=defaultdict(list);long=defaultdict(set)
        for s in groups(ws):
            xs=[fun(t.text) for t in s];es=[edit(x,y) for x,y in zip(xs,xs[1:])]
            for j in range(len(xs)-2):
                if all(e.side in 'LRI' for e in es[j:j+2]):
                    events[tuple(es[j:j+2])].append((xs[j],s[j].where()))
                    if j+3<len(xs) and es[j+2].side in 'LRI':long[tuple(es[j:j+3])].add(xs[j])
        selected={k:q for k,q in events.items() if len(set(x for x,w in q))>1}
        assert not any(len(v)>1 for v in long.values())
        export=read('chains_'+label+'.csv')
        assert {r['where'] for r in export}=={loc for q in selected.values() for _,loc in q}
        assert len(selected)==(35 if fun==core else 4)
        for r in export:
            i=lookup[r['where']]
            assert [r[k] for k in 'ABC']==[fun(x.text) for x in ws[i:i+3]]
        print(label,len(cat),'operations',len(selected),'two-step templates',len(export),'occurrences')
    contests=read('middle.csv')
    for r in contests:
        i,j=lookup[r['centre1']],lookup[r['centre2']]
        assert ws[i].page==ws[j].page and ws[i].line!=ws[j].line and ws[i].role==ws[j].role and ws[i].text==ws[j].text
        a,b,c,d=[units(core(ws[u].text))[0] for u in [i-1,i+1,j-1,j+1]]
        score=(a==b)+(c==d)-(a==d)-(b==c)
        assert int(np.sign(score))==int(r['head'])
    print('Matched middle',Counter(r['head'] for r in contests))
    assert len(read('choices.csv'))==14912
    keep=read('continuation.csv')
    assert len(keep)==25677
    repeated=[q for q in keep if q['repeated_last']=='1']
    assert len(repeated)==1009 and sum(int(q['keep']) for q in repeated)==120
    for q in keep:
        i=lookup[q['current']]
        u,v=ws[i],ws[i+1]
        assert u.segment==v.segment and u.hand in '123'
        assert int(q['keep'])==int(units(core(u.text))[1:]==units(core(v.text))[1:])
    print('Continuation outcomes checked',len(keep))
    d=read('masked_names.csv')
    counts=Counter(q['mode'] for q in d if float(q['same_word_rank'])==1.)
    assert counts['profile']==89
    print('Masked retrieval',counts)
    assert len(read('cross_periods.csv'))==252 and len(read('local_periods.csv'))==14
    # Independent brute force integration of every two-state path over a short run.
    seg=next(s for s in groups(ws) if len(s)==7);X,y,steps=dataset(seg,[])
    rng=np.random.default_rng(33);a=rng.normal(0,.15,size=(X.shape[1],K));b=rng.normal(0,.22,size=K)
    for rho in (-.8,.5,.9,1.):
        p=0.
        for z in itertools.product([-1,1],repeat=len(y)):
            g=.5
            for i,u in enumerate(z):
                q=np.exp(X[i]@a+u*b)
                g*=q[y[i]]/q.sum()
                if i:g*=(1+rho*u*z[i-1])/2
            p+=g
        assert abs(np.log2(p)-sum(evaluate((None,a,b),seg,(X,y,steps),rho)))<1e-9
    print('Two-state scores match explicit path sums.')
    for doc in (out/'FINDINGS.md',out/'METHODS.md'):
        for ref in re.findall(r'\]\(([^)]+)\)',doc.read_text(encoding='utf-8')):
            assert (doc.parent/ref).exists(),ref
    print('Local links checked.')
if __name__=='__main__':check()
