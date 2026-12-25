"""Measure leftward sweep before the join and change where on the curve we start."""
from measurements import *
from local import loadlocal

def shifted():
    out=[];ends={}
    for r in read('../descent/words'):
        ends[r['page']]=max(ends.get(r['page'],0),int(r['line']))
    marks=cases()
    for cut in [.30,.22,.40]:
        samples=list(profiles(cut))
        skip=set((base/'local_excluded.txt').read_text().split())
        local=[(a,trace(z,cut,14)[0]) for a,z in loadlocal() if a['n'] not in skip]
        for a,p,_ in samples:
            if not a['case']:continue
            t=marks[a['id']];x=-float(t['dx']);y=float(t['dy'])
            j=y-3;d=at(p,j)-at(p,1)
            for b,q in [(b,q) for b,q,_ in samples if b['group']=='blank' and b['hand']==a['hand']]+[(b,q) for b,q in local if a['case'] in (28,267) and a['page']==b['page']]:
                ln=int(b['id'].split('.')[1])
                z=dict(cut=cut,case=a['case'],n=b['n'],id=b['id'],hand=a['hand'],group=b['group'],page=b['page'],line=ln,
                       last=int(ln==ends[b['page']]),x=rnd(x),y=rnd(y),horiz=rnd(at(q,y)),as_far=int(at(q,y)>=x),
                       within_x=int(at(q,y)>=x-1),beyond_x=int(at(q,y)>=x+1),
                       later_y='' if b['group']=='local' and y+1>14 else int(at(q,y+1)>=x),earlier_y=int(at(q,y-1)>=x),
                       start=1,stop=rnd(j),move=rnd(d),at_stop=rnd(at(q,j)),far_stop=int(at(q,j)>=at(p,j)))
                for k in (0,1,2,3,4,6,8):
                    val=at(q,j+k)-at(q,1+k)
                    z['shift'+str(k)]=rnd(val);z['match'+str(k)]=int(val>=d)
                out.append(z)
    put('timing',out)
    roll=[]
    for cut,cc in by(out,'cut').items():
        for num,g in by(cc,'case').items():
            for name in ['blank','last','local','first10','later']:
                z=[a for a in g if (a['group']=='blank' and (name=='blank' or (name=='last' and a['last']))) or
                   (a['group']=='local' and (name=='local' or (name=='first10' and a['line']<=10) or (name=='later' and a['line']>10)))]
                if not z:continue
                h=z[0]
                d=dict(cut=cut,case=num,group=name,n=len(z),reached=sum(r['horiz']!='' for r in z),
                       **{k:sum(a[k] for a in z) if z[0][k]!='' else '' for k in 'as_far within_x beyond_x later_y earlier_y far_stop'.split()},
                       stop=h['stop'],move=h['move'])
                for k in (0,1,2,3,4,6,8):
                    vs=[r['shift'+str(k)] for r in z if r['shift'+str(k)]!='']
                    d['usable'+str(k)]=len(vs)
                    d['match'+str(k)]=sum(a['match'+str(k)] for a in z)
                roll.append(d)
                if cut==.30 and (name=='local' or (num in (28,267) and name in ('blank','first10','later'))):print(d)
    put('timing_counts',roll)
if __name__=='__main__':shifted()
