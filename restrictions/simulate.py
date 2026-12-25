"""Test unmodified line lab output against the new diagnostic counts. No manuscript prompt."""
from atlas import *
from bench import prepare,collect,rawreps

def ruleset():
    blocked=defaultdict(set)
    with (base/'rules.csv').open() as f:
        for v in csv.DictReader(f):
            if v['panel']=='end>start':blocked[v['test_hand']].add((v['left'],v['right']))
    return blocked
def scores(x,ix,rules):
    counts=Counter()
    for i in ix:
        a,b=x[i],x[i+1]
        e=units(a)[-1];s=units(b)[0]
        counts['rare']+=(e,s) in rules
        counts['y_a']+=e=='y' and s=='a'
        if a in ('s','l','r'):
            counts['solo']+=1;counts['solo_q']+=s=='q';counts['solo_o']+=s=='o'
            if s=='q':counts['removable']+=len(b)>1 and core(b[1:])==core(b)
        if len(units(a))>1 and e in ('l','y') and core(b).startswith('k'):
            counts[e]+=1;counts[e+'k']+=s=='k'
    return counts
def run(n=32):
    ws,edges,indices,lex=prepare();r=ruleset()
    ix={h:[i for i in edges[0] if ws[i].hand==h] for h in '123'}
    rows=[]
    def report(mode,seed,x):
        z=Counter()
        for h in '123':
            t=scores(x,ix[h],r[h]);z.update(t)
            rows.append([mode,seed,h,t])
        rows.append([mode,seed,'123',z])
    report('real',-1,[w.text for w in ws])
    for d in rawreps(n,['plain','parts','combined']):report(d['mode'],d['r'],collect(d,indices,len(ws)))
    head='rare y_a solo_q solo solo_o removable lk l yk y'.split()
    with (base/'simulation.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow(['mode','run','hand',*head,'l_rate','y_rate'])
        for m,i,h,t in rows:
            wr.writerow([m,i,h,*[t[k] for k in head],*[round(100*t[k+'k']/t[k],4) for k in 'ly']])
    for h in ['123',*'123']:
        print('Hands',h)
        for m in ['real','plain','parts','combined']:
            items=[t for u,i,k,t in rows if u==m and k==h]
            print(m,*[k+' %.1f'%np.mean([t[k] for t in items]) for k in head],
                'rates',*[round(np.mean([100*t[k+'k']/t[k] for t in items]),1) for k in 'ly'])
            if m=='parts':print('ranges',*[(k,min(q[k] for q in items),max(q[k] for q in items)) for k in ['rare','solo_q','y_a']])
if __name__=='__main__':run()
