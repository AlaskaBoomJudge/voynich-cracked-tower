"""Simple readable rules at each boundary. No fitting of cutoffs to validation data."""
from common import *
def branch(a):
    if a=='y':return 'single-y'
    if end(a) in ('l','n','r'):return 'LNR'
    if end(a)=='y':return 'Y'
    return 'rest'
def family(b):return b.startswith(('o','qo'))
def label(b):return 'ch/sh' if B(b) else 'q' if b.startswith('q') else 'other'
def transitions(xs,j):
    for v in xs:
        for i in ([j] if j<2 else range(2,len(v.t)-2)):
            a,b=v.t[i:i+2]
            if ok(a) and ok(b):yield v,a,b

def summary(xs):
    print('n',len(xs),'hands',Counter(v.r.hand for v in xs))
    for name,ss in [('all',xs)]+[(h,[v for v in xs if v.r.hand==h]) for h in '123']:
        for key in ('LNR','Y','single-y','rest'):
            s=[v.t[1] for v in ss if branch(v.t[0])==key]
            if not s:continue
            print(name,key,len(s),'ch sh q qo o',*[sum(x.startswith(k) for x in s) for k in ('ch','sh','q','qo','o')])
    for j in (0,1,2):
        data=list(transitions(xs,j))
        print('predecessor',j+1,'(3 includes all later nonfinal targets)')
        for key in ('LNR','Y'):
            for c in (['all'] if j==0 else ['all','ch','sh']):
                s=[b for v,a,b in data if branch(a)==key and (c=='all' or start(a)==c)]
                if not s:continue
                counts=[sum(x.startswith(k) for x in s) for k in ('ch','sh','q','qo','o')]
                print(key,c,len(s),'ch sh q qo o',*counts,'q%% %.1f qo/(qo+o)%% %.1f'%(100*counts[2]/len(s),100*counts[3]/max(1,sum(counts[3:]))))
        for w in ['ol','okeey','okain','okedy']:
            print('same base',w,[(key,sum(x.startswith('q') for x in s),len(s)) for key in ('LNR','Y') for s in [[b for v,a,b in data if branch(a)==key and strip(b,'q')==w]]])
        for k in ['ch','sh','shedy','chedy','shey','chey']:
            s=[b for v,a,b in data if (start(a) if k in ('ch','sh') else a)==k]
            print(k,'to q',sum(x.startswith('q') for x in s),len(s))
        d=[(v,a,b) for v,a,b in data if branch(a) in ('LNR','Y') and family(b)]
        for desc,pick in [('ending',lambda a:branch(a)=='Y'),('ending_or_sh',lambda a:branch(a)=='Y' or start(a)=='sh')]:
            y=np.array([b.startswith('q') for v,a,b in d])
            correct=np.array([pick(a) for v,a,b in d])==y
            print(desc,len(d),'right',correct.sum(),'baseline',max(sum(y),sum(~y)),'accuracy %.3f'%correct.mean(),'by fold',*[round(np.mean([c for c,(v,a,b) in zip(correct,d) if v.half==z]),3) for z in (0,1)])

# Weighted within-stratum difference. Resample sheets, preserving both sides of comparisons.
def matched(records,seed=117):
    ids={};ss={}
    data=[]
    for v,key,ix,y in records:
        data.append((ss.setdefault(v.sheet,len(ss)),ids.setdefault(key,len(ids))*2+int(ix),int(y)))
    sh,k,t=np.array(data).T
    f=np.zeros((len(ss),2*len(ids)))
    u=f.copy()
    np.add.at(f,(sh,k),1);np.add.at(u,(sh,k),t)
    def calc(n,s):
        n0,n1=n[...,::2],n[...,1::2];t0,t1=s[...,::2],s[...,1::2]
        r=np.maximum(1,n0+n1)
        z=(n0*n1/r).sum(-1)
        return (n1*t0/r).sum(-1)/z,(n0*t1/r).sum(-1)/z
    n=f.sum(0);use=(n[::2]*n[1::2])>0
    a,b=calc(n,u.sum(0))
    dist=np.random.default_rng(seed).multinomial(len(ss),np.ones(len(ss))/len(ss),2000)
    x,y=calc(dist@f,dist@u)
    print('strata',use.sum(),'n',int(n.reshape(-1,2)[use].sum()),'rates & delta pp',np.round(np.array([a,b,b-a])*100,2),'CI',np.round(np.nanpercentile(100*(y-x),[2.5,97.5]),2))

def comparisons(xs):
    for j in (0,1,2):
        d=list(transitions(xs,j))
        print('word',j+1,'to next, LNR vs Y > qo given o/qo. Matching hand and next base')
        matched((v,(v.r.hand,strip(b,'q')),branch(a)=='Y',b.startswith('q')) for v,a,b in d if family(b) and branch(a) in ('LNR','Y'))
        if j==0:continue
        for name,choose in [('any',lambda b:True),('o or qo',family)]:
            print('ch vs sh > q, matching hand and predecessor minus ch/sh',name)
            matched((v,(v.r.hand,a[2:]),a.startswith('sh'),b.startswith('q')) for v,a,b in d if B(a) and choose(b))
        print('ch vs sh > qo, matching hand and BOTH stripped words')
        matched((v,(v.r.hand,a[2:],strip(b,'q')),a.startswith('sh'),b.startswith('q')) for v,a,b in d if B(a) and family(b))
    print('ch vs sh at word two > q at 3,4,5, matching hand and predecessor minus ch/sh')
    for j in (2,3,4):
        matched((v,(v.r.hand,v.t[1][2:]),v.t[1].startswith('sh'),v.t[j].startswith('q')) for v in xs if B(v.t[1]))
    print('same positions with paragraph matching instead')
    for j in (2,3,4):
        matched((v,v.pid,v.t[1].startswith('sh'),v.t[j].startswith('q')) for v in xs if B(v.t[1]))
    d=[(v,a,b,i) for i in (0,2) for v,a,b in transitions(xs,i)]
    print('interior vs second word, matching hand and exact predecessor')
    for key in ['all','LNR','Y']:
        for k in ['ch','sh','q']:
            print(key,k,end=' ')
            matched((v,(v.r.hand,a),i==0,b.startswith(k)) for v,a,b,i in d if key=='all' or branch(a)==key)
if __name__=='__main__':
    for name,xs in [('main',rows()),('joined',rows(merge=True)),('short',rows(group='short',minimum=4,clean=3))]:
        print(name)
        summary(xs)
        if name!='short':comparisons(xs)
