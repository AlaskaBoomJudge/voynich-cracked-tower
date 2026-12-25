"""Where in a pair of lines is the one-edit excess? Compare both reading directions."""
from base import *
def profiles(ps, trim=True, nperm=999):
    # Row = upper line, column = lower; all ordered line pairs per paragraph.
    # 3x3 zones, signed ordinal offsets, gap to break, and types of change.
    rng=np.random.default_rng(1761)
    sums=np.zeros((nperm+1,3,48))
    for p in ps:
        n=len(p)
        t=np.zeros((n,n,3,48),int)
        for i,u in enumerate(p):
            for j,v in enumerate(p):
                if j==i:continue
                a,b=u.tokens,v.tokens
                for x,w in enumerate(a):
                    if trim and (x==0 or x==len(a)-1):continue
                    for y,z in enumerate(b):
                        if trim and (y==0 or y==len(b)-1):continue
                        f=(x+.5)/len(a)
                        g=(y+.5)/len(b)
                        indexes=[int(f*3)*3+int(g*3), 9+max(-6,min(6,y-x))+6,
                            22+min(10,(len(a)-1-x+y)//2),33+min(10,(len(b)-1-y+x)//2),
                            44+int(f>=.5)*2+int(g>=.5)]
                        t[i,j,0,indexes]+=1
                        if w==z:t[i,j,1,indexes]+=1
                        elif within_one_edit(w,z):t[i,j,2,indexes]+=1
        indices=np.tile(np.arange(n),(nperm+1,1))
        rng.permuted(indices[1:],axis=1,out=indices[1:])
        sums+=t[indices[:,:-1],indices[:,1:]].sum(axis=1)
    return sums
def report(sums):
    x=sums[:,1:]/np.maximum(1,sums[:,0:1])
    z=(x[0]-x[1:].mean(axis=0))/np.maximum(1e-8,x[1:].std(axis=0))
    for name,l,h in [('thirds',0,9),('offset',9,22),('forward',22,33),('backward',33,44),('halves',44,48)]:
        print(name)
        for i in range(l,h):
            print(i-l, '%6d'%sums[0,0,i],*['%5.2f/%5.2f z%5.1f'%(100*x[0,k,i],100*x[1:,k,i].mean(),z[k,i]) for k in [0,1]])
    for f,b in [([46],[45]),([22,23,24],[33,34,35]),([6],[2])]:
        delta=x[:,:,f].mean(axis=2)-x[:,:,b].mean(axis=2)
        print(f,b,delta[0],(delta[0]-delta[1:].mean(axis=0))/delta[1:].std(axis=0))
if __name__=='__main__':
    report(profiles(paras))
