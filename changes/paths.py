"""Find the same instructions acting on different initial words. Control full triples and their two arms."""
from moves import *
def draw(g,rng):
    key=encode(g)
    restore=np.argsort(np.argsort(key,kind='stable'))
    return lambda:np.argsort(key+rng.random(len(key)))[restore]
def catalog(ws,fn,title):
    d=defaultdict(list)
    for seg in groups(ws):
        for i in range(len(seg)-2):
            x,y,z=[fn(a.text) for a in seg[i:i+3]]
            a,b=edit(x,y),edit(y,z)
            if a.side in 'LRI' and b.side in 'LRI':
                d[a,b].append((x,y,z,seg[i],seg[i+1].text,seg[i+2].text))
    with (out/('chains_'+title+'.csv')).open('w',newline='') as f:
        writer=csv.writer(f);writer.writerow('chain move1 move2 distinct_starts hand half where A B C rawA rawB rawC'.split())
        cnt=0
        for (a,b),ex in sorted(d.items(),key=lambda item:-len(set(q[0] for q in item[1]))):
            n=len(set(q[0] for q in ex))
            if n<2:continue
            cnt+=1
            for x,y,z,w,v,u in ex:
                assert replay(replay(x,a),b)==z
                writer.writerow([cnt,codeof(a),codeof(b),n,w.hand,w.half,w.where(),x,y,z,w.text,v,u])
def summary(label,truth,ctrl,names):
    print(label,'draws',len(ctrl))
    for name,t,c in zip(names,truth,np.array(ctrl).T):
        print('%-19s %7.2f vs %7.2f [%6.2f,%6.2f] p+ %.4f p- %.4f'%(name,t,c.mean(),*np.percentile(c,[2.5,97.5]),(1+(c>=t-1e-8).sum())/(1+len(c)),(1+(c<=t+1e-8).sum())/(1+len(c))))
def chains(ws,fn,N,seed,save):
    ts=[fn(w.text) for w in ws]
    words=list(dict.fromkeys(ts));x=encode(ts);n=len(words)
    first=encode([units(w)[0] for w in words]);last=encode([units(w)[-1] for w in words])
    half=np.array([w.half for w in ws]);h=encode([w.hand for w in ws])
    seg=encode([w.segment for w in ws])
    p,t,u=[np.flatnonzero(seg[k:]==seg[:-k]) for k in (1,2,3)]
    lut=np.zeros(n*n,np.int32);moves={};singles=[False];sides=['X']
    def codes(a,b):
        # 0 = entire replacement or repeat. Inverse instructions get opposite signs.
        valid=(a!=b)&((first[a]==first[b])|(last[a]==last[b]))
        ids=a[valid]*n+b[valid]
        for v in np.unique(ids[lut[ids]==0]).tolist():
            if lut[v]:continue
            i,j=divmod(v,n);e=edit(words[i],words[j]);rev=Move(e.side,e.i,e.new,e.old)
            assert e.side in 'LRI' and edit(words[j],words[i])==rev
            if e not in moves:
                moves[e]=len(singles);moves[rev]=-len(singles);singles.append(small(e));sides.append(e.side)
            lut[v]=moves[e];lut[j*n+i]=moves[rev]
        m=np.zeros(len(a),np.int64);m[valid]=lut[ids]
        return m
    def count(key,source,half,hand,openpath):
        # key nonnegative. A repeated command with distinct starting states.
        order=np.lexsort((source,key));z=order
        k=key[z];s=source[z]
        diff=(k[1:]==k[:-1])&(s[1:]!=s[:-1])
        idx=np.unique(k[1:][diff])
        sel=np.isin(key,idx)
        def cross(mask):
            a,b=np.unique(key[mask&sel]),np.unique(key[~mask&sel])
            return np.intersect1d(a,b,assume_unique=True).size
        # If both a hand and an input vary, at least two rows differ on both.
        j=hand[sel];q=key[sel];v=np.lexsort((j,q));j=j[v];q=q[v]
        return [len(key),len(idx),len(np.unique(key[openpath&sel])),cross(half==1),len(np.unique(q[1:][(q[1:]==q[:-1])&(j[1:]!=j[:-1])]))]
    def two(a,b,c,m,r):
        valid=(m!=0)&(r!=0)
        key=(m[valid]<<32)+r[valid]
        return count(key,a[valid],half[t][valid],h[t][valid],(a!=c)[valid])
    def test(q):
        a=q[p];b=q[p+1];m=np.zeros(len(q),np.int64);m[p]=codes(a,b)
        s=m[p]!=0
        # Use one vote per unordered word pair per test half with majority orientation,
        # remove that exact pair from the training fold, use other bases only.
        ids=np.minimum(a[s],b[s])*n+np.maximum(a[s],b[s]);z=m[p][s];f=half[p][s]
        _,ix,g=np.unique(ids,return_index=True,return_inverse=True)
        e=np.abs(z[ix]);sig=np.sign(z)
        counts=np.stack([np.bincount(g,sig*(f==i),minlength=len(ix)) for i in range(2)])
        train=np.stack([np.bincount(e,c)[e]-c for c in counts])
        v=counts*train[::-1];v=v[v!=0]
        a2=two(q[t],q[t+1],q[t+2],m[t],m[t+1])
        ok=(m[u]!=0)&(m[u+1]!=0)&(m[u+2]!=0);i=u[ok]
        assert len(singles)<2**20
        key=m[i]*(1<<42)+m[i+1]*(1<<21)+m[i+2]
        a3=count(key,q[i],half[i],h[i],q[i]!=q[i+3])
        # Can a single instruction or its inverse be recovered from another base in the other half?
        occ=np.bincount(2*g+f,minlength=2*len(ix)).reshape(-1,2)
        others=np.stack([np.bincount(e,occ[:,i])[e]-occ[:,i] for i in (0,1)],1)
        return [s.sum(),np.count_nonzero(a==b),np.array(singles)[abs(z)].sum(),(occ*(others[:,::-1]>0)).sum(),len(v),100*np.mean(v>0),*a2,*a3[:2]]
    names='anchored identity single either_direction direction_n direction_pct two_eligible two_templates two_open two_halves two_hands three_eligible three_templates'.split()
    title='literal' if fn==str else 'reduced'
    if save:catalog(ws,fn,title)
    obs=test(x)
    for strict in (False,True):
        perm=draw([(w.page,w.role,*((start(w.text),end(w.text)) if strict else ())) for w in ws],np.random.default_rng(seed+int(strict)))
        ctrl=[test(x[perm()]) for _ in range(N)]
        summary(title+' page_role'+('_edges' if strict else ''),obs,ctrl,names)
    # Re-pair incoming and outgoing arms, preserving both observed bigram tables exactly.
    a,b,c=x[t],x[t+1],x[t+2];m=codes(a,b);r=codes(b,c)
    def arms(k):return two(a,b,c[k],m,r[k])
    for by in ('page','hand'):
        perm=draw([(getattr(ws[i+1],by),x[i+1],ws[i+1].half) for i in t],np.random.default_rng(seed))
        summary(title+' arms '+by,arms(np.arange(len(t))),[arms(perm()) for _ in range(N)],names[6:11])
if __name__=='__main__':
    for c,j,n in [('ZL',False,399),('ZL',True,99),('IT',False,99),('RF',False,99)]:
        print(c,j,flush=True)
        for fn in (str,core):chains(stream(c,j),fn,n,611,n==399)
