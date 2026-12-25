"""Conditional allocation of sh among matching ch/sh forms. Keep every whole-token count."""
from material import *
from scipy.special import gammaln,logsumexp
from scipy.optimize import minimize
from widths import contrast
from rows import first,line_pairs
from bench import prepare,collect,rawreps
import random
@lru_cache(None)
def margin(n0,n1,n2,s):
    states=[(j,k) for j in range(max(0,s-n2-n0),min(n1,s)+1)
            for k in range(max(0,s-j-n0),min(n2,s-j)+1)]
    X=np.array(states,dtype=float)
    t=np.column_stack((s-X.sum(1),X));n=np.array([n0,n1,n2])
    lw=(gammaln(n+1)-gammaln(t+1)-gammaln(n-t+1)).sum(1)
    return X,lw
def layout(w,x,style):
    groups=defaultdict(list)
    for i,t in enumerate(x[:-1]):
        if w[i+1].before!='plain' or not t.startswith(('sh','ch')):continue
        a=w[i];b=w[i+1];layer=a.page if style=='page' else (a.hand,a.half)
        groups[layer,t[2:],a.role,b.role].append(i)
    for ix in groups.values():
        s=sum(x[i].startswith('sh') for i in ix)
        if s==0 or s==len(ix):continue
        z=[[],[],[]]
        for i in ix:
            y=x[i+1][0]
            z[1 if y=='q' else 2 if y in 'lr' else 0].append(i)
        n=tuple(map(len,z));X,lw=margin(*n,s)
        obs=[sum(x[i].startswith('sh') for i in v) for v in z[1:]]
        yield w[ix[0]],z,s,X,lw,np.array(obs)
def train(c='ZL',j=False):
    w=stream(c,j);x=[a.text for a in w]
    # Group identical margins for training. Do not share fitted parameters across folds.
    data=[(a.hand,a.sheet,X,lw,o) for a,z,s,X,lw,o in layout(w,x,'page') if len(X)>1]
    allB={};result=[]
    for mode,params in [('q',[[1],[0]]),('rl',[[0],[1]]),('signed',[[1],[-1]]),('both',np.eye(2))]:
        design=np.array(params);allB[mode]={}
        for h in '12345':
            train=[(X@design,lw,o@design) for hand,_,X,lw,o in data if hand!=h]
            def fg(b):
                f=.5*b@b;g=b.copy()
                for X,lw,o in train:
                    u=lw+X@b;m=np.max(u);z=np.exp(u-m);s=z.sum()
                    f+=m+math.log(s)-o@b;g+=(z/s)@X-o
                return f,g
            opt=minimize(fg,np.zeros(design.shape[1]),jac=True,method='L-BFGS-B')
            if not opt.success:raise ValueError(opt.message)
            beta=design@opt.x;allB[mode][h]=beta
            for hand,sh,X,lw,o in data:
                if hand!=h:continue
                gain=(o@beta-logsumexp(lw+X@beta)+logsumexp(lw))/math.log(2)
                result.append((mode,h,sh,gain))
    rows=[]
    for lab,ref in [('q','even'),('rl','even'),('signed','even'),('both','even'),('signed','q'),('both','signed')]:
        for h in ['all',*'12345']:
            z=[(sh,g) for mode,k,sh,g in result if mode==lab and h in ('all',k)]
            if not z:continue
            sh,gg=zip(*z);gg=np.array(gg)
            if ref!='even':
                b=[(t,g) for mode,k,t,g in result if mode==ref and h in ('all',k)]
                assert tuple(q for q,g in b)==sh
                gg-=np.array([g for t,g in b])
            odds=np.exp(allB[lab][h]).round(5) if h!='all' else ['','']
            rows.append([name(c,j),ref,lab,h,*odds,len(gg),*contrast(sh,gg)])
    return allB,rows
def replace(x,blocks,beta,seed):
    rng=random.Random(seed);y=list(x)
    for a,z,s,X,lw,o in blocks:
        if len(X)==1:continue
        logits=lw+X@beta[a.hand]
        idx=rng.choices(range(len(X)),weights=np.exp(logits-logits.max()),k=1)[0]
        u,v=map(int,X[idx])
        for group,k in zip(z,(s-u-v,u,v)):
            chosen=set(rng.sample(group,k))
            for i in group:y[i]=('sh' if i in chosen else 'ch')+x[i][2:]
    assert Counter(x)==Counter(y)
    assert all(a==b or a[2:]==b[2:] and {a[:2],b[:2]}=={'sh','ch'} for a,b in zip(x,y))
    return y
def audit(w,x):
    c=Counter()
    for i,t in enumerate(x[:-1]):
        if w[i+1].before!='plain' or not t.startswith(('ch','sh')):continue
        k=t[:2];u=x[i+1];c[k]+=1
        c[k+'q']+=u[0]=='q';c[k+'rl']+=u[0] in 'rl'
        c[k+'k']+=core(u).startswith('k');c[k+'qok']+=u.startswith('qok')
        c[k+'lk']+=u.startswith('lk')
    p=first(w,line_pairs(w,x))
    a=sum(x[i].startswith('sh')==x[i+1].startswith('q') for i,j in p)
    return [*[c[k+lab] for k in ['sh','ch'] for lab in ['','q','rl','k','qok','lk']],len(p),a]
def run():
    coeff=None;fits=[]
    for c,j in readings:
        b,z=train(c,j);fits+=z
        if c=='ZL' and not j:coeff=b
        for r in z:
            if r[3]=='all':print(*r)
    save('placement.csv','reading baseline model hand q_multiplier rl_multiplier groups bits lo hi sheets positive_sheets',fits)
    w,edges,indices,_=prepare()
    rows=[['manuscript',-1,*audit(w,[t.text for t in w])]]
    for d in rawreps(32,['parts']):
        x=collect(d,indices,len(w));idx=d['r']
        blocks=list(layout(w,x,'fold'))
        rows.append(['original',idx,*audit(w,x)])
        for k in ['q','signed','both']:
            y=replace(x,blocks,coeff[k],162009+idx)
            rows.append([k,idx,*audit(w,y)])
    save('synthetic.csv','mode run sh shq shrl shk shqok shlk ch chq chrl chk chqok chlk lines correct',rows)
    for label in ['manuscript','original','q','signed','both']:
        z=np.array([r[2:] for r in rows if r[0]==label]);a=z.mean(0)
        print(label,a.round(1),'line score',round(a[-1]/a[-2],4),
              'sh-ch difference in percentage points',np.round(100*(a[1:6]/a[0]-a[7:12]/a[6]),2))
if __name__=='__main__':run()
