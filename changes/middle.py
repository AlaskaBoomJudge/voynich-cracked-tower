"""Ask which continuation goes with which entrance to exactly the same written middle word."""
from moves import *
from functools import cache
@cache
def features(x):
    u=units(core(x))
    return (u[0],u[1:-1],u[-1],len(u),units(x)[0],core(x),x)
def cases(ws,limit=False):
    d=defaultdict(list)
    for s in groups(ws):
        if s[0].hand not in '123':continue
        for a,b,c in zip(s,s[1:],s[2:]):
            k=(b.page,b.text,b.role)
            if limit:k+= (a.role,c.role)
            d[k].append((a,b,c))
    return [(a,b,c,u,v,w) for s in d.values() for (a,b,c),(u,v,w) in combinations(s,2)
            if b.line!=v.line and a.text!=u.text and c.text!=w.text]
def changes(A,B,C):
    same=A==C
    # Four cells for each triple with two equal or all different, plus all equal.
    eq=(A==B).astype(int)+2*(B==C)+4*same
    groups=np.array([0,1,2,-1,3,-1,-1,4])[eq]
    assert groups.min()>=0
    # Masks distinguish unchanged slots but deliberately forget the identity of a matching glyph.
    return (((A[:,:3]!=B[:,:3])@np.array([1,2,4]))*8+((B[:,:3]!=C[:,:3])@np.array([1,2,4])),
            groups[:,:3]@np.array([1,5,25]),same.astype(int))
def study(ws,limit=False,save=False):
    p=cases(ws,limit);n=len(p);s=encode([q[1].sheet for q in p]);h=np.array([int(q[1].hand) for q in p])
    unique={u.text for row in p for u in row}
    maps={w:j for j,w in enumerate(sorted(unique))}
    feat=np.array([encode(v) for v in zip(*[features(w) for w in maps])]).T
    A,B,C,U,V,W=[feat[[maps[q.text] for q in side]] for side in zip(*p)]
    assert np.all(B==V)
    print('role match',limit,n,'pairs',len(set(u.where() for row in p for u in (row[1],row[4]))),'centres',max(s)+1,'sheets')
    m,g,r=[np.stack(t,axis=1) for t in zip(changes(A,B,C),changes(U,V,W),changes(A,B,W),changes(U,V,C))]
    def transfer(m,size):
        z=np.zeros(n)
        for i in [1,2,3]:
            tr=m[h!=i];truth=np.bincount(tr[:,:2].ravel(),minlength=size);cross=np.bincount(tr[:,2:].ravel(),minlength=size)
            weight=np.log((truth+10)/(cross+10))
            z[h==i]=weight[m[h==i]]@np.array([1,1,-1,-1])
        return np.sign(np.round(z,8))
    sel=np.array([1,1,-1,-1]);simple=(r*sel[None,:,None]).sum(1)
    pred=np.column_stack((np.sign(simple),transfer(m,64),transfer(g,125)))
    names='head inside tail length rawhead core literal mask pattern'.split()
    rng=np.random.default_rng(608);wt=rng.multinomial(max(s)+1,[1/(max(s)+1)]*(max(s)+1),size=4999)
    def report(z,title,eligible):
        v=z[eligible];a=s[eligible];j=h[eligible]
        assigned=np.bincount(a,weights=(v!=0),minlength=max(s)+1)
        win=np.bincount(a,weights=(v>0),minlength=max(s)+1)
        ci=np.percentile(100*(wt@win)/np.maximum(1,wt@assigned),[2.5,97.5])
        by=[round(float(100*sum(v[j==b]>0)/max(1,sum(v[j==b]!=0))),1) for b in [1,2,3]]
        print('%-16s %5d/%5d all %.2f decisive %.2f [%.2f,%.2f]'%(title,sum(v>0),sum(v!=0),50+50*v.mean(),100*sum(v>0)/max(1,sum(v!=0)),*ci),by)
    for k,t in enumerate(names):report(pred[:,k],t,np.ones(n,bool))
    different=(simple[:,5]==0)&(r[:,:,5].sum(1)==0)
    report(pred[:,0],'head_no_core',different)
    report(pred[:,8],'pattern_no_core',different)
    # No difference in any of the three separate return scores.
    report(pred[:,8],'pattern_tied',(simple[:,:3]==0).all(1))
    if save:
        with (out/'middle.csv').open('w',newline='') as f:
            wr=csv.writer(f);wr.writerow(['hand','centre1','centre2','a','b','c','other_a','other_c',*names])
            for i,(a,b,c,u,v,w) in enumerate(p):
                wr.writerow([b.hand,b.where(),v.where(),a.text,b.text,c.text,u.text,w.text,*pred[i].astype(int)])
        for j,name in enumerate(names[:3]):
            tally=np.where((r[:,:,j]==1)&(r[:,:,5]==0))
            d=[Counter(),Counter()]
            for i,k in zip(*tally):
                a,b,c,u,v,w=p[i];left=a if k in (0,2) else u
                val=features(left.text)[j];d[int(k>=2)][val]+=1
            print(name,sorted([(str(t),q,d[1][t],q-d[1][t]) for t,q in d[0].items()],key=lambda t:-abs(t[-1]))[:8])
if __name__=='__main__':
    for c,j in [('ZL',False),('IT',False),('RF',False),('ZL',True)]:
        print(c,j)
        main=c=='ZL' and not j
        study(stream(c,j),save=main)
        if main:study(stream(c,j),True)
