from windows import *
def score(rows):
    tr={(a['id'],a['side']):a for a in rows}
    ws=read('windows.csv')
    ratings=''.join((base/'ratings.txt').read_text().split())
    assert len(ratings)==len(ws)==750 and set(ratings)==set('RSXU')
    res=[]
    for r,m in zip(ws,ratings):
        a=tr[r['upper'],'start' if r['kind']=='q' else 'end']
        assert r['x']==a['x'] and r['y']==a['y']
        res.append(dict(**r,rating=m,**{k:a[k] for k in ['score','shape','sz','weak','drop','strong','strict','reaches']}))
    return res
def metrics():
    z=score(read('traces.csv'));write('checks.csv',z)
    out=[]
    for k in ('q','y','l'):
        for cut in [0,.6,.65,.7,.75]:
            rows=[a for a in z if a['kind']==k and float(a['shape'])>=cut]
            counts=Counter(a['rating'] for a in rows)
            clean=[a for a in rows if a['rating'] in 'RS']
            for field in ['weak','drop','strong','strict']:
                tp,fp,tn,fn=[sum((int(a[field])>=DEPTH[k])==p and (a['rating']=='R')==q for a in clean) for p,q in [(1,1),(1,0),(0,0),(0,1)]]
                sensitivity=tp/max(tp+fn,1);spec=tn/max(tn+fp,1)
                stats=dict(kind=k,cut=cut,n=len(rows),R=counts['R'],S=counts['S'],X=counts['X'],U=counts['U'],
                         trace=field,agree=tp+tn,clear=len(clean),sensitivity=round(sensitivity,3),specificity=round(spec,3),balanced=round(.5*(sensitivity+spec),3))
                out.append(stats)
                if (cut in [0,.65,.7] and field=='drop') or cut==.65:print(*stats.values())
    write('accuracy.csv',out)
if __name__=='__main__':metrics()
