import sys; sys.path[:0]=['starink/attack','starink']
from test import *
"""why did Astra get about zero? star against whole lines / whole entries instead of the first three words"""
st=json.load(open('sheet_survey/centers.json'))
for nm,fn,v in (('helper','starink/measure.csv','dark'),('own','starink/attack/own.csv','dG')):
    R=load(fn); al=tuple(range(1,40)); print(nm); show('  star ~ ALL words of nearest 2 lines',fr(table(R,'star',v,v,js=al))); show('  star ~ words 4 to end of nearest 2 lines',fr(table(R,'star',v,v,js=al[3:])))
    for lab,js in (('all words',al),('words 1-3',(1,2,3))):
        O=[]
        for p in [p for p in dict.fromkeys(r['page'] for r in R) if p not in OLD]:
            S=sorted([r for r in R if r['page']==p and r['kind']=='star'],key=lambda r:r['y']); W=[r for r in R if r['page']==p and r['kind']=='word' and int(r['j']) in js]; en={c['id']:(c['start'],c['start']+c['length']) for c in st if c['p']==p}; y=np.array([r['y'] for r in S])
            m=np.array([np.mean([f(r[v]) for r in W if en[s['id']][0]<=int(r['line'])<en[s['id']][1]] or [np.nan]) for s in S]); O.append(cen(np.array([poly(np.array([f(s[v]) for s in S]),y),poly(m,y)])))
        show(f'  star ~ its whole entry, {lab}',O)
    B=table(R,'star',v,v,js=(1,)); O=fr(B); g=[pc([O[i] for i in rng.integers(0,20,20)]) for _ in range(3000)]; print('  word 1, pages resampled',np.round(np.percentile(g,[2.5,97.5]),2))
    a=table(R,'star',v,v,js=(1,2,3)); b=table(R,'star',v,v,js=(4,5,6)); X=[cen(np.vstack([a[p]['X'],b[p]['X'][1:]])) for p in a if p not in OLD]; q=lambda Z:pc([z[[0,1]] for z in Z])-pc([z[[0,2]] for z in Z]); g=[q([X[i] for i in rng.integers(0,20,20)]) for _ in range(3000)]; print(f'  words 1-3 link minus words 4-6 link {q(X):+.3f}, pages resampled',np.round(np.percentile(g,[2.5,97.5]),2))
