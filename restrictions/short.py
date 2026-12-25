"""A small optional surface adjustment for the existing line lab. Original model stays untouched."""
from atlas import *
from simulate import scores,ruleset
from bench import collect,prepare,rawreps
import random
def rates(ws,h):
    # Pool the four other hands. Keep a positive rate even after observing zero.
    n=Counter();q=Counter()
    for a,b in zip(ws,ws[1:]):
        if a.hand==h or b.before!='plain' or a.text[-1] not in 'slr':continue
        k=len(units(a.text));n[k]+=1;q[k]+=b.text.startswith('q')
    p=(sum(q.values())+.5)/(sum(n.values())+1)
    return {k:min(1.,(q[k]+.5)/(n[k]+1)/p) for k in (1,2)}
def switches(x,edges):
    return [i+1 for i in edges if x[i][-1] in 'slr' and x[i+1].startswith('qo') and core(x[i+1])==core(x[i+1][1:])]
def adjust(x,ix,retention,seed):
    rng=random.Random(seed)
    y=list(x);ix2=switches(x,ix);count=0
    for j in ix2:
        k=len(units(y[j-1]))
        if k<=2 and rng.random()>retention[k]:
            y[j]=y[j][1:];count+=1
    z=list(x)
    for j in random.Random(seed+1000).sample(ix2,count):z[j]=z[j][1:]
    assert all(core(x[j])==core(y[j])==core(z[j]) for j in ix2)
    return y,z
def evaluate(x,edges,rules):
    s=scores(x,edges,rules)
    v=Counter()
    for i in edges:
        a,b=x[i],x[i+1];q=b.startswith('q')
        v['q']+=q
        if a[-1] in 'slr':
            k=min(4,len(units(a)))
            v['n'+str(k)]+=1;v['q'+str(k)]+=q
    v['rare']=s['rare'];return v
def run():
    ws,e,ids,_=prepare();rules=ruleset()
    ix={h:[i for i in e[0] if ws[i].hand==h] for h in '123'}
    retention={h:rates(stream(),h) for h in ix}
    print('retention',retention)
    out=[]
    def record(x,r):
        allhands=defaultdict(Counter)
        for h in ix:
            samples={'real':x} if r<0 else dict(zip(['parts','length','random'],[x,*adjust(x,ix[h],retention[h],7592+10*r+int(h))]))
            for label,y in samples.items():
                v=evaluate(y,ix[h],rules[h]);out.append([label,r,h,v]);allhands[label].update(v)
        for label,v in allhands.items():out.append([label,r,'123',v])
    record([w.text for w in ws],-1)
    for d in rawreps(32,['parts']):record(collect(d,ids,len(ws)),d['r'])
    head='rare q q1 n1 q2 n2 q3 n3 q4 n4'.split()
    with (base/'short.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow(['condition','run','hand',*head])
        for label,r,h,v in out:wr.writerow([label,r,h,*[v[k] for k in head]])
    for h in ('123',*'123'):
        for name in ('real','parts','length','random'):
            rows=[v for label,r,k,v in out if k==h and label==name]
            print(h,name,*[z+' %.2f'%np.mean([v[z] for v in rows]) for z in head],'q1 range',min(v['q1'] for v in rows),max(v['q1'] for v in rows))
if __name__=='__main__':run()
