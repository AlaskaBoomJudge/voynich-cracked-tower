"""Run the offline generator without any held-out words and compare synthetic and real passages."""
from engine import *
from moves import encode
import subprocess
from itertools import combinations
from functools import lru_cache
from statistics import mean
def prepare():
    ws=corpus()
    seg=encode([w.segment for w in ws])
    edges=[np.flatnonzero(seg[:-k]==seg[k:]) for k in range(1,7)]
    jobs=json.loads((ROOT/'jobs.json').read_text())
    indices={k:np.array([i for i,w in enumerate(ws) if w.hand+str(w.half)==k]) for k in jobs}
    for k,ix in indices.items():
        assert [ws[j].role for j in ix]==sum(jobs[k]['layout'],[])
    lex={k:set(x[0] for x in q['model']['forms']) for k,q in jobs.items()}
    return ws,edges,indices,lex
def collect(d,indices,n):
    x=[None]*n
    for key,ix in indices.items():
        ts=d['lines'][key];assert len(ts)==len(ix)
        for i,t in zip(ix,ts):x[i]=t
    return x
def rawreps(count,modes):
    proc=subprocess.Popen(['node','batch.cjs','jobs.json',str(count),','.join(modes)],cwd=ROOT,stdout=subprocess.PIPE,text=True)
    for line in proc.stdout:yield json.loads(line)
    assert proc.wait()==0
def compute(ws,edges,indices,lex,x,paths=True):
    p,t,u,v,y,z=edges
    cores=[core(w) for w in x]
    sp=[split(w) for w in cores]
    h,r,c=[encode(q) for q in zip(*sp)]
    non=np.array([bool(v[1]) for v in sp])
    same=np.zeros(len(x),bool);same[p]=non[p]&(r[p]==r[p+1])
    change=np.zeros(len(x),bool);change[p]=h[p]!=h[p+1]
    count=Counter()
    count['same_core']=(c[p]==c[p+1]).sum()
    count['same_raw']=sum(x[i]==x[i+1] for i in p)
    count['adjacent_heads']=(~change[p]).sum()
    count['remainder_pair']=same.sum()
    count['changed_head']=(same&change).sum()
    count['triple']=(same[t]&same[t+1]).sum()
    count['triple_pct']=100*count['triple']/max(1,same[t].sum())
    count['four']=(same[u]&same[u+1]&same[u+2]).sum()
    count['six']=(same[z]&same[z+1]&same[z+2]&same[z+3]&same[z+4]).sum()
    count['head_ABA']=((h[t]==h[t+2])&change[t]).sum()
    count['repeat_two_back']=((c[t]==c[t+2])&(c[t]!=c[t+1])).sum()
    count['remainder_two_back']=((r[t]==r[t+2])&~same[t]&non[t]).sum()
    count['head_ABAB']=((h[u]==h[u+2])&(h[u+1]==h[u+3])&change[u]).sum()
    count['long_remainder']=((r[v]==r[v+4])&non[v]).sum()
    count['long_head']=(h[v]==h[v+4]).sum()
    count['core_types']=len(set(cores));count['literal_types']=len(set(x))
    count['unseen']=sum(cores[i] not in lex[k] for k in indices for i in indices[k])
    count['new_types']=sum(len(set(cores[i] for i in indices[k])-lex[k]) for k in indices)
    count['modified']=sum(w!=s for w,s in zip(x,cores))
    count['raw_size']=mean(map(len,x))
    a=[i for i in p if x[i]!='y' and x[i][-1] in 'yrs' and x[i+1].startswith(('a','da'))]
    count['d_contact_pct']=100*sum(x[i].endswith('y')==x[i+1].startswith('da') for i in a)/max(1,len(a))
    gap=[i for i,w in enumerate(ws) if w.before=='gap' and sp[i][0] in ('k','t','p','f')]
    count['pref_gap_pct']=100*sum(x[i][0] in 'qoy' for i in gap)/max(1,len(gap))
    if paths:
        records=defaultdict(set);es=[None]*len(ws)
        for i in p.tolist():
            e=edit(cores[i],cores[i+1])
            if e.side in 'LRI':es[i]=e
        for i in t.tolist():
            if es[i] and es[i+1]:records[es[i],es[i+1]].add(cores[i])
        count['two_templates']=sum(len(s)>1 for s in records.values())
        for k in ('11','20','31'):
            ix=indices[k]
            count['fold'+k+'_changed']=(same[ix]&change[ix]).sum()
    return count
def report(results,tags):
    fields=list(results[0][2])
    with (ROOT/'simulation.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow(['name','draw',*fields])
        for name,r,z in results:wr.writerow([name,r,*[z[k] for k in fields]])
    print('metric observed',*tags)
    for key in fields:
        vals=[]
        for name in tags:
            y=[z[key] for tag,_,z in results if tag==name]
            vals.append('%.2f [%.2f,%.2f]'%(np.mean(y),*np.percentile(y,[5,95])))
        print(key,round(float(results[0][2][key]),3),*vals)
def run(n=32):
    ws,edges,indices,lex=prepare()
    tags=list(MODES)
    actual=[w.text for w in ws]
    results=[('real',0,compute(ws,edges,indices,lex,actual))]
    with (ROOT/'sample_lines.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow(['start','hand','half','sample','raw','reduced'])
        for d in rawreps(n,tags):
            x=collect(d,indices,len(ws))
            if d['r']==0:
                j=0
                for row in groups(ws,'line'):
                    ts=x[j:j+len(row)];j+=len(row)
                    def show(t,fn):return ' '.join(('| ' if w.before=='gap' else '')+fn(s) for w,s in zip(row,t))
                    wr.writerow([row[0].where(),row[0].hand,row[0].half,d['mode'],show(ts,str),show(ts,core)])
            results.append((d['mode'],d['r'],compute(ws,edges,indices,lex,x)))
            if d['mode']==tags[-1] and d['r']%5==0:print('draw',d['r'],flush=True)
    assert len(results)==1+n*len(tags)
    report(results,tags)
if __name__=='__main__':run()
