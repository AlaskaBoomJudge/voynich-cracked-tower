"""Train on the interrupted contacts themselves. Test genuine vs crossed pairs on other sheets."""
from rejoin import *
from orient import fit,test,sign
from distance import compare
def components(w,d):
    u=units(w)
    return (end(w) if d else start(w),u[-2:] if d else u[:2],start(w) if d else end(w),min(7,len(u)),parse(w)[1],coarse(w,4))
def interaction(a,b,mode):
    f,g=components(a,1),components(b,0)
    return Counter((j,i,f[j],g[i]) for j,i in ([(0,0)] if mode=='edge' else [(0,0),(0,1),(1,0),(1,1),(2,0),(0,2),(2,2),(3,3),(4,4),(5,5)]))
def contrast(a,b,c,d,mode):
    x=interaction(a,b,mode);x.update(interaction(c,d,mode))
    x.subtract(interaction(a,d,mode));x.subtract(interaction(c,b,mode))
    return x
def gen(code='ZL',join=False):
    for group in runs(code,join):
        for t,v in zip(group,group[1:]):
            r,L,R,*_=t;s,M,N,*_=v
            if min(map(len,[L,R,M,N]))<2:continue
            yield r.page,[(L[-2],L[-1],M[-2],M[-1]),(L[-1],R[0],M[-1],N[0]),(R[0],R[1],N[0],N[1])]
def table(values,idx):
    d=defaultdict(lambda:np.zeros(2))
    for p,vs in values:
        value=vs[idx] if isinstance(idx,int) else .5*(vs[0]+vs[2])-vs[1]
        d[meta[p]['sheet']]+=[1,value]
    return d
def report(title,vals):
    print(title,'left, contact, right and mean flanks minus contact')
    print(*[compare(table(vals,j)) for j in [0,1,2,'delta']])
def run(code='ZL',join=False):
    entries=list(gen(code,join));print(code,join,'pairs',len(entries))
    key,W=matrices(list(edges(code,join)))
    def ordinary(p,a,b,c,d):
        def m(u,v):return W[fold[p],key[end(u)],key[start(v)]]
        return rank(m(a,b)+m(c,d)-m(a,d)-m(c,b))
    report('ordinary table',[(p,[ordinary(p,*t) for t in g]) for p,g in entries])
    for mode in ['edge','extended']:
        data=[(p,[contrast(*t,mode) for t in g]) for p,g in entries]
        V=[];e=entries[0][1][1]
        # Swapping two right fragments must simply reverse the signed design.
        x=contrast(*e,mode);x.update(contrast(e[0],e[3],e[2],e[1],mode));assert not any(x.values())
        for h in (0,1):
            coefs=[fit([g[i] for p,g in data if fold[p]!=h]) for i in range(3)]
            V.extend((p,[rank(test(x,w)) for x,w in zip(g,coefs)]) for p,g in data if fold[p]==h)
        report(mode,V)
if __name__=='__main__':
    for code in sources:run(code)
    run(join=True)
