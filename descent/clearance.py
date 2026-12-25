"""Distinguish long downstrokes from close lines. No direct ink from the target in pitch estimation."""
from letters import *
def join():
    obs={(r['id'],r['upper'],r['side']):r for r in load() if r['near']}
    edge=[];reach=[]
    for a in read('spacing.csv'):
        if not a['gap']:continue
        for f in ['x','width','high','slope','pitch','gap','mad','residual']:a[f]=float(a[f])
        a['slot']='tight' if a['gap']<30 else 'mid' if a['gap']<35 else 'wide'
        edge.append(a)
        t=obs.get((a['id'],a['upper'],a['side']))
        if t is None or not keep(t):continue
        # y of the marker is the base of its loop. Estimate lower body center at that x.
        high=a['high']+a['slope']*(t['x']-a['x'])/a['width']
        err=t['y']-high-4
        dr=t['drop'];k=t['kind']
        reach.append(dict(**t,gap=a['gap'],pitch=a['pitch'],mad=a['mad'],both=int(a['both']),slot=a['slot'],
                      off=round(err,2),clear=a['gap']-4-dr,clear_box=round(a['pitch']-4-dr,2),
                      clear_head=round(a['gap']-4-dr-err,2),limited=min(dr,{'q':24,'y':19,'l':12}[k])))
    return edge,reach
def interact(rows,t,measure='gap',B=5000):
    # Linear-probability model of ch. Page by position fixed effects, adjusting
    # for four horizontal alignment bins. Contrast in slopes per 5px of pitch.
    groups=defaultdict(list)
    for r in rows:groups[r['page'],r['role']].append(r)
    blocks=defaultdict(lambda:np.zeros((6,7)))
    for g in groups.values():
        if len(g)<2:continue
        z=[]
        for a in g:
            b=float(a['letter']==t);x=(a[measure]-32)/5
            z.append([b,x,b*x,*[float(a['bin']==str(k)) for k in (1,2,3)],float(a['opening']=='ch')])
        d=np.asarray(z);d-=d.mean(0)
        blocks[g[0]['sheet']]+=d[:,:6].T@d
    vals=np.array(list(blocks.values()))
    def coef(z):return np.linalg.pinv(z[...,:6],rcond=1.e-7)@z[...,6:7]
    params=coef(vals.sum(0)).ravel()*100
    samps=vals[np.random.default_rng(44).integers(len(vals),size=(B,len(vals)))].sum(axis=1)
    lo,hi=np.quantile(coef(samps)[:,:,0]*100,[.025,.975],axis=0)
    return dict(n=len(rows),sheets=len(blocks),effect32=round(params[0],2),effect_lo=round(lo[0],2),effect_hi=round(hi[0],2),delta5=round(params[2],2),delta_lo=round(lo[2],2),delta_hi=round(hi[2],2))
def run():
    edge,reach=join();write('clearance.csv',reach);res=[];freq=[];ix=[]
    for t,side,ref in [('q','start','o'),('y','end','n'),('l','end','n')]:
        z=[r for r in reach if r['kind']==t];e=[a for a in edge if a['side']==side and a['letter'] in (t,ref)]
        for f in ['gap','pitch']:
            val=dict(kind=t,measure=f,**interact(e,t,f));ix.append(val);print(*val.values())
        for slot in ['tight','mid','wide']:
            v=[a for a in e if a['slot']==slot]
            rec=dict(kind=t,bin=slot,**matched(v,t,'ch','page role'))
            freq.append(rec);print(t,slot,rec['obs'],rec['total'],rec['ref_obs'],rec['ref_total'],rec['points'],rec['lo'],rec['hi'])
        for f,sub in [('all',z),('quality',[r for r in z if r['both'] and r['mad']<=4 and abs(r['off'])<10]),('support',[r for r in z if r['peak']>=25 and r['shape']>.7])]:
            for target in ['ch','sh','tall','marked','benches']:
                for col in ['gap','drop','clear','clear_box','clear_head','capped','intercepts','pitch_control']:
                    func=lambda a:a[col]/5
                    key='page'
                    if col=='capped':func=lambda a:(a['gap']-4-a['limited'])/5
                    if col=='intercepts':func=lambda a:float(a['clear']<=10)
                    if col=='pitch_control':func=lambda a:a['drop']/5;key='page slot'
                    rec=dict(kind=t,subset=f,target=target,measure=col,**fit(sub,func,target,key))
                    res.append(rec)
                    if f=='all' and target=='ch':print(t,col,rec['n'],rec['points'],rec['lo'],rec['hi'])
    write('pitch_bins.csv',freq);write('interactions.csv',ix);write('clear_tests.csv',res)
if __name__=='__main__':run()
