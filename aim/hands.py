"""Do the hands have different excesses after standardizing to common conditions?"""
from results import *
def compare(t,match,y,kind='actual'):
    eligible=[g for g in keys(t,match).values() if len(set(a['hand'] for a in g))==2]
    if not eligible:return
    arrays=[];ns=[]
    for hand in ['2','3']:
        sheets=sorted(set(a['sheet'] for g in eligible for a in g if a['hand']==hand))
        n=len(sheets);ns.append(n)
        v=np.zeros((n,len(eligible),2))
        for i,g in enumerate(eligible):
            for a in g:
                if a['hand']==hand:v[sheets.index(a['sheet']),i,:]+=[1,y(a)]
        w=np.vstack((np.ones(n),np.random.default_rng(2156+int(hand)).multinomial(n,[1/n]*n,6000)))
        arrays.append((w@v.reshape(n,-1)).reshape(-1,len(eligible),2))
    m,t=arrays
    a=m[:,:,0];b=t[:,:,0]
    q=1/np.maximum(1,a+b)
    denom=(a*b*q).sum(1);s=denom>0
    v2=100*(m[:,:,1]*b*q).sum(1)[s]/denom[s];v3=100*(t[:,:,1]*a*q).sum(1)[s]/denom[s]
    lo,hi=np.quantile((v3-v2)[1:],[.025,.975])
    return dict(groups=len(eligible),n=sum(map(len,eligible)),sheets2=ns[0],sheets3=ns[1],h2=number(v2[0]),h3=number(v3[0]),
                diff=number(v3[0]-v2[0]),lo=number(lo),hi=number(hi),valid=len(v2)-1)
def differences():
    v=[a for a in read('../touch/readings') if a['hand'] in '23']
    p=index('prediction')
    out=[]
    for name,select in [('original',lambda a:True),('main',lambda a:p.get(a['id'],{}).get('clean')=='1'),
                       ('bands',lambda a:p.get(a['id'],{}).get('bands')=='1'),('agree',lambda a:a['agree']=='1')]:
        for t in ['firm','visual']:
            g=[a for a in v if select(a) and a[t]=='1']
            for match in ['','kind letter','kind letter short','kind letter short side']:
                for y in ['middle','right','lateral_R']:
                    grp=[a for a in g if a['zone']!='B' or y!='lateral_R']
                    out.append(dict(sample=name,outcome=t,area=y,match=match or 'none',**compare(grp,match,lambda a:int(a['zone']==('B' if y=='middle' else 'R')))))
    save('hand_comparison',out)
    results=[]
    for hand,g in byhand(v):
        if hand=='all':continue
        for pos in ['','kind','letter','kind letter']:
            for k,items in keys(g,pos).items():
                for y in ['firm','visual']:
                    f=[a for a in items if a[y]=='1'];z=Counter(a['zone'] for a in f)
                    results.append(dict(hand=hand,match=pos or 'all',value=' '.join(k),reading=y,n=len(f),L=z['L'],B=z['B'],R=z['R']))
    save('locations_by_hand',results)
def metrics():
    rows=read('prediction')
    out=[]
    for name in ['clean','bands']:
        g=[a for a in rows if a[name]=='1']
        for h,t in byhand(g):
            for method in ['firm','visual','confirmed']:
                keep=[a for a in t if method!='confirmed' or a['status'] in ('apart','bridge')]
                for bin_label,group in [('all',keep),('q',[a for a in keep if a['kind']=='q']),('y',[a for a in keep if a['kind']=='y'])]+[(str(i),[a for a in keep if i<=float(a['p'])*5<i+1 or i==4 and float(a['p'])==1]) for i in range(5)]:
                    if not group:continue
                    def obs(a):return int(a['visual' if method=='visual' else 'firm'])
                    good=[a for a in group if obs(a)];bad=[a for a in group if not obs(a)]
                    auc=np.mean([.5+.5*np.sign(float(a['p'])-float(b['p'])) for a in good for b in bad]) if good and bad else float('nan')
                    out.append(dict(sample=name,hand=h,outcome=method,bin=bin_label,n=len(group),touch=len(good),
                                    expected=number(sum(float(a['p']) for a in group)),auc=number(auc)))
    save('calibration',out)
if __name__=='__main__':differences();metrics()
