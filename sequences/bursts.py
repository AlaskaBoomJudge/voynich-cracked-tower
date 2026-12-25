"""Search unbroken lines for exact ABAB repetitions of a tall and a bench start."""
from tracks import *
from pulse import trails

def run(groups,draws=999,seed=451):
    rng=np.random.default_rng(seed)
    totals=np.zeros((4,draws+1,6),int)
    examples=[]
    for g in groups.values():
        seq=np.array([HEADS.index(a) for a,x in g])
        starts=[0]
        for i,((a,x),(b,y)) in enumerate(zip(g,g[1:])):
            if x.r.locus!=y.r.locus or x.i+1!=y.i:starts.append(i+1)
        starts.append(len(g))
        spans=[(i,j) for i,j in zip(starts,starts[1:]) if j-i>=4]
        if not spans:continue
        current=trails(seq,rng,draws)
        alone=np.tile(seq,(draws+1,1))
        lines=alone.copy();two=alone.copy()
        for k in (0,1):
            ix=seq//2==k
            if ix.sum():
                alone[1:,ix]=rng.permuted(alone[1:,ix],axis=1)
                two[:,ix]=trails(seq[ix],rng,draws)
        for loc,sub in groupby(range(len(g)),lambda i:g[i][1].r.locus):
            ix=list(sub);lines[1:,ix]=rng.permuted(lines[1:,ix],axis=1)
        for i,j in spans:
            for k,paths in enumerate((lines,current,alone,two)):
                t=paths[:,i:j]
                allow=t[:,:-1]//2!=t[:,1:]//2
                for length in range(3,10):
                    if j-i<length:break
                    allow=allow[:,:-1]&(t[:,length-1:]==t[:,length-3:-2])
                    if length>=4:totals[k,:,length-4]+=allow.sum(1)
                    if length>=6 and k==0:
                        for r in np.where(allow[0])[0]:
                            part=g[i+r:i+r+length]
                            examples.append((length,where(part[0][1]),' '.join(a for a,x in part),' '.join(x.w for a,x in part)))
    print('actual and simulated counts of literal windows, overlapping. Lengths 4 to 9')
    print('observed',totals[0,0])
    for j,name in enumerate(('within line','all adjacent transitions','pair slots','pair slots and pair transitions')):
        assert np.array_equal(totals[0,0],totals[j,0])
        z=totals[j]
        print(name,'mean',np.round(z[1:].mean(axis=0),3),'fraction at least as many',np.mean(z>=z[0],axis=0))
    for row in sorted(examples,reverse=True):print(*row)

if __name__=='__main__':
    for joined in (False,True):
        print('joined',joined);run(build(joined)['wide'])
    gs=build()['wide']
    for h in (0,1):
        print('half',h)
        run({k:v for k,v in gs.items() if v[0][1].half==h},draws=199)
