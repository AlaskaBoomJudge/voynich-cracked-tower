"""Same-word head and ending independence and lag controls on the 48 common forms."""
from tracks import *
def mi(rows):
    # rows contains a table per trial
    n=rows.sum(axis=(1,2),keepdims=True)
    e=rows.sum(1,keepdims=True)*rows.sum(2,keepdims=True)/n
    with np.errstate(divide='ignore',invalid='ignore'):
        return np.where(rows>0,rows/n*np.log2(rows/e),0).sum((1,2))
def check(groups,reps=499,seed=311):
    rng=np.random.default_rng(seed)
    events=[(pid,x) for pid,g in groups.items() for h,x in g]
    head=np.array([HEADS.index(parse(x.w)[1]) for pid,x in events])
    tail=np.array([ENDS.index(parse(x.w)[2]) for pid,x in events])
    print('n',len(head),'r and s: head and ending dependence')
    for mode in ('paragraph','paragraph and slot','same line'):
        blocks=defaultdict(list)
        for i,(pid,x) in enumerate(events):
            key={'paragraph':pid,'paragraph and slot':(pid,x.pos),'same line':(pid,x.r.locus)}[mode]
            blocks[key].append(i)
        t=np.tile(tail,(reps+1,1))
        for ix in blocks.values():
            if len(ix)>1:t[1:,ix]=rng.permuted(t[1:,ix],axis=1)
        pairs=t+head[None,:]*12
        tables=np.stack([np.bincount(v,minlength=48).reshape(4,12) for v in pairs])
        scores=mi(tables)
        print(mode,'mutual information bits: real %.4f shuffle mean %.4f 95%% %.4f %.4f'%(scores[0],scores[1:].mean(),*np.percentile(scores[1:],[2.5,97.5])))
    for h in (0,1,'all'):
        t=np.array([x.half==h or h=='all' for pid,x in events])
        print(h,'ending KT / all',[(s,int(sum((head<2)&(tail==i)&t)),int(sum((tail==i)&t))) for i,s in enumerate(ENDS)])
def contrast(groups):
    print('interleaved family. Ordered eligible starts, previous two from different groups, outer starts from same group')
    for fam in (HEADS[:2],HEADS[2:]):
        c=Counter()
        for g in groups.values():
            for (a,x),(b,y),(z,w) in zip(g,g[1:],g[2:]):
                if a in fam and z in fam and b not in fam:c[a,z]+=1
        print(fam,c)
def gesture(groups):
    print('when the last literal glyph from the family disagrees with the last eligible start in the line')
    for pair in (HEADS[:2],HEADS[2:]):
        c=Counter()
        for g in groups.values():
            z=[(a,x) for a,x in g if a in pair]
            for (a,x),(b,y) in zip(z,z[1:]):
                if x.r.locus!=y.r.locus:continue
                mid=[u for w in x.tokens[x.i:y.i] if ok(w) for u in units(w) if u in pair]
                if mid and mid[-1]!=a:c[a,b]+=1
        print(pair,'last start correct, last glyph correct, majority',sum(v for (a,b),v in c.items() if a==b),sum(v for (a,b),v in c.items() if a!=b),max(sum(v for (a,b),v in c.items() if b==k) for k in pair),c)
if __name__=='__main__':
    for merge in (False,True):
        print('joined',merge)
        s=build(merge)
        check(s['head']);contrast(s['wide']);gesture(s['wide'])
