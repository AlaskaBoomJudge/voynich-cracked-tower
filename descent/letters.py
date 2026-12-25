"""Which overhead letters and which lower openings show specific effects?"""
from reach import *
from scipy.stats import norm

def edge_data():
    env={tag(a['page'],a['line'],a['j']):a for a in readcsv(topdir/'crossings/contexts.csv')}
    wr={a['id']:a for a in read('words.csv')}
    candidates=defaultdict(list)
    for r in read('links.csv'):
        if not int(r['near']):continue
        other='upper_q' if r['side']=='end' else 'upper_y'
        a=env[r['id']]
        if int(a[other]):continue
        candidates[r['id'],r['side']].append(r)
    for vs in candidates.values():
        if len(vs)>1:continue
        r=vs[0];a=env[r['id']];b=wr[r['upper']];c=wr[r['prev']]
        yield dict(id=r['id'],upper=r['upper'],word=b['text'],lower=a['text'],page=a['page'],role=a['role'],hand=a['hand'],sheet=c['sheet'],prev=a['prev'],
            prior=a['prev'][-1],side=r['side'],letter=r['letter'],opening=start(a['text']),bin=int(np.clip(np.floor((float(r['dist'])+.12000001)/.06),0,3)),
            actual=float(r['actual']) if r['actual'] else 10.,dist=float(r['dist']))
def matched(rows,t,y,keys,seed=986,B=10000):
    gs=defaultdict(list)
    a=b=c=d=0
    for r in rows:
        v=event(r,y)
        if v is None:continue
        h=int(r['letter']==t)
        gs[tuple(r[k] for k in keys.split())].append((h,v,r['sheet']))
        if h:a+=v;b+=1
        else:c+=v;d+=1
    ng=nt=0
    blocks=defaultdict(lambda:np.zeros(4))
    for g in gs.values():
        n=len(g);m=sum(z[0] for z in g);k=sum(z[1] for z in g)
        if m==0 or m==n:continue
        both=sum(h*v for h,v,_ in g)
        ng+=int(0<k<n);nt+=n*int(0<k<n)
        blocks[g[0][2]]+=[both*(n-k-m+both)/n,(k-both)*(m-both)/n,both-m*k/n,m*(n-m)/n]
    pts=odds=lo=hi=pval=mn=mx=''
    if len(blocks)>2:
        u=np.array(list(blocks.values()))
        z=u.sum(0)
        pts=round(100*z[2]/z[3],2)
        if z[1]>0:odds=round(z[0]/z[1],3)
        if B:
            rng=np.random.default_rng(seed)
            boot=u[rng.integers(len(u),size=(B,len(u)))].sum(1)
            lo,hi=np.round(np.quantile(100*boot[:,2]/boot[:,3],[.025,.975]),2)
            use=u[:,2][abs(u[:,2])>1e-8];n=len(use)
            if n:
                sides=(np.arange(2**n)[:,None]>>np.arange(n))&1 if n<=14 else rng.integers(0,2,size=(B,n))
                mcn=np.sum(abs(((2*sides-1)*use).sum(1))>=abs(z[2])-1e-8)
                pval=round((mcn+int(n>14))/(len(sides)+int(n>14)),6)
                left=z-u;mn,mx=np.round([min(100*left[:,2]/left[:,3]),max(100*left[:,2]/left[:,3])],2)
    return dict(obs=a,total=b,ref_obs=c,ref_total=d,groups=ng,n=nt,sheets=len(blocks),odds=odds,points=pts,lo=lo,hi=hi,sign_p=pval,least=mn,most=mx)
def run():
    data=list(edge_data())
    write('edges.csv',data)
    out=[]
    def add(family,side,t,ref,target,keys,sub,sample='all'):
        stat=matched(sub,t,target,keys,B=30000 if family!='check' else 4000)
        out.append(dict(family=family,side=side,letter=t,reference=ref,target=target,match=keys,sample=sample,**stat,adjusted=''))
    for side,letters,ref in [('start',['q','y','l','ch','sh','d','tall','a','s','r'],'o'),('end',['y','l','r','s','m','o','d'],'n')]:
        for t in letters:
            v=[r for r in data if r['side']==side and r['letter'] in (t,ref)]
            add('up',side,t,ref,'ch','page role bin',v)
            if t in ['q','y','l','r','m','tall','sh','ch']:
                for key in ['page role','page role prior','page role prev','page role bin prior']:
                    add('check',side,t,ref,'ch',key,v)
                for h in ['1','2','3']:
                    add('check',side,t,ref,'ch','page role bin',[r for r in v if r['hand']==h],h)
            if (side,t) in [('start','q'),('end','y'),('end','l')]:
                for target in ['sh','tall','q','o','d','l','a','s','y','r']:
                    add('down',side,t,ref,target,'page role bin',v)
                    add('check',side,t,ref,target,'page role prior',v)
    for family in ['up','down']:
        rs=[a for a in out if a['family']==family]
        for r in rs:
            if r['sign_p']!='':r['adjusted']=round(min(1,len(rs)*r['sign_p']),5)
            print(*[r[k] for k in ('side','letter','target','obs','total','ref_obs','ref_total','n','odds','points','lo','hi','sign_p','adjusted')])
    write('letters.csv',out)
if __name__=='__main__':run()
