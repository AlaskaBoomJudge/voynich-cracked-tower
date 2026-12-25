"""Fit a generator to spelling parts with no list of complete words."""
from test_order import *
import json
def gapmap():
    with (base.parent/'interruptions'/'scaling.csv').open() as f:
        return {(r['page'],r['locus'],int(r['pos'])):('small' if float(r['distance'])<1 else 'large') for r in csv.DictReader(f)}
gaps=gapmap()
def item(r,gs,first):
    k=0;slots=[]
    for i,s in enumerate(gs):
        gap=('open' if first else 'line') if i==0 else gaps.get((*loc(r),k),'gap')
        slots.append([len(s),gap])
        k+=len(s)
    return slots
def positions(r,gs,first):
    for i,(s,(n,p)) in enumerate(zip(gs,item(r,gs,first))):
        for j,w in enumerate(s):
            left=p if not j else 'in'
            right=('end' if i==len(gs)-1 else 'stop') if j==n-1 else 'in'
            prev=s[j-1][-1] if j else '-'
            yield w,left,right,prev
def learn(data):
    T=defaultdict(Counter)
    for r,gs,first in data:
        for w,L,R,prev in positions(r,gs,first):
            stem=core(w);seq=units(stem)
            pre=w[:len(w)-len(norm(w,4))]
            family='G' if stem[0] in 'ktpf' else 'B' if stem.startswith(('ch','sh')) else stem[0] if stem[0] in 'ao' else ''
            # Definitions must agree with deterministic stripping.
            assert pre+stem+('y' if norm(w,4)!=stem else '')==w
            kind='gap' if L in ('small','large') else L
            Z=kind if kind!='in' else R
            for key in ['H','H/'+Z,'H/'+Z+'/'+prev]:
                T[key][seq[0]]+=1
            if family:
                for key in ['P/'+family,'P/'+family+'/'+kind]:
                    T[key][pre]+=1
                if L!=kind:T['P/'+family+'/'+L][pre]+=1
                if L=='in':T['P/'+family+'/in/'+prev][pre]+=1
            if stem.endswith(('l','r','s')):
                for key in ['Y','Y/'+R,'Y/'+R+'/'+stem[-1]]:T[key]['y' if stem!=norm(w,4) else '']+=1
            for a,b,c in zip(('~',*seq),seq,(*seq[1:],'$')):
                for key in ['T/'+b,'T/'+a+'/'+b,'R/'+R+'/'+a+'/'+b]:T[key][c]+=1
    return {k:sorted(v.items()) for k,v in T.items()}
def make():
    models={}
    for h in '123':
        model=learn(list(rows(h)));models[h]=model
        print('hand',h,'tables',len(model),'counts',sum(map(len,model.values())))
    (base/'styles.js').write_text('const profiles='+json.dumps(models,separators=(',',':'))+';',encoding='utf8')
if __name__=='__main__':make()
