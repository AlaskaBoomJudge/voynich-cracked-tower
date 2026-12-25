"""Does any repeat tendency persist across the illustration? Compare with other rows on the same page."""
from readers import *
def contacts(code,join=False):
    raw=rawbody(code)
    for para in paragraphs(records(code)):
        prev=[]
        for r in para:
            ss=segments(raw[loc(r)],join)
            for j,s in enumerate(ss):
                if prev and s:
                    yield r,'gap' if j else 'wrap',prev,s
                for k in range(1,len(s)):
                    yield r,'plain',s[:k],s[k:]
                prev=s
def pick(a,b,typ):
    if typ in ('kt','bench'):
        H=HEADS[:2] if typ=='kt' else HEADS[2:]
        def first(s):
            return next((h for w in s if ok(w) and (h:=parse(w)[1]) in H),None)
        return first(reversed(a)),first(b)
    i,j,method={'near':(-1,0,start),'starts':(0,0,start),'start2':(0,1,start),'ends':(-1,0,end),
          'tails':(-1,0,lambda w:parse(w)[2]),'base':(-1,0,lambda w:parse(w)[1]),
          'raw':(-1,0,str),'norm':(-1,0,norm),'startnorm':(0,0,lambda w:parse(w)[1]),
          'second':(1,1,start),'last':(-1,-1,end),'sizes':(-1,0,lambda w:len(units(w)))}[typ]
    if i>=len(a) or j>=len(b) or not ok(a[i]) or not ok(b[j]):return None,None
    return method(a[i]),method(b[j])
def shuffle(groups,n=1999):
    # Preserve the marginal distribution within each page, conditional on eligibility.
    rng=np.random.default_rng(633);rates=np.zeros(n+1);N=0
    for pairs in groups.values():
        if len(pairs)<2:continue
        ids={a:i for i,a in enumerate(dict.fromkeys(z for p in pairs for z in p))}
        a,b=np.array([(ids[u],ids[v]) for u,v in pairs]).T
        pr=np.tile(b,(n+1,1));rng.permuted(pr[1:],axis=1,out=pr[1:])
        rates+=(a==pr).sum(1);N+=len(b)
    return N,rates
def show(k,N,rates):
    print(' %-13s %4d actual %4d expected %5.1f delta %+.2f pp p+ %.4f p- %.4f'%(k,N,rates[0],rates[1:].mean(),100*(rates[0]-rates[1:].mean())/max(N,1),np.mean(rates>=rates[0]),np.mean(rates<=rates[0])))
def horizontals(code,join=False):
    print(code,'joined',join)
    pool=list(contacts(code,join));pages={r.page for r,k,a,b in pool if k=='gap'}
    for tag in ('gap','wrap','plain'):
        print(tag)
        for typ in (('starts','start2','second','startnorm','last') if tag=='gap' else ())+('near','base','ends','tails','raw','norm','sizes','kt','bench'):
            groups=defaultdict(list)
            for r,k,a,b in pool:
                if k!=tag or r.page not in pages:continue
                x,y=pick(a,b,typ)
                if x and y:groups[r.page].append((x,y))
            show(typ,*shuffle(groups,999))
def verticals(code,n=4999):
    # Exchange complete rows within each paragraph. Carry along any lines
    # ineligible for this vertical comparison as fixed holes.
    print('vertical one-gap lines',code)
    raw=rawbody(code);rng=np.random.default_rng(883)
    by=defaultdict(list)
    for para in paragraphs(records(code)):
        rows=[segments(raw[loc(r)]) for r in para]
        for slot,which,offset,func in [('first',0,0,start),('after gap',1,0,start),('second after',1,1,start),('before gap',0,-1,end),('last',1,-1,end)]:
            groups=[]
            for j,g in enumerate(rows):
                if len(g)==2 and all(g) and offset<len(g[which]) and ok(g[which][offset]):
                    groups.append((j,func(g[which][offset])))
            if len(groups)>=2:by[slot].append(groups)
    for typ,groups in by.items():
        N=0;counts=np.zeros(n+1)
        for g in groups:
            ids={v:i for i,v in enumerate(dict.fromkeys(v for j,v in g))}
            z=np.array([ids[v] for j,v in g]);idx=np.array([j for j,v in g]);good=np.diff(idx)==1
            if not good.any():continue
            p=np.tile(z,(n+1,1));rng.permuted(p[1:],axis=1,out=p[1:])
            counts+=((p[:,1:]==p[:,:-1])&good).sum(1);N+=good.sum()
        show(typ,N,counts)
if __name__=='__main__':
    for code in sources:
        verticals(code);horizontals(code)
    horizontals('ZL',True)
