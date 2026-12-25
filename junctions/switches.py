"""Audit pairwise comparisons. A paragraph or token can contribute more than once."""
from boundaries import *

def extra(xs):
    keep={(v.r.page,v.r.locus) for v in xs}
    for p in allparas():
        for i,r in enumerate(p):
            if (r.page,r.locus) in keep:continue
            yield Row(r,words(r),r.page+'.'+p[0].locus,i,len(p),'')

def cases(ds,p,where='paragraph',lag=1):
    initial={'d':'a','q':'o'}[p]
    pool=defaultdict(lambda:[[],[]])
    for v,j,_,b in ds:
        if j<lag:continue
        a=v.t[j-lag]
        if not ok(a) or end(a) not in ('r','s','y') or a=='y':continue
        root=b[1:] if b.startswith(p) else b
        if not root.startswith(initial):continue
        key=(v.pid,root) if where=='paragraph' else (v.pid,v.pos,root)
        pool[key][int(end(a)=='y')].append((v,j,a,b))
    return pool

def compare(ds,p,where='paragraph',lag=1,wr=None):
    pool=cases(ds,p,where,lag);counts=Counter();units=defaultdict(set);ids=defaultdict(set);byroot=Counter()
    for key,(rs,y) in pool.items():
        for (v,j,a,b),(w,k,c,d) in product(rs,y):
            x=int(d.startswith(p))-int(b.startswith(p))
            counts[x]+=1;units[x].add(v.pid)
            if x:byroot[key[-1],x]+=1
            ids[x].update([(v.r.page,v.r.locus,j),(w.r.page,w.r.locus,k)])
            if wr:
                wr.writerow([p,x,v.half,v.r.hand,v.pid,key[-1],v.r.locus,j+1,a,b,w.r.locus,k+1,c,d])
    print(p,where,'distance',lag,'pairs forward/reverse/tied',counts[1],counts[-1],counts[0],
          'paragraphs forward/reverse/both',len(units[1]),len(units[-1]),len(units[1]&units[-1]),
          'unique target tokens forward/reverse',len(ids[1]),len(ids[-1]),'roots',byroot.most_common(6))

def run():
    xs=rows();base=list(links(xs));rest=list(extra(xs));more=list(links(rest))
    final=[(v,len(v.t)-1,v.t[-2],v.t[-1]) for v in xs+rest if len(v.t)>=2 and all(map(ok,v.t[-2:]))]
    print('main, extra lines:',len(xs),len(rest),'extra nonfinal, final edges',len(more),len(final))
    with (dest/'switches.csv').open('w',encoding='utf8',newline='') as f:
        wr=csv.writer(f);wr.writerow(['prefix','direction','half','hand','paragraph','base','rs_locus','rs_position','rs_before','rs_target','y_locus','y_position','y_before','y_target'])
        for p in 'dq':
            print('main')
            compare(base,p,wr=wr)
            compare(base,p,'line')
            compare(base,p,lag=2)
            for h in (0,1):compare([a for a in base if a[0].half==h],p)
            for tag,ds in [('strict',list(links(xs,True))),('joined',list(links(rows(merge=True)))),('other lines only',more),('all nonfinal',more+base),('final only',final),('all incl final',more+base+final)]:
                print(tag,end=' ');compare(ds,p)
    with (dest/'expanded.csv').open('w',encoding='utf8',newline='') as f:
        wr=csv.writer(f)
        wr.writerow(['prefix','direction','half','hand','paragraph','base','rs_locus','rs_position','rs_before','rs_target','y_locus','y_position','y_before','y_target'])
        for p in 'dq':compare(more+base+final,p,wr=wr)
    for v in xs:
        if (v.r.page,v.r.locus) in [('f116r','48'),('f31r','2'),('f39r','3')]:print(v.r.page,v.r.locus,*v.t)
if __name__=='__main__':run()
