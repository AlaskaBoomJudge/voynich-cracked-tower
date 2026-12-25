"""Test short phase-locked cycles within runs and continuity across interruptions."""
from moves import *
from rethread import paths
from paths import draw
periods=np.arange(2,9);omega=2j*np.pi/periods
def report(result,labels,save):
    # Separate frequency and outcome tests adjusted together, one maximum per randomization.
    x=np.concatenate([a.reshape(len(a),-1) for a in result],1)
    mu=x.mean(0);sd=x.std(0);z=(x-mu)/np.maximum(1e-7,sd)
    maxes=z.max(1);s=[]
    for i,(name,period) in enumerate(labels):
        s.append([name,period,round(float(x[0,i]),4),round(float(mu[i]),4),round(float(z[0,i]),4),np.mean(x[:,i]>=x[0,i]-1e-9),np.mean(maxes>=z[0,i]-1e-9)])
    s.sort(key=lambda v:-v[4]);print('tests',len(labels),'best',*s[:3],sep='\n')
    if save:
        with (out/save).open('w',newline='') as f:
            w=csv.writer(f);w.writerow(['series','period','power','mean_null','z','p_raw','p_max']);w.writerows(s)
def local(ws,R=1999):
    rng=np.random.default_rng(991)
    labels=[];res=[];seqs=groups(ws)
    for pos,label in [(0,'first'),(-1,'last')]:
        acc=np.zeros((R+1,len(periods)),complex)
        usable=0
        for seg in seqs:
            if not 6<=len(seg)<=17:continue
            s=tuple(units(core(w.text))[pos] for w in seg)
            options=[(s[0],*p,s[-1]) for p in paths(s[1:-1])]
            if len(options)==1:continue
            # Condition on the observed first two and last two states and directed pair inventory.
            x=np.array(options);switch=(x[:,1:]!=x[:,:-1]).astype(float)
            if not np.any(np.ptp(switch,0)):continue
            usable+=1
            wave=np.exp(np.outer(np.arange(len(s)-1),omega))
            fourier=(switch-switch.mean(0))@wave
            acc[0]+=fourier[options.index(s)]
            acc[1:]+=fourier[rng.integers(len(options),size=R)]
        print('local',label,usable)
        res.append(abs(acc)**2);labels.extend([(label,k) for k in periods])
    report(res,labels,'local_periods.csv')
def build(ws):
    # Prior counts at each eligible boundary. Cross-boundary switches are not included.
    heads=np.array([units(core(w.text))[0] for w in ws])
    tails=np.array([units(core(w.text))[-1] for w in ws])
    length=np.array([len(units(core(w.text))) for w in ws])
    counts=np.stack([np.ones(len(ws),int),np.r_[0,heads[1:]!=heads[:-1]],np.r_[0,tails[1:]!=tails[:-1]]],1)
    d=defaultdict(list)
    startp=startl=0;good=False
    for i,w in enumerate(ws):
        if w.before=='break':startp=i;good=w.role=='open'
        if w.j==1:startl=i
        if w.before not in ('gap','wrap') or (w.before=='wrap' and not good):continue
        # Only the first gap on a row. Each following segment is used at most once.
        if w.before=='gap' and any(u.before=='gap' for u in ws[startl:i]):continue
        start=startl if w.before=='gap' else startp
        end=i+1
        while end<len(ws) and ws[end].before=='plain':end+=1
        if end==i+1:continue
        prior=counts[start+1:i].sum(0)+[1,0,0]
        # Progress within the new stretch, before the join of interest.
        local=counts[i+1:end]
        offset=np.cumsum(local,0)-local
        diff=np.diff(length[i:end])
        signals=np.column_stack([local[:,1:],np.sign(diff),np.abs(diff),[core(u.text)!=u.text for u in ws[i+1:end]],
                                  [small(edit(core(a.text),core(b.text))) for a,b in zip(ws[i:end-1],ws[i+1:end])]])
        key=(w.page,min(3,(end-i-1)//3))
        d[w.before].append((key,prior,offset,signals))
    return d
def cross(ws,R=999,inject=False):
    rng=np.random.default_rng(982);labels=[];res=[]
    for boundary,data in sorted(build(ws).items()):
        gs=Counter(s[0] for s in data);data=[q for q in data if gs[q[0]]>1]
        print(boundary,'segments',len(data),'joins',sum(len(q[2]) for q in data))
        g,prior,offsets,signals=zip(*data);prior=np.array(prior)
        kinds=['head','tail','growth','size','spelling','small']
        if inject:
            signals=[v.astype(float).copy() for v in signals]
            # Add independent two- and three-beat components to two real channels.
            for i,s in enumerate(signals):
                n=prior[i,0]+offsets[i][:,0]
                s[:,0]+=.20*np.cos(np.pi*n)
                s[:,1]+=.20*np.cos(2*np.pi*n/3)
        perm=draw(g,rng);reorder=np.stack([np.arange(len(data))]+[perm() for _ in range(R)])
        idx=encode(g);totals=np.bincount(idx)
        for ch,clock in enumerate(['words','head_switches','tail_switches']):
            mat=[]
            for q,v in zip(offsets,signals):
                mat.append(np.exp(np.outer(omega,q[:,ch]))@v)
            mat=np.stack(mat)
            # Subtract the stratum mean complex vector, so a fixed start/stop bias cancels.
            avg=np.zeros((len(totals),*mat.shape[1:]),complex)
            np.add.at(avg,idx,mat);mat-=avg[idx]/totals[idx,None,None]
            zs=[]
            for i,k in enumerate(periods):
                phase=np.exp(omega[i]*(prior[:,ch]%k))
                z=phase[reorder]@mat[:,i,:]
                zs.append(np.abs(z)**2)
                labels.extend([(boundary+'_'+clock+'_'+sig,k) for sig in kinds])
            res.extend(zs)
    report(res,labels,'injected.csv' if inject else 'cross_periods.csv')
if __name__=='__main__':
    local(stream());cross(stream());print('artificial signals');cross(stream(),inject=True)
