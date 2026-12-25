"""Compare lag matches to conditional shuffles preserving each paragraph's
start, end, last exits and exact counts of every directed adjacent pair.
"""
from tracks import *

def trails(seq0,rng,reps):
    # Row 0 regenerates the real sequence. Last edges out of all nonfinal
    # vertices form a tree pointing at the final vertex. Keeping that tree
    # intact guarantees that random outgoing queues give a complete trail.
    s=np.asarray(seq0,dtype=np.int16);m=int(max(s))+1
    paths=np.full((reps+1,len(s)),s[0],dtype=np.int16)
    stack=np.empty_like(paths)
    offsets=np.empty(m,dtype=int);t=0
    for a in range(m):
        block=s[1:][s[:-1]==a]
        n=len(block);offsets[a]=t
        stack[:,t:t+n]=block
        movable=n if s[-1]==a else max(0,n-1)
        if movable>1:
            view=stack[1:,t:t+movable]
            rng.permuted(view,axis=1,out=view)
        t+=n
    ix=np.arange(reps+1)
    cur=np.tile(offsets,(reps+1,1))
    for j in range(1,len(s)):
        prev=paths[:,j-1]
        paths[:,j]=stack[ix,cur[ix,prev]]
        cur[ix,prev]+=1
    assert np.array_equal(paths[0],s) and (paths[:,-1]==s[-1]).all()
    return paths

def stats(series,rng,reps,L=16):
    counts=np.zeros(L+1,int);eq=np.zeros((reps+1,L+1),int)
    for s0 in series:
        if len(s0)<4:continue
        labels={a:i for i,a in enumerate(dict.fromkeys(s0))}
        s=[labels[a] for a in s0];n=len(s)
        t=trails(s,rng,reps)
        for lag in range(2,min(n,L+1)):
            eq[:,lag]+=(t[:,lag:]==t[:,:-lag]).sum(1)
            counts[lag]+=n-lag
    return eq[:,2:],counts[2:]

def score(eq,n):
    # Symmetric standardization. Ignore almost fixed tests.
    avg=eq.mean(0);sd=eq.std(0)
    z=np.divide(eq-avg,sd,out=np.zeros_like(eq,dtype=float),where=(sd>=1.5)&(n>=150))
    return z
def run(streams,wr,reps=499,seed=425):
    rng=np.random.default_rng(seed)
    allz=[];cols=[]
    # Lag in respective events. For length/terminal the event is every readable word.
    for key in ('head','ending','class','wide','prefix','tall','kt','bench','q','d','terminal','length'):
        values=[stats(seq(streams[key],h),rng,reps) for h in (0,1)]
        eq=values[0][0]+values[1][0];n=values[0][1]+values[1][1]
        z=score(eq,n);hs=[score(a,b) for a,b in values]
        assert (n>0).all()
        for j,lag in enumerate(range(2,17)):
            cols.append([key,lag,n[j],round(100*eq[0,j]/n[j],3),round(100*eq[1:,j].mean()/n[j],3),
                         round(z[0,j],3),*[round(x[0,j],3) for x in hs]])
            allz.append(z[:,j])
        print(key,'largest lag deviation',np.argmax(abs(z[0]))+2,round(z[0,np.argmax(abs(z[0]))],2),
              'pooled z by lag',z[0].round(1))
    mx=np.max(np.abs(np.array(allz)),axis=0)
    print('global observed max, null 95th, adjusted tail probability',np.round([mx[0],np.percentile(mx[1:],95),np.mean(mx>=mx[0])],4))
    for col,z in zip(cols,allz):wr.writerow(col+[np.mean(mx>=abs(z[0]))])
    print('strongest positive deviations')
    for line in sorted(cols,key=lambda x:-x[5])[:5]:print(*line)
    # Positive control on the same eligible layout. Replace a fraction of
    # events with a four-symbol sequence repeated at a random paragraph phase.
    seq0=seq(streams['head']);synth=[]
    for s in seq0:
        phase=rng.integers(0,4)
        synth.append([HEADS[(j+phase)%4] if rng.random()<.30 else a for j,a in enumerate(s)])
    eq,n=stats(synth,rng,reps)
    print('synthetic period 4, 30% forced: z by lag',np.round(score(eq,n)[0],2))
if __name__=='__main__':
    with (folder/'pulse.csv').open('w',encoding='utf8',newline='') as f:
        wr=csv.writer(f);wr.writerow(['stream','lag','pairs','same_percent','conditional_shuffle_percent','z','z_half0','z_half1','absolute_max_adjusted_p'])
        run(build(),wr)
