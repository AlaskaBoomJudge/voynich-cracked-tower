"""Which of two row continuations belongs after a drawing? Match against the next row."""
from multiple import *
from breaks import edges,matrices
sys.path.insert(0,str(out.parent/'neighbors'))
from room import sizes
from restore import coarse
from dataclasses import replace
def runs(code='ZL',join=False):
    raw=rawbody(code)
    for p in paragraphs(records(code)):
        run=[]
        for i,r in enumerate(p):
            g=segments(raw[loc(r)],join)
            if len(g)==2 and all(g) and all(ok(w) for s in g for w in s):
                run.append((r,*g,i==0,i==len(p)-1))
            else:
                if len(run)>=2:yield run
                run=[]
        if len(run)>=2:yield run
@lru_cache(None)
def peel(w):
    t=norm(w)
    if t.startswith(('dch','dsh','sch','ssh','ych','ysh')):t=t[1:]
    if t.endswith(('ly','ry','sy')):t=t[:-1]
    return t or w
def dictionary(code,join):
    ps=paragraphs(records(code))
    return [Counter(w for p in ps for r in p if fold[r.page]!=h for w in r.words(not join) if ok(w)) for h in (0,1)]
def learned(code,join):
    es=list(edges(code,join))
    def train(f):
        key,M=matrices([replace(e,a=f(e.a),b=f(e.b)) for e in es])
        return lambda h,x,y:M[h,key[end(f(x))],key[start(f(y))]]
    return [train(f) for f in (str,norm,peel)]
def dot(u,v):
    return sum(n*v[k] for k,n in u.items())/(sum(u.values())*sum(v.values()))
@lru_cache(None)
def contents(t):
    return [Counter(z for w in t for z in f(w)) for f in (lambda w:[w],lambda w:[coarse(w,4)],lambda w:[end(w)],lambda w:[parse(w)[1]],units,lambda w:list(zip(units('!'+w),units(w+'!'))))]
def values(h,L,R,sc,vocab):
    u=L[-1];v=R[0];a=sizes(L)[1];b=sizes(R)[1]
    results={'width':-a*b,'word_count':-len(L)*len(R),'contact':sc[0](h,u,v),'norm':sc[1](h,u,v),'peel':sc[2](h,u,v),
       'fusion':int(vocab[h][u+v]>0),'same_ends':int(end(u)==end(v)),'same_heads':int(parse(u)[1]==parse(v)[1])}
    for i,x in enumerate(('words','coarse','tails','heads','glyphs','bigrams')):
        results[x]=dot(contents(tuple(L))[i],contents(tuple(R))[i])
    # Falsification comparisons one space before and after the same gaps.
    if len(L)>1:results['before']=sc[0](h,L[-2],v)
    if len(R)>1:results['after']=sc[0](h,u,R[1])
    return results
def rank(scores):
    return .5+.5*np.sign(scores) if abs(scores)>1e-9 else .5
def rowdiff(i,j,sc,vocab):
    r,L,R,first,last=i;t,M,N,first2,last2=j;h=fold[r.page]
    assert r.page==t.page
    ss=[values(h,a,b,sc,vocab) for a,b in [(L,R),(M,N),(L,N),(M,R)]]
    delta={k:ss[0][k]+ss[1][k]-ss[2][k]-ss[3][k] for k in sorted(set.intersection(*(set(s) for s in ss)))}
    for name,x,y,u,v in [('left_inside',L,M,-2,-1),('right_inside',R,N,0,1)]:
        if min(len(x),len(y))>1:
            delta[name]=sc[0](h,x[u],x[v])+sc[0](h,y[u],y[v])-sc[0](h,x[u],y[v])-sc[0](h,y[u],x[v])
    return delta
def report(rows,title,keys=None):
    print(title,'comparisons',len(rows),'win/tie/loss, match rate, sheet bootstrap 95%, mean contrast')
    for k in keys or sorted({k for _,_,ds in rows for k in ds}):
        groups=defaultdict(list);delta=[]
        for i,j,ds in rows:
            if k not in ds:continue
            d=ds[k];groups[meta[i[0].page]['sheet']].append(rank(d));delta.append(d)
        g=np.array([[len(t),sum(t)] for t in groups.values()])
        draws=g[np.random.default_rng(887).integers(0,len(g),(6000,len(g)))].sum(1)
        ci=np.quantile(draws[:,1]/draws[:,0],[.025,.975])
        freq=Counter(map(rank,delta))
        print(' %-13s %4d %4d %4d %.4f [%.4f %.4f] %+.5f'%(k,freq[1],freq[.5],freq[0],g[:,1].sum()/g[:,0].sum(),*ci,np.mean(delta)))
def main(code='ZL',join=False,save=False):
    sc=learned(code,join);vocab=dictionary(code,join)
    groups=list(runs(code,join))
    rows=[(i,j,rowdiff(i,j,sc,vocab)) for group in groups for i,j in zip(group,group[1:])]
    print(code,join,'runs',len(groups),'lines',sum(map(len,groups)),'pages',len({i[0].page for i,j,d in rows}))
    keys=['width','contact','norm','peel','fusion','words','coarse','glyphs','bigrams','left_inside','right_inside']
    report(rows,'all',None if save else keys)
    if save:
        report([v for v in rows if not v[0][3] and not v[1][4]],'neither first nor last',keys)
        report([(i,j,rowdiff(i,j,sc,vocab)) for g in groups for i,j in zip(g[::2],g[1::2])],'disjoint',keys)
        for half in (0,1):
            report([(i,j,d) for i,j,d in rows if fold[i[0].page]==half],'half '+str(half),keys)
        with (out/'rejoin.csv').open('w',newline='') as f:
            w=csv.writer(f);keys=sorted(set.union(*(set(d) for i,j,d in rows)))
            w.writerow(['page','row1','row2','first','last','left1','right1','left2','right2',*keys])
            for i,j,d in rows:
                w.writerow([*loc(i[0]),j[0].locus,int(i[3]),int(j[4]),*[' '.join(a) for a in [*i[1:3],*j[1:3]]],*[round(d[k],9) if k in d else '' for k in keys]])
if __name__=='__main__':
    main(save=True)
    for code in ['IT','RF']:main(code)
    main(join=True)
