"""All uncertainty calculations resample physical sheets, not artificial overlaps."""
from geometry import *
from functools import lru_cache
@lru_cache(None)
def weights(n):
    return np.random.default_rng(83177+n).multinomial(n,[1/n]*n,size=6000)
def summary(t,x,y,scale=100):
    if not t:return {}
    groups=keys(t,'sheet')
    a=np.array([[len(g),sum(x(b) for b in g),sum(y(b) for b in g)] for g in groups.values()])
    def diff(a):return scale*(a[...,1]-a[...,2])/a[...,0]
    u=a.sum(0)
    lo,hi=np.quantile(diff(weights(len(a))@a),[.025,.975]) if len(a)>=3 else [np.nan,np.nan]
    return dict(n=len(t),sheets=len(a),observed=number(u[1]),expected=number(u[2]),diff=number(diff(u)),
                lo=number(lo),hi=number(hi),above=int(sum(a[:,1]>a[:,2]+1e-5)),below=int(sum(a[:,1]<a[:,2]-1e-5)))
def readp(name):
    out={}
    for a in read(name):
        out[a['case'],a['mode'],a['placement']]={k:float(a[k]) for k in ['p','R','L','B','L1','L3','R1','R3']}
    return out
def byhand(t):
    for h in ['all','2','3']:yield h,[a for a in t if h=='all' or a['hand']==h]
def probs(a,k=''):
    u=a['R'+k];v=a['L'+k];return u/(u+v) if u+v>0 else .5
def score(rows,z):
    outs=[];perf=[];classif=[];pred=[]
    samples={'main':lambda a:a['clean'],'both':lambda a:a['clean'] and a['bands'],'bands':lambda a:a['bands'],
             'extra':lambda a:a['bands'] and not a['initial'],'quality':lambda a:a['initial'],'all':lambda a:True,
             'high':lambda a:a['clean'] and a['high'],'agree':lambda a:a['clean'] and a['agree'],'single':lambda a:a['clean'] and not a['other']}
    def check(t):
        n=len(t)
        if n<1:return {}
        def correct(a):
            return int(a['R']!=a['L'] and (a['zone']=='R')==(a['R']>a['L']))
        return dict(**summary(t,correct,lambda a:int(a['zone']=='R')),
                    ties=sum(a['R']==a['L'] for a in t),left=sum(a['zone']=='L' and correct(a) for a in t),
                    right=sum(a['zone']=='R' and correct(a) for a in t),
                    by_head=sum((a['dist']>0)==(a['zone']=='R') for a in t))
    for mode in ['normal','alternate','dark','pale']:
        for name,q in samples.items():
            sample=[dict(a,**z[a['case'],mode,'real']) for a in rows if q(a)]
            for hand,g in byhand(sample):
                for k in ['all','q','y','t','k']:
                    grp=[a for a in g if k=='all' or k in (a['kind'],a['letter'])]
                    if not grp:continue
                    for outcome in (['firm','visual','strong'] if name=='main' else ['firm']):
                        who=dict(mode=mode,sample=name,hand=hand,subset=k,outcome=outcome)
                        sub=[a for a in grp if a[outcome]]
                        lr=[a for a in sub if a['zone'] in 'LR']
                        if lr:
                            perf.append(dict(**who,**check(lr)))
                        for key in ['p','R','L','B']:
                            def actual(a):return int(a[outcome] and (key=='p' or a['zone']==key))
                            outs.append(dict(**who,where=key,**summary(grp,actual,lambda a:a[key])))
                        if not sub:continue
                        for tol in ['','1','3']:
                            if tol and (k!='all' or name not in ['main','both']):continue
                            for key in ['LR','middle']:
                                if key=='LR':
                                    vals=[a for a in lr if a['R'+tol]+a['L'+tol]>0]
                                    if not vals:continue
                                    ans=summary(vals,lambda a:int(a['zone']=='R'),lambda a:probs(a,tol))
                                else:
                                    vals=[a for a in sub if a['p']>0]
                                    if not vals:continue
                                    ans=summary(vals,lambda a:int(a['zone']=='B'),lambda a:1-(a['R'+tol]+a['L'+tol])/a['p'])
                                classif.append(dict(**who,zone=key,radius=tol or '2',**ans))
    v=[a for a in rows if a['clean']]
    for a in rows:
        j=a['case'];m=z[j,'normal','real'];swap=z[j,'alternate','real']
        pred.append(dict(**a,**m,side='tie' if m['R']==m['L'] else ('R' if m['R']>m['L'] else 'L'),
                         other_hand=swap['p'],other_R=swap['R'],other_L=swap['L']))
    save('prediction',pred);save('residuals',outs);save('side',perf);save('conditional',classif)
def shift(rows,z,src):
    comp=[]
    for placement in ['face','type','prior','word','sheet','oval','j1','j2','j4','j6','j8','j12']:
        for hand,g in byhand(rows):
            grp=[a for a in g if (a['case'],'normal',placement) in z]
            if not grp:continue
            for key in ['p','R','L','B']:
                comp.append(dict(sample=src,hand=hand,placement=placement,where=key,
                                 **summary(grp,lambda a:z[a['case'],'normal','real'][key],lambda a:z[a['case'],'normal',placement][key])))
    return comp
def angles():
    out=[]
    excl=set((here/'bands_exclude.txt').read_text().split())
    for (match,level,test),g in keys(read('slopes'),'match level test').items():
        for hand,grp in byhand(g):
            for sub,var in [('all',lambda a:1),('both',lambda a:a['case'] not in excl)]:
                v=[a for a in grp if var(a)]
                if not v:continue
                for k in 'one two three parallel both error'.split():
                    out.append(dict(match=match,level=level,test=test,hand=hand,sample=sub,metric=k,
                                    **summary(v,lambda a:float(a[k]),lambda a:float(a[k+'0']),1 if k=='error' else 100)))
    save('angle_tests',out)
if __name__=='__main__':
    t=candidates(True)
    z=readp('expectations')
    score(t,z)
    s=shift([a for a in t if a['clean']],z,'main')
    s+=shift([a for a in t if a['bands']],readp('bands_expectations'),'bands')
    save('displacements',s)
    angles()
