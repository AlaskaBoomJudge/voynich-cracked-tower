"""Check the strongest observed absences. Recompute the denominator when spacing changes."""
from atlas import *
from moves import rawbody,segments,loc,records,ok
from scipy.stats import hypergeom
chars='slr'
def case(a):return a in set(chars)
def assess(pairs,ctrl):
    bins=defaultdict(list)
    for a,b in pairs:
        x,y=a.text,b.text
        if x[-1] not in chars:continue
        if ctrl.startswith('o') and not y.startswith(('o','qo')):continue
        g={'same end':(a.hand,x[-1]),'page':(a.page,x[-1]),'page role':(a.page,b.role,x[-1]),
        'page roles':(a.page,a.role,b.role,x[-1]),'same line':(a.line,x[-1]),
        'o choice':(a.page,x[-1]),'o exact':(a.hand,x[-1],y.removeprefix('q')),
        'o exact page':(a.page,x[-1],y.removeprefix('q'))}[ctrl]
        bins[g].append((case(x),y.startswith('q')))
    eligible=0;observed=0;available=0;mean=0;no=0;comparisons=0;z=[1.]
    for k,obs in bins.items():
        n=len(obs);a=sum(x for x,y in obs);b=sum(y for x,y in obs)
        if not a:continue
        eligible+=a;mean+=a*b/n;observed+=sum(x and y for x,y in obs)
        if a<n and b and b<n:
            available+=a;comparisons+=1
        if b:z=np.convolve(z,hypergeom.pmf(np.arange(min(a,b)+1),n,b,a))
    return [eligible,observed,available,comparisons,round(mean,4),round(float(np.sum(z[:observed+1])),14)]
def run(c='ZL',j=False):
    ws=stream(c,j);pairs=[(a,b) for a,b in zip(ws,ws[1:]) if b.before=='plain']
    print(c,j)
    for h in ['all',*'12345']:
        data=pairs if h=='all' else [(a,b) for a,b in pairs if a.hand==h]
        for mode in ['page role'] if h!='all' else ['same end','page','page role','page roles','same line','o choice','o exact','o exact page']:
            print(h,mode,*assess(data,mode))
    for x in chars:
        data=[(a,b) for a,b in pairs if a.text.endswith(x)]
        print(x,assess(data,'page role'))
    for boundary in ('plain','gap','wrap'):
        z=[(a,b) for a,b in zip(ws,ws[1:]) if b.before==boundary and case(a.text)]
        print(boundary,'q',sum(b.text.startswith('q') for a,b in z),'/',len(z),'o',sum(b.text.startswith('o') for a,b in z))
    if c=='ZL' and not j:
        with (base/'isolated.csv').open('w',newline='') as f:
            wr=csv.writer(f);wr.writerow('where hand half before left crossing right following'.split())
            for i,(a,b) in enumerate(zip(ws,ws[1:])):
                if b.before=='break' or not case(a.text):continue
                wr.writerow([a.where(),a.hand,a.half,ws[i-1].text if a.before=='plain' else '',a.text,b.before,b.text,ws[i+2].text if i+2<len(ws) and ws[i+2].before=='plain' else ''])
def audit():
    with (base/'outside.csv').open('w',newline='') as f:
        rows=csv.writer(f);rows.writerow(['reading','joined','scan','row','type','hand','left','right','transcribed'])
        for c in ('ZL','IT','RF'):
            raw=rawbody(c);meta={loc(r):r for r in records(c)}
            for j in (False,True):
                report=Counter()
                for k,v in raw.items():
                    if k not in meta:continue
                    w=meta[k]
                    typ='P' if w.kind=='P' and w.subkind in ('0','1') else 'other'
                    for seq in segments(v,j):
                        for a,b in zip(seq,seq[1:]):
                            if case(a) and ok(b):
                                report[typ,'all']+=1
                                if b.startswith('q'):
                                    report[typ,'hit']+=1
                                    rows.writerow([c,j,*k,w.kind+w.subkind,w.hand,a,b,v])
                print('expanded',c,j,report)
if __name__=='__main__':
    for cd,j in [('ZL',False),('ZL',True),('IT',False),('IT',True),('RF',False),('RF',True)]:run(cd,j)
    audit()
