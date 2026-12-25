"""Generate manuscript-sized samples with held-out layouts and check properties not all fitted."""
from learn import *
from twice import measure
from scaling import flag
import subprocess
def setup(tag,hand,splits,training,models,reps):
    layouts=[];pieces=[];rng=random.Random(407)
    for key,h in zip(training,splits):
        if key not in models:
            tr=list(rows(key[0],half=(None if len(key)==1 else int(key[1]))))
            models[key]=learn(tr)
        samples=list(rows(hand,half=h))
        assert not {meta[r.page]['sheet'] for r,_,_ in samples}&{meta[r.page]['sheet'] for r,_,_ in rows(key[0],half=None if len(key)==1 else int(key[1]))}
        layouts.append([item(*t) for t in samples]);pieces.append(samples)
    counts=[sum(n for row in layout for n,_ in row) for layout in layouts]
    return dict(name=tag,layouts=layouts,ids=training,count=sum(counts),perms=[[rng.sample(range(n),n) for n in counts] for _ in range(reps)]),pieces
def split_words(output,parts):
    for ts,part in zip(output,parts):
        i=0
        for r,gs,first in part:
            line=[]
            for s in gs:line.append(ts[i:i+len(s)]);i+=len(s)
            yield r,line,first
        assert i==len(ts)
def div(x,y):return round(100*x/y,4) if y else np.nan
def calc(lines):
    counts=Counter();pg=[];li=[];gs0=[]
    for j,(r,gs,first) in enumerate(lines):
        n=sum(map(len,gs));pg.extend([r.page]*n);li.extend([j]*n);gs0+=gs
        for i,s in enumerate(gs):
            for k,w in enumerate(s):
                at='in' if k else 'gap' if i else 'margin'
                if not first:
                    for mode in ('tall','right'):
                        y=flag(w,mode)
                        if y>=0:counts[mode,at,y]+=1
                if k:
                    a=s[k-1]
                    if a!='y' and a.endswith(('y','r','s')) and w.startswith(('a','da')):
                        counts['d',a.endswith('y')==w.startswith('da')]+=1
                else:counts['first',at]+=1
                if k==len(s)-1:
                    counts['mg','stop' if i<len(gs)-1 else 'end',w.endswith(('m','g'))]+=1
                else:counts['mg','in',w.endswith(('m','g'))]+=1
    ts=flat(gs0);cs=list(map(core,ts))
    n,e,grp=index_layout(gs0)
    x=encode(cs);freq=Counter(ts);lt=(n,e,grp,np.array(li),encode(pg),ts)
    direct=measure(x,lt)[0]
    def ratio(key):return div(counts[(*key,1)],counts[(*key,0)]+counts[(*key,1)])
    return dict(tokens=n,types=len(freq),cores=len(set(cs)),singletons=sum(t==1 for t in freq.values()),
                repeat=div(sum(encode(ts)[e]==encode(ts)[e+1]),len(e)),core_repeat=div(sum(x[e]==x[e+1]),len(e)),
                same_order=direct[2],pairs=direct[1],d_match=ratio(('d',)),
                bare_in=ratio(('tall','in')),bare_gap=ratio(('tall','gap')),prefix_in=ratio(('right','in')),prefix_gap=ratio(('right','gap')),
                mg_end=ratio(('mg','end')),mg_inside=ratio(('mg','in')),mg_stop=ratio(('mg','stop')))
def main(reps=8):
    models={};cases=[];tables={};records0=[]
    for tag,h,s,tr in [('1to2','2',[None],['1']),('2to1','1',[None],['2']),('1split','1',[0,1],['11','10']),('2split','2',[0,1],['21','20'])]:
        case,parts=setup(tag,h,s,tr,models,reps)
        tables[tag]=parts;cases.append(case)
        records0.append(dict(test=tag,mode='actual',sample=0,**calc(sum(parts,[]))))
    latin=source('Pliny');expected=''.join(''.join(t[2]) for t in cue_text(latin))
    assert len(expected)>=3*reps*max(t['count'] for t in cases)
    payload=json.dumps(dict(styles=models,tests=cases,reps=reps,latin=latin,expected=expected))
    proc=subprocess.run(['node',str(base/'batch.cjs')],input=payload,stdout=subprocess.PIPE,text=True,encoding='utf8',check=True)
    samples=[]
    for raw in proc.stdout.splitlines():
        tag,method,k,outputs=json.loads(raw)
        result=list(split_words(outputs,tables[tag]))
        records0.append(dict(test=tag,mode=method,sample=k,**calc(result)))
        if k==0 and tag in ('1to2','2to1'):
            samples.append(tag+' / '+method+'\n'+'\n'.join(' | '.join(' '.join(t) for t in g) for _,g,_ in result[:7]))
    (base/'samples.txt').write_text('Synthetic EVA. Vertical bars mark supplied interruptions.\n\n'+'\n\n'.join(samples)+'\n')
    assert len(records0)==len(cases)*(1+9*reps)
    with (base/'benchmark.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(records0[0]));w.writeheader();w.writerows(records0)
    print('Manual + probabilistic spelling. Checked inverse for 175 cues in all training profiles and every sound sample.')
    print('matched Pliny cues in JS and Python',len(expected)//3)
    print('samples per condition',reps,'layouts',len(cases))
    keys=list(records0[0])[4:];print('median',*keys)
    for tag in tables:
        for name in ('actual','source','manual','sound','interval','mixed','free','echo','vowels','scrambled'):
            a=[row for row in records0 if row['test']==tag and row['mode']==name]
            print(tag,name,*['%.2f'%np.median([t[key] for t in a]) for key in keys])
if __name__=='__main__':main()
