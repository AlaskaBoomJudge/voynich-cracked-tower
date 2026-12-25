"""Recompute the main coefficients directly from grouped sums. Index the review crops."""
from locate import *

def slope(rows, keys, x, y):
    grouped=defaultdict(list)
    for r in rows:grouped[tuple(r[k] for k in keys.split())].append((float(x(r)),float(y(r))))
    s=t=0.
    for g in grouped.values():
        u=sum(a for a,b in g)/len(g)
        s+=sum((a-u)*b for a,b in g)
        t+=sum((a-u)**2 for a,b in g)
    return round(100*s/t,3)

def check():
    pos=read('rows.csv')
    assert len(pos)==len({r['id'] for r in pos})==14562
    print('Rows',len(pos),'faces',len({r['page'] for r in pos}),'sheets',len({r['sheet'] for r in pos}))
    keys='page role rowtype'
    for target,point in [('ch',-2.888),('tall',2.138)]:
        assert slope(pos,keys,lambda r:float(r['up'])/5,lambda r:r['opening']==target)==point
    sites=[a for a in read('prefix_sites.csv') if a['place']=='prior']
    for pre,n,k,m,j,b,c in [('o',338,157,2466,1634,-21.371,-20.420),('qo',349,263,2033,1813,-13.611,-16.420)]:
        g=[a for a in sites if a['pre']==pre]
        assert len(g)==len(set(a['id'] for a in g))==n+m
        assert all(a['hit']==a['s4' if pre=='o' else 's8'] for a in g)
        assert sum(int(a['hit']) for a in g)==n
        assert sum(a['hit']=='1' and a['tall']=='1' for a in g)==k
        assert sum(a['hit']=='0' and a['tall']=='1' for a in g)==j
        for f,d in [(keys,b),('page line',c)]:
            assert slope(g,f,lambda r:r['hit'],lambda r:r['tall'])==d
        profile=[(i,slope(g,keys,lambda a:a['s'+str(i)],lambda a:a['tall'])) for i in range(-6,15)]
        assert min(profile,key=lambda v:v[1])[1]==b
    loc=[a for a in read('locations.csv') if a['side']==('start' if a['kind']=='q' else 'end')]
    idx={(a['upper'],a['kind']):a for a in loc}
    primary=[a for a in loc if float(a['shape'])>=.65]
    print('Primary',len(primary),'faces',len({a['page'] for a in primary}))
    for k,n,b in [('q',440,.071),('y',890,-1.023),('l',353,-3.202)]:
        arr=[a for a in primary if a['kind']==k]
        assert len(arr)==n
        assert slope(arr,'page',lambda r:float(r['drop'])/5,lambda r:r['opening']=='ch')==b
    cases=[];seen=set()
    for name,mark,key,count in [('checks','rating','ratings',750),('check2','mark','second',610),('contact','code','contact',440)]:
        rows=read(name+'.csv')
        assert len(rows)==count
        assert ''.join(a[mark] for a in rows)==''.join((base/(key+'.txt')).read_text().split())
        for a in rows:
            k=a.get('kind','q');u=(a['upper'],k);r=idx[u]
            assert a['x']==r['x'] and a['y']==r['y'] and a['page']==r['page']
            assert r['id']==a.get('id',r['id'])
            assert name=='contact' or u not in seen
            seen.add(u)
            depth=int(a.get('depth',22))
            assert int(a['top'])+int(a['h'])-1==int(r['y'])+depth
            cases.append([a['label'],r['upper'],k,a[mark],depth,*[int(a[x]) for x in ('left','top','w','h','x','y','drop')],r['id'],r['word'],r['text']])
        print(name,Counter(a[mark] for a in rows))
    assert len(cases)==len({r[0] for r in cases})==1800
    assert len({a['upper'] for a in rows})==440
    assert slope([a for a in rows if a['code'] in 'RS'],'page',lambda r:float(r['drop'])/5,lambda r:r['opening']=='ch')==5.536
    for p in {a[1].split('.')[0] for a in cases}:
        assert (topdir/'data'/'raw'/'beinecke_half'/(p+'.jpg')).is_file()
    print(len(cases),'windows on',len(seen),'distinct upper word and letter combinations')
    (base/'catalog.js').write_text('const reviews='+json.dumps(cases,separators=(',',':'))+';\n',encoding='utf8')
if __name__=='__main__':check()
