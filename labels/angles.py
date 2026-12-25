"""Test clockwise, radial and fixed-angle proposals using ZL3b clock annotations."""
import re
from matches import *
def positions():
    rows=voynich.DEFAULT_PATH.read_text(encoding='latin-1').splitlines()
    pat=r'<(f\w+)\.(\w+),.Lz>\s*(?:<!(\d\d):(\d\d)>)?'
    return {(p,l):int(h)*60+int(m) for r in rows if (z:=re.match(pat,r)) and (t:=z.groups())[2] for p,l,h,m in [t]}
def blocks_of(sec='Z'):
    clock=positions();groups=[];pid=0
    for p,rr in panels(sec).items():
        for label,g in itertools.groupby(rr,lambda r:r.kind=='L'):
            g=list(g)
            if not label or len(g)<2:continue
            vals=[''.join(l.tokens) for l in g]
            t=[clock.get((p,r.locus),-1) for r in g]
            if sec=='Z':assert min(t)>=0
            groups.append((p,pid,t,vals))
            pid+=1
    return groups
names=['glyph','triple','first2','last2','base_start','a/e','length','exact']
def features(w):
    v=units(w)
    return [Counter(v),Counter(grams(w)),Counter([v[:2]]),Counter([v[-2:]]),Counter([start(norm(w))]),
            Counter({'balance':int('a' in w)-int('e' in w)}),Counter({'size':len(v)}),Counter([w])]
def summary(obs,den,tag):
    ratios=obs/den[:,None]
    avg=ratios[1:].mean(0);sd=ratios[1:].std(0);sd[sd<1e-10]=1
    z=(ratios-avg)/sd
    print(tag,'n',int(den[0]),'observed, shuffled, z, one-sided p with max across 8 features')
    for k,name in enumerate(names):
        print(' %-11s %.4f %.4f %+.2f %.4f'%(name,ratios[0,k],avg[k],z[0,k],np.mean(z.max(1)>=z[0,k]-1e-9)))
def matrix(a,b):
    outM=np.zeros((len(a),len(b),len(names)))
    for k in range(len(names)):
        items=[features(v)[k] for v in a+b];keys=sorted(set().union(*items))
        x=np.array([[item[z] for z in keys] for item in items],dtype=float)
        if k in (5,6):
            x-=np.mean(x,axis=0)
        else:x/=np.maximum(np.linalg.norm(x,axis=1,keepdims=True),1)
        outM[:,:,k]=x[:len(a)]@x[len(a):].T
    valid=np.outer([ok(w) for w in a],[ok(w) for w in b])
    return outM*valid[:,:,None],valid
def evaluate(sec='Z',n=9999):
    gs=blocks_of(sec);rng=np.random.default_rng(73)
    obs=np.zeros((5,n+1,len(names)));den=np.zeros((5,n+1))
    print(sec,'groups',len(gs),'loci',sum(len(a) for p,j,t,a in gs))
    # Each within-ring shuffle preserves the label bag. Ignore unknown readings in pairs.
    for p,j,t,a in gs:
        k=len(a);m,v=matrix(a,a)
        z=np.vstack((np.arange(k),rng.random((n,k)).argsort(1)))
        for g,(l,r) in enumerate([(z[:,:-1],z[:,1:]),(z[:,:-2],z[:,2:]),(z[:,-1:],z[:,:1])]):
            if k<4 and g!=0:continue
            obs[g]+=m[l,r].sum(1);den[g]+=v[l,r].sum(1)
    for g,tag in enumerate(('consecutive','one in between','last vs first')):
        summary(obs[g],den[g],tag)
    if sec!='Z':return
    gs=[q for q in gs if max(np.diff(sorted(q[2])+[min(q[2])+720]))<300]
    # Exclude partial arcs, keep each remaining ring's internal order. Approximate angles.
    print('complete rings',len(gs),'n',sum(len(a) for p,j,t,a in gs))
    rotations={j:np.r_[0,rng.integers(0,len(a),n)] for p,j,t,a in gs}
    # Within-page: rotate each band relative to the other. Across-page: use a common
    # angular offset per page and rotate bands by the nearest number of slots.
    offsets={p:np.r_[0,rng.random(n)] for p,j,t,a in gs}
    bypage={j:np.round(offsets[p]*len(a)).astype(int) for p,j,t,a in gs}
    for (p,j,t,a),(q,h,u,b) in itertools.combinations(gs,2):
        same=p==q;g=3 if same else 4;rot=rotations if same else bypage
        dist=abs(np.subtract.outer(t,u));dist=np.minimum(dist,720-dist)
        l,r=np.where(dist<=20)
        if not len(l):continue
        m,v=matrix(a,b)
        # Cached shift scores for all pairs of bands.
        x=(np.arange(len(a))[:,None,None]+l)%len(a)
        y=(np.arange(len(b))[None,:,None]+r)%len(b)
        z=m[x,y].sum(2);d=v[x,y].sum(2)
        aidx,bidx=rot[j]%len(a),rot[h]%len(b)
        obs[g]+=z[aidx,bidx];den[g]+=d[aidx,bidx]
    summary(obs[3],den[3],'same spoke, different rings on same panel')
    summary(obs[4],den[4],'same angle on different panels')
    with (out/'clock.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow(['panel','block','index','clock','label','used_for_rotation'])
        used={j for p,j,t,a in gs}
        for p,j,t,a in blocks_of():
            for i,(v,w) in enumerate(zip(t,a)):
                wr.writerow([p,j,i+1,'%02d:%02d'%(v//60,v%60),w,int(j in used)])
if __name__=='__main__':
    evaluate()
    evaluate('P')
