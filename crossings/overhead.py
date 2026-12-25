"""Does the position of a potential descender above predict an unmarked lower bench?"""
from search import *
sys.path.insert(0,str(work/'span'))
from material import indices,records,mapping
from scipy.stats import norm
def matches(code='ZL',join=False):
    import itertools
    w,ix=indices(code,join)
    out=defaultdict(dict)
    for p,rs in itertools.groupby(records(code),key=lambda a:a.page):
        if p not in coords:continue
        rows=list(rs);bs=coords[p]
        toks=[s for a in rows for s in a.words(not join)]
        mp=mapping(toks,bs);offset=0
        for row in rows:
            ts=row.words(not join);m=offset;offset+=len(ts)
            if row.kind!='P' or row.subkind not in ('0','1') or not row.locus.isdigit():continue
            for j,x in enumerate(ts,1):
                i=ix.get((p,row.locus,j))
                k,run=mp.get(m+j-1,(-1,0))
                if k<0 or run<4 or i is None:continue
                t,X,Y,W,H=bs[k]
                if W<6 or H<6:continue
                a=w[i]
                assert t==x==a.text
                after='' if i==len(w)-1 or w[i+1].before!='plain' else w[i+1].text
                out[p,int(row.locus)][j]=dict(page=p,line=int(row.locus),j=j,text=x,x=X,y=Y,w=W,h=H,
                                           hand=a.hand,role=a.role,sheet=a.sheet,q=int(after.startswith('q')) if after else -1)
    return out
def tests(data,offset=-1,dx=0,span=.12):
    scales={p:np.median([b[3] for b in z]) for p,z in coords.items()}
    for (p,l),v in data.items():
        scale=scales[p];partner=data.get((p,l+offset))
        if not partner:continue
        for a in v.values():
            t=a['text']
            if not t.startswith(('ch','sh')):continue
            target=a['x']+(.18+dx)*scale
            def proximity(b):
                vertical=np.sign(offset)*(b['y']+.5*b['h']-a['y']-.5*a['h'])/scale
                return .15<=vertical<=1.8*abs(offset) and b['x']-.10*scale<=target<=b['x']+b['w']+.10*scale
            above=[b for b in partner.values() if proximity(b)]
            if not above:continue
            hits=[]
            for b in above:
                for typ,x in [('q',b['x']+.10*scale),('y',b['x']+b['w']-.12*scale)]:
                    if not (b['text'].startswith('q') if typ=='q' else b['text'].endswith('y')):continue
                    delta=(x-target)/scale
                    if abs(delta)<=span:hits.append((abs(delta),typ,b['j'],b['text'],delta))
            d,typ,pos,txt,delta=min(hits) if hits else ('','','','','')
            yield dict(**a,tail=t[2:],sh=int(t.startswith('sh')),hit=int(bool(hits)),upper=txt,uj=pos,
                       kind=typ,delta=round(float(delta),4) if typ else '',scale=scale)
def groupkey(r,mode):
    if mode=='page':return (r['page'],r['role'])
    if mode=='word':return (r['page'],r['role'],r['tail'])
    if mode=='q':return (r['page'],r['role'],r['tail'],r['q'])
    if mode=='row':return (r['page'],r['line'])
    raise ValueError(mode)
def compare(rows,mode,kind='',predict='hit'):
    groups=defaultdict(list)
    if kind:rows=[a for a in rows if a['kind'] in (kind,'')]
    for a in rows:
        if a[predict]<0:continue
        groups[groupkey(a,mode)].append(a)
    obs=ex=variance=total=nr=ng=ac=bc=0
    blocks=defaultdict(float)
    for v in groups.values():
        n=len(v);m=sum(r['sh'] for r in v);h=sum(r[predict] for r in v)
        if not (0<h<n and 0<m<n):continue
        a=sum(r['sh']*r[predict] for r in v);b=m-a;c=h-a;d=n-m-c
        ac+=a*d/n;bc+=b*c/n
        obs+=a;ex+=m*h/n;blocks[v[0]['sheet']]+=a-m*h/n
        variance+=m*h*(n-m)*(n-h)/(n*n*(n-1));total+=n;nr+=h;ng+=1
    sd=np.sqrt(sum(x*x for x in blocks.values()))
    return dict(groups=ng,total=total,exposed=nr,obs=obs,expected=round(ex,2),mh=round(ac/bc,3) if bc else None,z=round((obs-ex)/np.sqrt(variance),2) if variance else None,
                sheets=len(blocks),cluster=round((obs-ex)/sd,2) if sd else None)
def run():
    alltests=[]
    for code,join in [('ZL',False),('ZL',True),('IT',False),('RF',False)]:
        data=matches(code,join)
        for offset,dx in [(-1,0),(-1,-.5),(-1,.5),(-2,0),(1,0)]:
            rows=list(tests(data,offset,dx))
            if offset==-1 and not dx:
                print(code,join,len(rows),Counter((r['sh'],r['hit']) for r in rows),flush=True)
                if code=='ZL' and not join:writecsv('overhead.csv',rows)
            for mode in ['page','row','word','q']:
                for k in ['','q','y'] if offset==-1 and dx==0 else ['']:
                    info=dict(code=code,join=join,offset=offset,dx=dx,mode=mode,kind=k or 'both')
                    v=compare(rows,mode,k)
                    alltests.append(dict(**info,**v))
                    if code=='ZL' and not join and (not k or mode=='word'):print(*info.values(),*v.values())
    writecsv('overhead_tests.csv',alltests)
if __name__=='__main__':run()
