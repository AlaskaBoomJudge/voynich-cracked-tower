"""Test exactly o versus qo, always on the literal token at that position."""
from base import *
def bit(r,k=0):
    if len(r.tokens)<=k or not voynich.is_clean(r.tokens[k]):return None
    w=r.tokens[k]
    return 0 if w.startswith('o') else 1 if w.startswith('qo') else None
def allparas():
    ps=[]
    for r in corpus.primary_lines():
        if not ps or r.para_start or r.page!=ps[-1][0].page:ps.append([])
        ps[-1].append(r)
    return ps
def examples(ps,k=0,mode='next'):
    for p in ps:
        for i,r in enumerate(p):
            a=bit(r,k)
            if a is None:continue
            for j in range(i+1,len(p)):
                b=bit(p[j],k)
                if b is None:continue
                if (mode=='next' and j==i+1) or (mode=='skip' and j>i+1) or mode=='any':
                    yield p,a,b,i,j
                break
def report(label,obs):
    obs=list(obs)
    for h in ['all','1','2','3']:
        take=[(a,b) for p,a,b,i,j in obs if h=='all' or group(p)[2]==h]
        if not take:continue
        counts=Counter(take)
        n=len(take); correct=counts[0,1]+counts[1,0]
        print('%16s %3s  %3d/%3d (%5.1f%%) oo %3d, oQ %3d, Qo %3d, QQ %3d'%(label,h,correct,n,100*correct/n,*(counts[k] for k in [(0,0),(0,1),(1,0),(1,1)])))
def run():
    ps=clean_paras()
    report('main',examples(ps))
    for k in range(1,4):report('word '+str(k+1),examples(ps,k))
    report('after gaps',examples(ps,mode='skip'))
    report('short paragraphs',examples([p[1:] for p in allparas() if len(p)==3]))
    report('first to second',examples([p[:2] for p in allparas()]))
    report('across para',examples([[p[-1],q[0]] for p,q in zip(allparas(),allparas()[1:]) if p[-1].page==q[0].page]))
    for k in range(2):
        report('fold '+str(k),examples([p for p in ps if split(p)==k]))
    for k in range(2):
        report('parity '+str(k),[row for row in examples(ps) if row[3]%2==k])
    print('Hand 1, exceptions')
    for p,a,b,i,j in examples(ps):
        if group(p)[2]=='1' and a==b:print([(r.page,r.locus,r.tokens[0]) for r in [p[i],p[j]]])
    # A paired randomization test, preserving which lines are eligible and
    # the exact number of q prefixes within each paragraph.
    rng=np.random.default_rng(733)
    for subset in ['all','1','2','3']:
        sums=np.zeros((5000,2))
        for p in ps:
            if subset!='all' and group(p)[2]!=subset:continue
            ix=[i for i,r in enumerate(p) if bit(r)!=None]
            if len(ix)<2:continue
            m=np.tile([bit(p[j]) for j in ix],(len(sums),1))
            rng.permuted(m[1:],axis=1,out=m[1:])
            for j in [0,1]:
                mask=(np.diff(ix)>1)==j
                sums[:,j]+=(np.diff(m,axis=1)[:,mask]!=0).sum(axis=1)
        print(subset,'switch count [adjacent, skipped], observed',sums[0],'mean',sums[1:].mean(axis=0),'upper p',(sums>=sums[0]).mean(axis=0))
if __name__=='__main__':run()
