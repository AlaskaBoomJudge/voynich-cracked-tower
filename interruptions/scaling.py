"""How far do extra signs reach? Continuous and neighboring-row width controls."""
from distance import *
def flag(w,k):
    if not ok(w):return -1
    if k=='right':
        return int(not w.startswith(('ch','sh'))) if w.startswith(('ch','sh','dch','dsh','ych','ysh','sch','ssh')) else -1
    if k=='left':
        return int(w.endswith('y')) if w.removesuffix('y').endswith(('r','l','s')) else -1
    if k=='tall':
        return int(spelling(w)=='bare') if spelling(w) else -1
    if k=='q':
        return int(w.startswith('qo')) if w.startswith(('o','qo')) else -1
    if k=='bench':
        return int('ch' in w[:3]) if flag(w,'right')>=0 else -1
def prepare(code,join):
    data={(v['page'],v['locus'],v['pos']):v for v in dataset(code,join) if v['marked'] and v['distance']>0}
    raw=rawbody(code);xs=[]
    for p in paragraphs(records(code)):
        gs=[segments(raw[loc(r)],join) for r in p]
        for idx,(r,g) in enumerate(zip(p,gs)):
            for j,(L,R) in enumerate(zip(g,g[1:])):
                pos=sum(map(len,g[:j+1]))
                if not L or not R or (*loc(r),pos) not in data:continue
                t=data[*loc(r),pos];points=[]
                if len(g)==2:
                    for i in (idx-1,idx+1):
                        if not 0<=i<len(p) or len(gs[i])!=2:continue
                        nb=data.get((*loc(p[i]),len(gs[i][0])))
                        if nb:points.append(nb['distance'])
                t.update(half=fold[r.page],sheet=meta[r.page]['sheet'],hand=r.hand,first=int(idx==0),last=int(idx==len(p)-1),
                         count=len(g)-1,n=sum(map(len,g)),L=len(L),R=len(R),near=np.mean(points) if points else 0,other=len(points))
                for k in ('left','right','tall','q','bench'):
                    for q in range(3):
                        side=L[::-1] if k=='left' else R
                        t[k+str(q)]=flag(side[q],k) if q<len(side) else -1
                xs.append(t)
    return xs
def gradient(xs,k,by,source='distance',adjust=False):
    # Linear probability slope per doubling of the page-relative gap. Demean by page
    # or a coarser group before deriving the slope. Keep all rows of one sheet together.
    rows=[t for t in xs if t[k]>=0 and t[source]>0]
    group=defaultdict(list)
    for t in rows:group[by(t)].append(t)
    data=defaultdict(list);N=0
    for vs in group.values():
        if len(vs)<2 or len(set(t[source] for t in vs))<2:continue
        a=np.array([[math.log2(t[source]),t[k],t['first'],t['last'],t['pos']/t['n'],t['count']>1,t['L']==1,t['R']==1] for t in vs])
        centered=a-a.mean(0)
        for t,z in zip(vs,centered):data[t['sheet']].append(z)
        N+=len(vs)
    if not data:return 'empty'
    if adjust:
        Z=np.vstack(list(itertools.chain(*data.values())))
        # Partial out the other variables before estimating. Refit in the bootstrap.
        blocks=np.array([np.array(g).T@np.array(g) for g in data.values()])
        def slope(A):
            idx=[0,2,3,4,5,6,7]
            return (np.linalg.pinv(A[...,idx,:][...,:,idx])@A[...,idx,1,None])[...,0,0]
    else:
        blocks=np.array([np.array(g).T@np.array(g) for g in data.values()])[:,:2,:2]
        def slope(A):return A[...,0,1]/A[...,0,0]
    weights=np.random.default_rng(771).multinomial(len(data),np.ones(len(data))/len(data),4000)
    reps=np.einsum('ab,bcd->acd',weights,blocks);reps=reps[reps[:,0,0]>1e-9]
    return '%3d %2d %+.3f [%+.3f %+.3f]'%(N,len(data),slope(blocks.sum(0)),*np.quantile(slope(reps),[.025,.975]))
def describe(code='ZL',join=False):
    xs=prepare(code,join)
    print(code,join,len(xs),'eligible and instances by width')
    for k in ['right','left','tall','q','bench']:
        for j in range(3 if k in ('right','left') else 1):
            tag=k+str(j);s=[v for v in xs if v[tag]!=-1]
            print('%8s'%tag,' '.join('%d/%d'%(sum(v[tag] for v in z),len(z)) for a,b in [(0,.5),(.5,1),(1,2),(2,100)] for z in [[v for v in s if a<=v['distance']<b]]))
    print('N sheets slope 95%: hand, within-page, within-page+controls')
    page=lambda t:t['page'];hand=lambda t:t['hand']
    for k in ['right0','right1','right2','left0','left1','left2','q0','bench0']:
        print(k,gradient(xs,k,hand),gradient(xs,k,page),gradient(xs,k,page,adjust=True))
    for label,sub in [('single',[v for v in xs if v['count']==1]),('later',[v for v in xs if not v['first']]),('without f75r',[v for v in xs if v['page']!='f75r']),('hand1',[v for v in xs if v['hand']=='1']),('interior',[v for v in xs if v['L']>1 and v['R']>1])]:
        print(label,*[gradient(sub,k,page) for k in ['right0','left0']])
    print('neighboring line width as proxy')
    for k in ['right0','left0']:
        print(k,gradient(xs,k,hand,'near'),gradient(xs,k,page,'near'))
    if code=='ZL' and not join:
        for h in (0,1):
            print('half',h,*[gradient([v for v in xs if v['half']==h],k,page) for k in ['right0','left0']])
        nearby=[t for t in xs if t['near']]
        print('proxy count, log correlation',len(nearby),np.corrcoef(np.log2([[t['near'],t['distance']] for t in nearby]).T)[0,1])
        with (out/'scaling.csv').open('w',newline='') as f:
            ks='page locus pos a b count first last L R distance other near right0 right1 right2 left0 left1 left2 tall0 q0 bench0'.split()
            w=csv.DictWriter(f,fieldnames=ks,extrasaction='ignore');w.writeheader();w.writerows(xs)
if __name__=='__main__':
    for code in sources:describe(code)
    describe(join=True)
