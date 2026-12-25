"""Condition on the observed number of marked benches within each spelling group.
Compare new spatial features to the earlier following-word rule, holding out one hand.
"""
from position import *
import math
from scipy.special import logsumexp
from functools import lru_cache
@lru_cache(None)
def configs(counts,k):
    # Each word contributes a next-start cue in -1,0,1 and a space-above flag in 0,1.
    paths={(0,0,0):1}
    for i,n in enumerate(counts):
        if n==0:continue
        updated=Counter()
        for j in range(min(k,n)+1):
            for (m,s,h),w in paths.items():
                if m+j<=k:updated[m+j,s+j*(i//2-1),h+j*(i%2)]+=w*math.comb(n,j)
        paths=updated
    keep=[(s,h,math.log(w)) for (m,s,h),w in paths.items() if m==k]
    x=np.array(keep)
    return x[:,:2],x[:,2]
def build(rows,field):
    d=defaultdict(list)
    for a in rows:
        if a['q']>=0:d[a['page'],a['tail'],a['role'],a['next_role']].append(a)
    out=[]
    for group in d.values():
        s=sum(r['sh'] for r in group)
        if s==0 or s==len(group):continue
        n=[0]*6
        for r in group:n[2*(r['signed']+1)+r[field]]+=1
        obs=np.array([sum(r['sh']*r[k] for r in group) for k in ['signed',field]])
        xx,lw=configs(tuple(n),s)
        g=group[0]
        assert any(np.all(a==obs) for a in xx)
        out.append((g['hand'],g['sheet'],xx-obs,lw,len(group)))
    return out
def fitted_gain(blocks):
    # Flatten sufficient statistics and evaluate a separate log normalizer per group.
    X=np.concatenate([a[2] for a in blocks]);w=np.concatenate([a[3] for a in blocks])
    starts=np.cumsum([0]+[len(a[2]) for a in blocks[:-1]])
    cat=np.repeat(np.arange(len(starts)),[len(a[2]) for a in blocks])
    hands=np.array([a[0] for a in blocks])
    def loss(beta):
        f=w+X[:,0]*beta[0]+X[:,1]*beta[1]
        high=np.maximum.reduceat(f,starts)
        z=np.exp(f-high[cat])
        den=np.add.reduceat(z,starts)
        return high+np.log(den),np.add.reduceat(X*(z/den[cat])[:,None],starts,axis=0)
    result=[]
    for h in sorted(set(hands)):
        te=hands==h
        values={'none':loss(np.zeros(2))[0][te]};coef={}
        for key,idx in [('next',[0]),('above',[1]),('both',[0,1])]:
            def fg(u):
                b=np.zeros(2);b[idx]=u
                ell,g=loss(b)
                return float(ell[~te].sum()+.5*u@u),g[~te].sum(axis=0)[idx]+u
            opt=minimize(fg,np.zeros(len(idx)),jac=True,method='L-BFGS-B')
            assert opt.success or np.max(abs(opt.jac))<1e-4
            b=np.zeros(2);b[idx]=opt.x
            coef[key]=np.exp(b)
            values[key]=loss(b)[0][te]
        for j,i in enumerate(np.where(te)[0]):
            a=blocks[i]
            result.append(dict(hand=h,sheet=a[1],n=a[4],q=coef['both'][0],exposure=coef['both'][1],
                **{k:float(z[j])/math.log(2) for k,z in values.items()}))
    return result
def summary(rows):
    bysheet=defaultdict(list)
    for r in rows:bysheet[r['sheet']].append(r)
    for model,ref in [('next','none'),('above','none'),('both','none'),('both','next'),('both','above')]:
        g=np.array([sum(v[ref]-v[model] for v in z) for z in bysheet.values()])
        boot=g[np.random.default_rng(33).integers(len(g),size=(10000,len(g)))].sum(axis=1)
        lo,hi=np.quantile(boot,[.025,.975])
        yield dict(model=model,baseline=ref,n=sum(r['n'] for r in rows),groups=len(rows),sheets=len(g),bits=round(float(g.sum()),3),
                   lo=round(float(lo),3),hi=round(float(hi),3),positive=int((g>1e-6).sum()),negative=int((g< -1e-6).sum()),
                   min_leave_one=round(float(g.sum()-g.max()),3))
def run():
    out=[];coefs=[];same=[];pairs=[]
    for c,join in [('ZL',False),('ZL',True),('IT',False),('RF',False)]:
        name=c+('_join' if join else '')
        data=matches(c,join);w,ix=indices(c,join)
        z=list(recent(data))
        for a in z:
            i=ix[a['page'],str(a['line']),a['j']]
            a['signed']=a['q']-int(w[i+1].text[0] in 'lr') if a['q']>=0 else 0
            a['next_role']=w[i+1].role if a['q']>=0 else ''
        for key in ('estimated_qy','actual_qy','fixed_qy'):
            bs=build(z,key)
            scores=fitted_gain(bs)
            for h in ['all',*'12345']:
                v=[r for r in scores if h in ('all',r['hand'])]
                if not v:continue
                if h!='all':coefs.append(dict(reading=name,field=key,held_out=h,q=round(v[0]['q'],3),overhead=round(v[0]['exposure'],3)))
                for g in summary(v):
                    out.append(dict(reading=name,field=key,hand=h,**g))
                    if h=='all' and (key=='estimated_qy' or g['model']=='both' and g['baseline']=='next'):print(name,key,*g.values())
        # Same-line first pair regardless of q or overhead. Do not choose on success.
        lines=defaultdict(list)
        for a in z:
            if a['q']>=0:lines[a['page'],a['line']].append(a)
        for line in lines.values():
            one=next(((a,b) for i,a in enumerate(line) for b in line[i+1:] if a['tail']==b['tail'] and a['sh']!=b['sh']),None)
            if not one:continue
            a,b=one
            s,d=one if a['sh'] else (b,a)
            pairs.append(dict(reading=name,page=a['page'],line=a['line'],hand=a['hand'],j1=a['j'],word1=a['text'],j2=b['j'],word2=b['text'],
                q_vote=s['q']-d['q'],above_vote=d['estimated_qy']-s['estimated_qy'],actual_vote=d['actual_qy']-s['actual_qy']))
    writecsv('prediction.csv',out);writecsv('weights.csv',coefs);writecsv('line_pairs.csv',pairs)
if __name__=='__main__':run()
