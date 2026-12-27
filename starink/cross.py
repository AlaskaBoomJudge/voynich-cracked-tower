"""f105v dropped from the 2004 set (3 stars). Same star on both photos; star on one photo against words on the other."""
import sys,io,contextlib; src=open('starink/run.py').read().split('print("\\nMAIN")')[0]
def load(a):
    sys.argv=a; g={}
    with contextlib.redirect_stdout(io.StringIO()): exec(src,g)
    return g
import csv; a=load(['x']); b=load(['x','starink/measure_2004.csv']); np=a['np']; P=[p for p in b['FR'] if len(b['D'][p]['star'])>=6]
b['test'](P,'star','first',show=f'2004 photos: star ~ first three ({len(P)} fresh pages)'); b['test'](P,'star','first',('sskin','kfirst'),'2004: skins out'); b['test'](P,'star','last',show='2004: star ~ last three'); b['test'](P,'Lfirst','Lmid',show='2004: words 1-3 ~ words 4-6')
def ids(g): 
    o={}
    for r in sorted([r for r in g['R'] if r['kind']=='star'],key=lambda r:float(r['y'])): o.setdefault(r['page'],[]).append(r['id'])
    return o
ia,ib=ids(a),ids(b)
for nm,x,y in (('same stars, 2014 ~ 2004',('star','A'),('star','B')),('star 2014 ~ words 2004',('star','A'),('first','B')),('star 2004 ~ words 2014',('star','B'),('first','A'))):
    O=[]
    for p in P:
        k=[i for i in ia[p] if i in ib[p]]; f=lambda t:np.array([ (a if t[1]=='A' else b)['D'][p][t[0]][(ia if t[1]=='A' else ib)[p].index(i)] for i in k]); X=np.array([f(x),f(y)]); X=X[:,np.isfinite(X).all(0)]; O.append(X-X.mean(1,keepdims=True))
    a['test'](P,'star','first',O=O,show=nm)
