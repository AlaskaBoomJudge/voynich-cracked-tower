"""Exploratory alignment of the measured lower lean with nearby opportunities.
Analyze all positions before conditioning on the photographed outcome.
"""
from results import *
def run():
    rows=candidates(True)
    opts={}
    for a in rows:
        opts[a['case']]=[('real',a['dist'])]+[(str(d),a['dist']-d) for d in [-4,-2,-1,1,2,4]]
    sim=simulations(rows,opts,.34)
    q={(a['case'],a['placement']):a for a in sim}
    out=[];angular=[]
    for a in rows:
        j=a['case']
        for size in [1,2,4]:
            l=q[j,str(-size)];r=q[j,str(size)]
            a['delta'+str(size)]=r['p']-l['p']
        a['correct']=int((a['zone']=='R')==(q[j,'real']['R']>q[j,'real']['L']))
        a['lateral']=int(a['firm'] and a['zone'] in 'RL')
        angular.append(dict(**a,minus2=q[j,'-2']['p'],plus2=q[j,'2']['p']))
    save('angles',angular)
    for name,choose in [('main',lambda a:a['clean']),('both',lambda a:a['clean'] and a['bands']),('bands',lambda a:a['bands']),
                        ('high',lambda a:a['clean'] and a['high']),('agree',lambda a:a['clean'] and a['agree'])]:
        for kind in ['all','q','y']:
            for hand,t in byhand([a for a in rows if choose(a) and (kind=='all' or a['kind']==kind)]):
                for keys0 in ['page letter','page letter kind','page letter short','page letter pre']:
                    for size in [1,2,4]:
                        b=[];u='delta'+str(size)
                        for g in keys(t,keys0).values():
                            if len(g)<2:continue
                            for r in g:
                                other=np.mean([a['lean'] for a in g if a!=r])
                                # First order approximation to overlap gain from lean,
                                # continuing the fitted drift to 16 pixels above the body.
                                b.append(dict(sheet=r['sheet'],gain=(r['lean']-other)*(16/9)*r[u]/(2*size),
                                              positive=int((r['lean']-other)*r[u]>0),material=int(abs(r[u])>=.1)))
                        if not b:continue
                        out.append(dict(sample=name,kind=kind,hand=hand,match=keys0,step=size,
                                        towards=sum(r['positive'] for r in b if r['material']),clear=sum(r['material'] for r in b),
                                        **summary(b,lambda a:a['gain'],lambda a:0.)))
    save('tilt_checks',out)
    # How informative is actual lower drift when the resting positions were
    # already known? Use a centered linear shift as a descriptive diagnostic.
    # This is not a fitted trajectory of either individual stroke.
    g0=[a for a in rows if a['clean']]
    mods={}
    for g in keys(g0,'hand letter').values():
        for a in g:
            mu=np.mean([r['lean'] for r in g if r['sheet']!=a['sheet']])
            shift=(a['lean']-mu)*16/9
            mods[a['case']]=[('real',a['dist']),('tilt',a['dist']-shift),('reverse',a['dist']+shift)]
    alt=simulations(g0,mods,.34)
    z={(a['case'],a['placement']):a for a in alt}
    out=[]
    for a in g0:
        j=a['case'];t=dict(**a)
        for s in ['real','tilt','reverse']:
            u=z[j,s];t[s]=u['p'];t[s+'_R']=u['R'];t[s+'_L']=u['L'];t[s+'_side']='R' if u['R']>u['L'] else 'L' if u['R']<u['L'] else 'tie'
        out.append(t)
    save('tilt_cases',out)
if __name__=='__main__':run()
