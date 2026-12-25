"""Select short and overhanging contacts, separately from the earlier sh-opening sample."""
from register import *
def mapped():
    return {r['page']:{k:float(v) for k,v in r.items() if k!='page'} for r in readcsv(here/'maps.csv')}
def sources():
    ls=readcsv(work/'interruptions/measured.csv')
    for a in ls:
        for k in a:
            if k in ['page','locus','a','b']:continue
            a[k]=float(a[k]) if k in ['distance','scale'] else int(a[k])
        yield a
def flags(a):
    t=a['a'];b=a['b']
    return [k for k,ok in [
        ('final',t.endswith('sh')),
        ('tight',t[-3:-1]=='sh' and a['distance']<=.1),
        ('reach',re.match('^c?[pf]',b)),
        ('short',t.startswith('sh') and (a['x2']-a['x'])/a['scale']<=.55)] if ok]
def locate(a,t):
    x=lambda u:round(t['x0']+t['sx']*u)
    y=lambda v:round(t['y0']+t['sy']*v)
    return dict(x0=x(a['x']),x1=x(a['x']+a['w']),x2=x(a['x2']),x3=x(a['x2']+a['w2']),
                y=y(a['y']+.5*a['h']),score=t['score'])
def cases():
    m=mapped()
    data=list(sources())
    print('Pairs',len(data),'with sh on left',sum('sh' in a['a'] for a in data))
    frame=[a for a in data if 'sh' in a['a'] and (scans/(a['page']+'.jpg')).is_file()]
    print('With scans',len(frame),'pages',len({a['page'] for a in frame}))
    out=[]
    for a in frame:
        f=flags(a)
        if not f:continue
        r={k:a[k] for k in ('page','locus','pos','a','b','run','marked')}
        out.append(dict(id=len(out)+1,**r,reason='+'.join(f),**locate(a,m[a['page']])))
    print('Candidates',len(out),'pages',len({a['page'] for a in out}),Counter(k for a in out for k in a['reason'].split('+')))
    assert len({(a['page'],a['locus'],a['pos']) for a in out})==len(out)
    return out
if __name__=='__main__':writecsv('search.csv',cases())
