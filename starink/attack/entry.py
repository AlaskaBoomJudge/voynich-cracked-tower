import sys; sys.path[:0]=['starink/attack','starink']
from test import *
"""is the 'entry line' number the line level with the star? then the time check again, entry line taken from height instead"""
A=load('starink/measure.csv'); B=load('starink/attack/own.csv'); C=json.load(open('sheet_survey/centers.json')); st={(c['p'],c['id']):c['start'] for c in C}
for nm,R,v in (('helper',A,'dark'),('own',B,'dG')):
    off={}; O={k:[] for k in ('up','first')}; 
    for p in [p for p in dict.fromkeys(r['page'] for r in R) if p not in OLD]:
        L=defaultdict(list)
        for r in R:
            if r['page']==p and r['kind']=='word': L[int(r['line'])].append(r)
        K=[k for k in sorted(L) if any(int(r['j'])<=3 for r in L[k])]; y=np.array([np.mean([r['y'] for r in L[k] if int(r['j'])<=3]) for k in K]); S=sorted([r for r in R if r['page']==p and r['kind']=='star'],key=lambda r:r['y']); sy=np.array([r['y'] for r in S]); i=abs(sy[:,None]-y).argmin(1)
        off[p]=[K[a]-st[p,r['id']] for a,r in zip(i,S)]
        l=poly(np.array([np.mean([f(r[v]) for r in L[k] if len(L[k])>=7 and int(r['j'])>int(r['n'])-3] or [np.nan]) for k in K]),y); w=poly(np.array([np.mean([f(r[v]) for r in L[k] if int(r['j'])<=3]) for k in K]),y); s=poly(np.array([f(r[v]) for r in S]),sy); u=np.r_[np.nan,l[:-1]]
        O['up'].append(cen(np.array([s,u[i]]))); O['first'].append(cen(np.array([s,w[i]])))
    if nm=='helper': print({p:(int(np.median(o)),min(o),max(o)) for p,o in off.items()})
    show(nm+': star ~ last 3 words of line above its level',[o for o in O['up'] if o.shape[1]>=4]); show(nm+': star ~ words 1-3 of line at its level',O['first'])
