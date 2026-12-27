"""Extra, after seeing the result: does plain text fade with distance like the star does? place or writing time?"""
import sys,io,contextlib; sys.argv=['x']
with contextlib.redirect_stdout(io.StringIO()): exec(open('starink/run.py').read().split('print("\\nMAIN")')[0])
import json; C=json.load(open('sheet_survey/centers.json'))
W={}
for p in FR:
    d=D[p]; L=defaultdict(dict)
    for r in R:
        if r['page']==p and r['kind']=='word': L[int(r['line'])][int(r['j'])]=f(r['dark'])
    K=sorted(k for k in L if min(L[k])<=3); y=d['ly']; nn={k:max(L[k]) for k in K}
    c=lambda j:det(np.array([L[k].get(j,np.nan) for k in K]),y)
    for j in range(1,8): d['c%d'%j]=c(j)
    d['b1']=det(np.array([L[k][nn[k]] if nn[k]>=7 else np.nan for k in K]),y); d['b2']=det(np.array([L[k].get(nn[k]-1,np.nan) if nn[k]>=7 else np.nan for k in K]),y)
    up=lambda v:np.r_[np.nan,v[:-1]]; d['up1']=up(d['c1']); d['uplast']=up(d['b1']); d['uplast3']=up(d['Llast'])
    S=sorted([x for x in C if x['p']==p],key=lambda x:x['xy'][1]); ix=[K.index(x['start']) if x['start'] in K else -1 for x in S]; g=lambda v:np.array([v[i] if i>=0 else np.nan for i in ix])
    d['s_first']=g(d['Lfirst']); d['s_upfirst']=g(up(d['Lfirst'])); d['s_uplast']=g(d['uplast3'])
print("word 1 as if it were the star"); [test(FR,'c1','c%d'%j,show=f'word 1 ~ word {j}') for j in range(2,8)]; test(FR,'c1','b1',show='word 1 ~ last word')
print("other end of the line"); test(FR,'b1','b2',show='last word ~ word before it')
print("place or time: word 1 of a line"); test(FR,'c1','up1',show='~ word 1 of the line above (near in place, a line apart in time)'); test(FR,'c1','uplast',show='~ last word of the line above (far in place, next in time)')
print("star, by the entry it opens"); test(FR,'star','s_first',show='~ words 1-3 of its entry line'); test(FR,'star','s_upfirst',show='~ words 1-3 of the line before the entry'); test(FR,'star','s_uplast',show='~ last three words of the line before the entry')
