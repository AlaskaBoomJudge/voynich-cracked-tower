"""Directly compare like strokes with different spellings on each face."""
from slant import *
def test():
    results=[];totals=[]
    for k in ('posts','q'):
        z=load(k)
        for c in (('different','kk','tt','other') if k=='posts' else ('different',)):
            t=analyze(k,'sweep',c,sample=z)
            results+=summary(t);totals+=t
        if k=='posts':
            fit={a['id']:a for a in read('../fit/registered')}
            sel=[a for a in z if min(float(fit[a['id']][u]) for u in ('oscore','pscore'))>=.7]
            results+=summary(analyze('post_strict',sample=sel))
            # Preserve actual within-page angle distribution by glyph and prefix.
            for a in z:
                a['group']=a['page']+a['prior']+str(a['text'].startswith('q'))
            for grp in by(z,'group').values():
                mu=np.mean([a['sweep'] for a in grp])
                for a in grp:a['centered']=a['sweep']-mu
            results+=summary(analyze('post_group','centered',sample=z))
    put('controls',results);put('control_pages',totals)
def middle():
    g=data()
    i,j,f,z=edges(g)
    words=stream()
    mid=np.array([w.text.endswith('y') for w in words])[arr(g,'order')[i]+1]
    d=abs(arr(g,'sweep')[i]-arr(g,'sweep')[j])
    out=[];res=[]
    for c in ['different','other']:
        keep=z['different'].copy()
        if c=='other':keep&=z['other']
        for page,ix in groups(arr(g,'page')[i]).items():
            v=ix[keep[ix]]
            if not len(v):continue
            b=d[v].mean();a=g[i[v[0]]]
            for flag,mask in [('skip_y',mid),('skip_no_y',~mid)]:
                t=v[f['skip1'][v]&mask[v]]
                if len(t):out.append(dict(mode='main',variant='sweep',condition=c,adjust=0,hand=a['hand'],sheet=a['sheet'],page=page,relation=flag,
                    n=len(t),obs=fmt(d[t].sum()),exp=fmt(len(t)*b)))
        res+=summary([a for a in out if a['condition']==c])
    put('middle',res)
if __name__=='__main__':test();middle()
