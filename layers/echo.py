"""Test for vertical recurrence of the remainder, controlling word collapse."""
from peel import *
def run(merge=False):
    rng=np.random.default_rng(961)
    N=4999
    n=0
    stats=np.zeros((N+1,len(policies),3),np.int32)
    for p in ps:
        s=[token(r,0,merge) for r in p]
        if any(not w for w in s):continue
        n+=len(s)-1
        # Same ordering within a draw for all candidate ways to normalize.
        order=np.tile(np.arange(len(p)),(N+1,1))
        rng.permuted(order[1:],axis=1,out=order[1:])
        table=np.zeros((len(p),len(p),len(policies),3),np.int32)
        for k,policy in enumerate(policies):
            z=[strip(w,policy) for w in s]
            for i,u in enumerate(z):
                for j,v in enumerate(z[:i]):
                    if u and v:
                        table[i,j,k]=table[j,i,k]=[u==v, u!=v and within_one_edit(u,v),u==v and s[i]!=s[j]]
        stats+=table[order[:,:-1],order[:,1:]].sum(axis=1,dtype=np.int32)
    print('merged',merge,n,'pairs; exact / one edit / exact after distinct original words')
    for k,key in enumerate(policies):
        a=stats[:,k,:]
        print(key,a[0],a[1:].mean(axis=0).round(2),(a>=a[0]).mean(axis=0))
def fixed_flags():
    rng=np.random.default_rng(71)
    for key in ('q','four'):
        out=np.zeros(5000)
        for p in ps:
            s=[token(r) for r in p]
            if not all(s):continue
            z=[strip(w,key) for w in s]
            groups=defaultdict(list)
            for i,(w,v) in enumerate(zip(s,z)):
                groups[w[:len(w)-len(v)],units(v)[0]].append(i)
            seq=np.tile([z.index(v) for v in z],(5000,1))
            for ix in groups.values():
                if len(ix)>1:seq[1:,ix]=rng.permuted(seq[1:,ix],axis=1)
            out+=(seq[:,1:]==seq[:,:-1]).sum(axis=1)
        print('prefix and first residual unit fixed',key,out[0],out[1:].mean(),(out>=out[0]).mean())
if __name__=='__main__':run();run(True);fixed_flags()
