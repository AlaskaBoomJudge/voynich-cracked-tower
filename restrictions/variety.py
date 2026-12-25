"""Use the contrast between Hand 1 and 2 to predict which positions receive bare k in Hand 3."""
from atlas import *
from moves import meta
from scipy.special import gammaln,logsumexp
from scipy.optimize import minimize_scalar
def table(rows):
    l=y=bare=observed=0
    for a,b in rows:
        flag=a.text.endswith('l')
        l+=flag;y+=not flag;bare+=b.text.startswith('k');observed+=flag and b.text.startswith('k')
    support=np.arange(max(0,bare-y),min(l,bare)+1)
    w=-gammaln(support+1)-gammaln(l-support+1)-gammaln(bare-support+1)-gammaln(y-bare+support+1)
    return l,y,bare,observed,support,w
def logp(row,theta):
    l,y,bare,o,x,w=row
    score=w+x*theta
    return float(score[o-x[0]]-logsumexp(score))
def solve(rows):
    rows=[q for q in rows if len(q[4])>1]
    if not rows:return np.nan
    return minimize_scalar(lambda u:-sum(logp(row,u) for row in rows),bounds=(-8,8),method='bounded').x
def fit(c,j,grouping):
    ws=stream(c,j);d=defaultdict(list)
    for a,b in zip(ws,ws[1:]):
        if b.before=='plain' and a.text.endswith(('l','y')) and len(units(a.text))>1 and core(b.text).startswith('k'):
            extra={'page':(), 'page_role':(b.role,), 'page_word':(core(b.text),),'strict':(core(b.text),b.role)}[grouping]
            d[a.page,*extra].append((a,b))
    ts=[(k[0],table(v)) for k,v in d.items()]
    b1,b2=[solve([q for page,q in ts if meta[page]['group'][2]==h]) for h in ('1','2')]
    print(grouping,'fitted odds ratios for hands 1,2',round(math.exp(b1),3),round(math.exp(b2),3))
    by=defaultdict(list)
    for page,q in ts:
        section,lang,h=meta[page]['group']
        if h in ('1','2'):continue
        by[h,str(lang),section].append((page,q))
    rec=[]
    for k,rows in sorted(by.items()):
        def metrics(rows):
            ll=sum(logp(q,b2)-logp(q,b1) for _,q in rows)/math.log(2)
            l,y,bare,o=np.sum([q[:4] for _,q in rows],axis=0)
            return [len(rows),sum(len(q[4])>1 for _,q in rows),o,l,bare-o,y,round(ll,4)]
        page_level=[(p,metrics([(t,q) for t,q in rows if t==p])) for p in sorted({t for t,q in rows})]
        for page,m in page_level:rec.append([c,j,grouping,*k,page,*m])
        print(*k,*metrics(rows),'pages H2,H1,tie',*[sum(np.sign(m[-1])==u for p,m in page_level) for u in (1,-1,0)])
    return rec
if __name__=='__main__':
    with (base/'variety.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow('reading joined control test_hand currier section page strata informative bare_l total_l bare_y total_y bits_favor_hand2'.split())
        for cd,j in [('ZL',False),('IT',False),('RF',False),('ZL',True)]:
            print(cd,j)
            for grouping in ['page','page_role','page_word','strict']:wr.writerows(fit(cd,j,grouping))
