"""Match the spelling of both words except for precisely two candidate marks."""
from sides import *
from breaks import edges
def variants(w):
    if w.startswith(('ch','sh')) and len(w)>2:yield 'S',w[2:],int(w[0]=='s')
    if w.startswith(('da','a')) and len(w.removeprefix('d'))>1:yield 'D',w.removeprefix('d'),int(w[0]=='d')
    if w.startswith(('qo','o')) and len(w.removeprefix('q'))>1:yield 'Q',w.removeprefix('q'),int(w[0]=='q')
    if len(w)>1 and end(w) in ('r','l'):yield 'L',w[:-1],int(w[-1]=='l')
    if spelling(w):yield 'G',norm(w),int(spelling(w)!='bare')
    if parse(w)[1] in ('k','t'):
        p,h,t=parse(w)
        if t:yield 'T',p+'_'+t,int(h=='t')
def dataset(code,join=False):
    by=defaultdict(list)
    for e in edges(code,join):
        if e.tag!='plain':continue
        for (i,r,b),(j,s,c) in itertools.product(variants(e.a),variants(e.b)):
            by[i+j].append((e,r,s,b,c))
    return by
def results(ds,key,draws=9999):
    counts=defaultdict(lambda:np.zeros(4,int))
    for e,r,s,b,c in ds:counts[key(e,r,s)][2*b+c]+=1
    responsive=[];n=0;fwd=rev=0;weighted=np.zeros(3);sheets=set()
    for k,v in counts.items():
        a,b,c,d=map(int,v)
        if min(a+b,c+d)==0:continue
        w=(a+b)*(c+d)/(a+b+c+d)
        weighted+=[w,w*b/(a+b),w*d/(c+d)]
        n+=sum(v);fwd+=a*d;rev+=b*c
        if a*d+b*c:responsive.append(k)
    if not n:return [len(ds),0,0,0,0,0,0,0,1.]
    a,b,c,d=np.array([counts[k] for k in responsive]).T if responsive else np.zeros((4,0),int)
    m=a+b+c+d
    effect=sum(d-(c+d)*(b+d)/m);tail=1.
    if draws and len(m):
        rng=np.random.default_rng(812)
        sim=np.zeros(draws)
        for A,B,C,D in zip(a,b,c,d):sim+=rng.hypergeometric(B+D,A+C,C+D,size=draws)
        d0=sum(d)-effect;tail=(1+sum(abs(sim-d0)>=abs(effect)-1e-8))/(draws+1)
    return [len(ds),n,len(responsive),round(100*weighted[1]/weighted[0],2),round(100*weighted[2]/weighted[0],2),round(100*effect/weighted[0],2),fwd,rev,round(tail,6)]
def main(code,join=False):
    ds=dataset(code,join)
    print(code,join,'N, matched N, doubly varying groups, weighted 0%, 1%, change pp, concordant pairs, discordant pairs, p(two-sided)')
    sections={r.page:r.section for r in records(code)}
    keys={'exact':lambda e,r,s:(r,s),'hand':lambda e,r,s:(e.hand,r,s),'section':lambda e,r,s:(sections[e.page],e.hand,r,s),
          'slot':lambda e,r,s:(e.hand,e.pos==1,e.pos==e.n-1,r,s),'page':lambda e,r,s:(e.page,r,s)}
    if code=='ZL' and not join:
        with (root/'matches.csv').open('w',newline='') as f,(root/'table.csv').open('w',newline='') as g:
            wr=csv.writer(f);wr.writerow(['marks','hand','left_remaining','right_remaining','first_mark','second_mark','page','locus','after','left','right'])
            t=csv.writer(g);t.writerow(['marks','N','matched_N','groups_varying_both','rate_0','rate_1','difference_pp','concordant','discordant','p_unadjusted'])
            for k in sorted(ds):
                v=results(ds[k],keys['hand'])
                t.writerow([k,*v])
                if k in ('LD','LG','SQ','DD','QQ','TT','SS'):
                    grouped=defaultdict(list)
                    for e,r,s,b,c in ds[k]:grouped[e.hand,r,s].append((b,c,e))
                    for (hand,r,s),rec in sorted(grouped.items()):
                        if len(set(v for v,_,_ in rec))<2 or len(set(v for _,v,_ in rec))<2:continue
                        for b,c,e in rec:wr.writerow([k,hand,r,s,b,c,e.page,e.locus,e.pos,e.a,e.b])
    for k in ('LD','LG','SQ','DD','QQ','TT','SS','LQ'):
        for typ,fn in keys.items():
            if (code!='ZL' or join) and typ!='hand':continue
            print(k,typ,*results(ds[k],fn))
        if k in ('TT','SS'):
            print(k,'different spellings',*results([t for t in ds[k] if t[1]!=t[2]],keys['hand']))
if __name__=='__main__':
    for c in sources:main(c)
    main('ZL',True)
