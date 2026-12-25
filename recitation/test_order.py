"""Compare order statistics unchanged by fixed one-to-one reassignment of token labels."""
from cues import *
import sys,math,csv,random
from collections import Counter,defaultdict
sys.path.insert(0,str(base.parent/'interruptions'))
from scaling import rawbody,paragraphs,records,segments,loc,ok,norm,meta,units,fold,np
def rows(hand,code='ZL',join=False,half=None):
    raw=rawbody(code)
    for p in paragraphs(records(code)):
        for i,r in enumerate(p):
            if r.hand!=str(hand) or half is not None and fold[r.page]!=half:continue
            gs=segments(raw[loc(r)],join)
            if all(gs) and all(map(ok,sum(gs,[]))):yield r,gs,i==0
def core(w):
    b=norm(w,4)
    return b[:-1] if b.endswith(('ly','ry','sy')) else b
def get_layout(hand,code='ZL',join=False):
    return [s for r,gs,first in rows(hand,code,join) for s in gs]
def flat(gs):return [w for s in gs for w in s]
def index_layout(gs):
    n=sum(map(len,gs));idx=np.arange(n)
    ends=np.cumsum(list(map(len,gs)))
    group=np.repeat(np.arange(len(gs)),list(map(len,gs)))
    edges=idx[:-1][group[:-1]==group[1:]]
    return n,edges,group
def encode(sequence):
    table={}
    return np.array([table.setdefault(x,len(table)) for x in sequence],dtype=np.int64)
def stats(x,e):
    n=len(x);freq=np.bincount(x)
    a,b=x[e],x[e+1];sel=a!=b;f=a[sel];g=b[sel]
    key=f*n+g
    # Keep one vote per recurring unordered pair of different tokens.
    u,ids,counts=np.unique(np.minimum(f,g)*n+np.maximum(f,g),return_inverse=True,return_counts=True)
    z=np.bincount(ids,weights=f<g)
    rep=counts>=2
    one=((z==0)|(z==counts))&rep
    return np.array([sum(freq>0),sum(freq==1),100*np.mean(~sel),100*(len(key)-len(np.unique(key)))/len(key),
              rep.sum(),one.sum(),100*one.sum()/max(1,rep.sum())])
def summarize(tokens,layout,rng,R=12):
    n,e,grp=layout
    x=encode(tokens);assert n==len(x)
    obs=stats(x,e)
    shuf=np.array([stats(x[np.argsort(grp+rng.random(n))],e) for _ in range(R)])
    mean=shuf.mean(0)
    return np.r_[obs,mean[[2,3,6]],(obs-mean)[[2,3,6]]]
fields='types singletons repeat_pct reused_directed_pct recurring_pairs one_way one_way_pct shuffled_repeat shuffled_reuse shuffled_one_way repeat_delta reuse_delta one_way_delta'.split()
def run():
    rng=np.random.default_rng(12303);report=[]
    def add(hand,book,method,block,tokens,layout,R=10):
        s=summarize(tokens,layout,rng,R)
        report.append([hand,book,method,block,len(tokens),*s])
        return s
    templates={}
    for h in '123':
        gs=get_layout(h);layout=index_layout(gs);ts=flat(gs);templates[h]=layout
        print('Hand',h,'N',len(ts),'within-fragment spaces',len(layout[1]))
        for name,toks in [('raw',ts),('prefix',[norm(t,4) for t in ts]),('core',list(map(core,ts)))]:
            print(name,add(h,'Voynich',name,0,toks,layout,100).round(2))
        for code,join in [('ZL',True),('IT',False),('RF',False)]:
            g=get_layout(h,code,join)
            print(code,join,add(h,code,'join' if join else 'alternate',0,list(map(core,flat(g))),index_layout(g),60).round(2))
    for book in ('Pliny','Caesar'):
        pools=streams(source(book))
        for h,layout in templates.items():
            n=layout[0]
            for name,seq in pools.items():
                z=[]
                for j in range(min(6,len(seq)//n)):
                    z.append(add(h,book,name,j,seq[j*n:j*n+n],layout))
                assert z
                if h=='1':
                    a=np.array(z)
                    print(book,name,len(z),np.median(a,0).round(2),'ranges',np.min(a[:,[0,6,12]],0).round(2),np.max(a[:,[0,6,12]],0).round(2))
    with (base/'order.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow(['layout','book','method','block','tokens',*fields])
        for v in report:wr.writerow([*v[:5],*np.round(v[5:],5)])
if __name__=='__main__':run()
