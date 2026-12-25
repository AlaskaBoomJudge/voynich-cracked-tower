"""Control frequency, local repeats and proximity for the direction comparison."""
from test_order import *
def shape(hand,code='ZL',join=False):
    gs=[];page=[];line=[]
    for i,(r,g,_) in enumerate(rows(hand,code,join)):
        gs+=g;page.extend([r.page]*sum(map(len,g)));line.extend([i]*sum(map(len,g)))
    n,e,u=index_layout(gs)
    return n,e,u,np.array(line),encode(page),flat(gs)
def measure(x,layout):
    n,e,u,line,page,_=layout
    a,b=x[e],x[e+1];k=np.minimum(a,b)*n+np.maximum(a,b)
    o=np.argsort(k,kind='stable');z=k[o]
    twice=(z[:-1]==z[1:])&np.r_[True,z[:-2]!=z[1:-1]]&np.r_[z[1:-1]!=z[2:],True]
    pos=np.flatnonzero(twice);j=o[pos];m=o[pos+1];i=e[j];t=e[m]
    good=(a[j]!=b[j])&(line[i]!=line[t])
    freq=np.bincount(x)
    rare=np.minimum(freq[a[j]],freq[b[j]])
    common=np.maximum(freq[a[j]],freq[b[j]])
    result=[]
    for label,h in [('different rows',good),('different pages',good&(page[i]!=page[t])),('10-150 uses',good&(rare>=10)&(common<=150)),('same page',good&(page[i]==page[t]))]:
        ns=h.sum();wins=np.sum((a[j]==a[m])&h)
        result.append([wins,ns,100*wins/max(1,ns)])
    return np.array(result)
def observe(ds,lt,book,name,idx,group,rng,count=12):
    x=encode(ds);vals=measure(x,lt)
    control=np.array([measure(x[np.argsort(lt[2]+rng.random(len(x)))],lt)[:,2] for _ in range(count)])
    for h,z,c in zip(['separate','different_page','freq10_150','same_page'],vals,control.mean(0)):
        group.append([book,name,idx,h,int(z[0]),int(z[1]),z[2],c,z[2]-c])
def run():
    rng=np.random.default_rng(12481)
    tables={};layouts={}
    for hand in '123':
        g=tables[hand]=[];lt=layouts[hand]=shape(hand)
        for name,f in [('literal',str),('core',core)]:observe(list(map(f,lt[-1])),lt,'Voynich',name,0,g,rng,120)
        for code,join in [('IT',False),('RF',False),('ZL',True)]:
            ls=shape(hand,code,join)
            observe(list(map(core,ls[-1])),ls,code,'joined' if join else 'core',0,g,rng,25)
    for book in ('Pliny','Caesar'):
        ss=streams(source(book))
        for hand,lt in layouts.items():
            n=lt[0];g=tables[hand]
            for name,pool in ss.items():
                if name=='nuclei':continue
                for j in range(min(6,len(pool)//n)):
                    a=pool[j*n:j*n+n]
                    observe(a,lt,book,name,j,g,rng)
                    if name=='syllable':
                        b=list(a)
                        # Reverse the source assigned to alternate rows. Keep the physical gaps in place.
                        for i,t in enumerate(np.split(np.arange(n),np.flatnonzero(np.diff(lt[3]))+1)):
                            if i%2:b[t[0]:t[-1]+1]=reversed(b[t[0]:t[-1]+1])
                        observe(b,lt,book,'alternate',j,g,rng)
    with (base/'twice.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow('hand book method block subset same_order pairs same_pct shuffled_pct delta_pp'.split())
        for hand,rows0 in tables.items():
            for row in rows0:wr.writerow([hand,*row[:6],*np.round(row[6:],5)])
            for k,rr in itertools.groupby(sorted(rows0,key=lambda r:r[:2]),lambda r:(r[0],r[1])):
                z=list(rr)
                if k[0] in ('Pliny','Caesar') and hand!='1':continue
                lines=[]
                for q in ['separate','different_page','freq10_150','same_page']:
                    a=np.array([r[4:] for r in z if r[3]==q])
                    lines.append('%d/%d %.1f%% (%.1f)'%(a[:,0].sum(),a[:,1].sum(),100*a[:,0].sum()/max(1,a[:,1].sum()),a[:,3].mean()))
                print(hand,*k,*lines)
if __name__=='__main__':run()
