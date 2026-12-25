"""Test a fixed inventory prediction. Moving only the cut cannot add marks to the whole row."""
from scaling import *
def crop(xs,code='ZL',join=False):
    ref={loc(r):r.words(not join) for p in paragraphs(records(code)) for r in p}
    for v in xs:
        if v['count']!=1:continue
        ts=ref[v['page'],v['locus']]
        if not all(map(ok,ts)) or len(ts)<4:continue
        for k in ('left','right','bare','q','free','any'):
            s=ts[:-1] if k=='left' else ts[1:]
            zero=v['L']-1
            if k=='free':
                vals=[1 if w in ('d','s','y') and i+1<len(s) and flag(s[i+1],'right')==0 and i+1!=zero
                      else flag(w,'right') for i,w in enumerate(s)]
                for i in range(1,len(s)):
                    if s[i-1] in ('d','s','y') and vals[i]==0 and i!=zero:vals[i]=-1
            elif k=='any':vals=[int(w.startswith(('d','s','y'))) for w in s]
            else:vals=[flag(w,'tall' if k=='bare' else k) for w in s]
            yield dict(**v,feature=k,events=sum(y==1 for y in vals),opp=sum(y>=0 for y in vals),at=int(vals[zero]==1),
                       elsewhere=sum(y==1 for y in vals)-int(vals[zero]==1))
def slopes(xs,source='distance',controls='basic',fixed='page'):
    groups=defaultdict(list)
    for v in xs:
        if v[source]<=0:continue
        key=v[fixed]
        if controls=='exact':key=(key,v['n'])
        groups[key].append(v)
    gs=defaultdict(list);N=0
    for vs in groups.values():
        if len(vs)<2 or len(set(v[source] for v in vs))<2:continue
        A=[]
        for t in vs:
            x=[math.log2(t[source]),t['events'],t['at'],t['elsewhere']]
            if controls!='none':x+=[t['n'],t['first'],t['last']]
            if controls in ('full','exact'):x+=[t['opp']]
            A.append(x)
        a=np.array(A);N+=len(a)
        for t,z in zip(vs,a-a.mean(0)):gs[t['sheet']].append(z)
    if not gs:return ''
    M=np.array([np.array(g).T@np.array(g) for g in gs.values()])
    keep=[0,*range(4,M.shape[1])]
    def slope(B):
        return (np.linalg.pinv(B[...,keep,:][...,:,keep])@B[...,keep,1:4])[...,0,:]
    weights=np.random.default_rng(834).multinomial(len(gs),np.full(len(gs),1/len(gs)),5000)
    reps=np.einsum('ab,bcd->acd',weights,M)
    est=slope(M.sum(0));q=np.quantile(slope(reps),[.025,.975],axis=0)
    assert abs(est[0]-est[1]-est[2])<1e-6
    return '%3d %2d '%(N,len(gs))+' '.join('%+.4f [%+.4f,%+.4f]'%(d,q[0,i],q[1,i]) for i,d in enumerate(est))
def run(code='ZL',join=False):
    vs=list(crop(prepare(code,join),code,join));print(code,join,len(vs)//6,'single gap, 4+ fully readable, total, at, elsewhere')
    if code=='ZL' and not join:
        with (out/'stock.csv').open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames='page locus n pos first last distance near feature opp events at elsewhere'.split(),extrasaction='ignore');w.writeheader();w.writerows(vs)
    for k in ('right','left','bare','q','free','any'):
        xs=[v for v in vs if v['feature']==k]
        print(k,'n total at eligible by width',[(len(s),sum(t['events'] for t in s),sum(t['at'] for t in s),sum(t['opp'] for t in s)) for a,b in [(0,.5),(.5,1),(1,2),(2,100)] for s in [[v for v in xs if a<=v['distance']<b]]])
        print(' full',slopes(xs,controls='full'))
        if k in ('right','left'):
            for c in ('none','basic','exact'):print(c,slopes(xs,controls=c))
            print('near',slopes(xs,source='near',controls='full'))
            print('later',slopes([v for v in xs if not v['first']],controls='full'))
            print('hand',slopes(xs,controls='full',fixed='hand'))
if __name__=='__main__':
    for code in sources:run(code)
    run(join=True)
