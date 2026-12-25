"""Is the intermediate word special after controlling the incoming and outgoing pairs?"""
from paths import *
def common(x,y):
    return next((i for i,(a,b) in enumerate(zip(x,y)) if a!=b),min(len(x),len(y)))
def run(ws,fn,mode='page',N=499,detail=True):
    seg=encode([w.segment for w in ws]);j=np.flatnonzero(seg[2:]==seg[:-2])+1
    text=[fn(w.text) for w in ws];v=list(map(units,text));ids=encode(text)
    # Shuffle only the right arm at a fixed centre, with additional matching on location.
    key=[(text[i],ws[i].page,*( (ws[i].role,) if mode=='role' else (ws[i].text,) if mode=='raw' else () )) for i in j]
    cnt=Counter(key);j=j[[cnt[k]>1 for k in key]];key=[k for k in key if cnt[k]>1]
    a,b,c=ids[j-1],ids[j],ids[j+1]
    length=np.array(list(map(len,v)));l=length[j]
    first=encode([s[0] for s in v]);last=encode([s[-1] for s in v])
    def arm(r):
        return tuple(np.array([common(v[i][::k],v[i+r][::k]) for i in j]) for k in (1,-1))
    ap,asuf=arm(-1);cp,csuf=arm(1)
    left=first[j-1];right=last[j-1];h=first[j];t=last[j]
    hc=first[j+1];tc=last[j+1];la=length[j-1];lc=length[j+1]
    names='backtrack same_head_after_switch same_tail_after_switch length_recovery splice_forward splice_reverse splice_any keep_head_twice keep_tail_twice'.split()
    def test(k,save=False):
        unequal=(a!=b)&(b!=c[k]);three=unequal&(a!=c[k])
        x,y=cp[k],csuf[k]
        f=three&(ap>x)&(y>asuf)&(ap+y>=l)
        r=three&(asuf>y)&(x>ap)&(asuf+x>=l)
        p=[unequal&(a==c[k]),(left!=h)&(left==hc[k]),(right!=t)&(right==tc[k]),(la!=l)&(la==lc[k]),f,r,f|r,three&(ap>0)&(x>0),three&(asuf>0)&(y>0)]
        if save:
            with (out/'turns.csv').open('w',newline='') as file:
                wr=csv.writer(file);wr.writerow(['start','hand','rawA','rawB','rawC','A','B','C',*names])
                for o,i in enumerate(j):
                    wr.writerow([ws[i-1].where(),ws[i].hand,*[w.text for w in ws[i-1:i+2]],*text[i-1:i+2],*[int(q[o]) for q in p]])
        return np.array([q.sum() for q in p])
    perm=draw(key,np.random.default_rng(883))
    label=('literal' if fn==str else 'reduced')+' '+mode+' triples '+str(len(j))
    obs=test(np.arange(len(j)),detail and mode=='page' and fn==core)
    sim=np.array([test(perm()) for _ in range(N)])
    summary(label,obs,sim,names)
    if detail:
        z=(obs-sim.mean(0))/np.maximum(.01,sim.std(0))
        null=np.max(np.abs((sim-sim.mean(0))/np.maximum(.01,sim.std(0))),1)
        print('within panel max abs z p',np.round([(1+(null>=abs(u)).sum())/(1+N) for u in z],4))
if __name__=='__main__':
    for fn in (str,core):
        for mode in ['page','role']+(['raw'] if fn==core else []):run(stream(),fn,mode,999)
    for code,join in [('ZL',True),('IT',False),('RF',False)]:
        print(code,join);run(stream(code,join),core,'page',399,False)
    for hand in ['1','2','3']:
        print('hand',hand);run([w for w in stream() if w.hand==hand],core,'page',399,False)
