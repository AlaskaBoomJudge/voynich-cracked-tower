"""Where does evidence for the persistent component collect? Keep each token's full local context attached."""
from states import *
from paths import draw
def check(ws,R,save):
    results=[]
    for h in '123':
        for k in (0,1):
            tr,te=([w for w in ws if w.half==u and w.hand==h] for u in [1-k,k])
            roster=[w for w,n in Counter(w.text for w in tr).most_common(32)]
            td=dataset(tr,roster);data=dataset(te,roster);X,y,_=data
            base=evaluate(train(td,0),te,data,0)
            _,a,b=min((train(td,1.,seed) for seed in [24,337]),key=lambda q:q[0])
            obs=np.arange(len(te));eta=X@a
            l,r=[np.log2(softmax(eta+sign*b,axis=1)[obs,y])-base for sign in (1,-1)]
            results+=list(zip(te,l,r))
    words=[v[0] for v in results];l,r=np.array([v[1:] for v in results]).T
    h=np.array([int(w.hand) for w in words]);n=len(h);sheet=encode([w.sheet for w in words]);N=sheet.max()+1
    wt=np.random.default_rng(432).multinomial(N,[1/N]*N,size=4999)
    def show(label,z):
        v=np.bincount(sheet,weights=z);den=np.bincount(sheet)
        ci=np.percentile((wt@v)/(wt@den),[2.5,97.5])*1000
        print('%16s %.3f [%.3f,%.3f]'%(label,1000*z.mean(),*ci),[round(float(1000*z[h==a].mean()),3) for a in (1,2,3)])
    results={}
    for key in ['segment','line','para','page']:
        # paragraph also resets at any omitted row
        q=encode(np.cumsum([w.before=='break' for w in words])) if key=='para' else encode([getattr(w,key) for w in words])
        ct=np.bincount(q)
        def delta(x,y):
            u=np.bincount(q,weights=x);v=np.bincount(q,weights=y)
            return np.logaddexp2(u,v)-1
        z=delta(l,r)
        results[key]=(z/ct)[q]
        show(key,results[key])
        if key=='segment':
            rng=np.random.default_rng(425);perm=draw([(w.page,w.role) for w in words],rng)
            def randomscore():
                t=perm();return delta(l[t],r[t])/ct
            sim=np.stack([randomscore() for _ in range(R)])
            rand=1000*(sim@ct)/n
            print('same page and role',round(float(rand.mean()),3),np.percentile(rand,[2.5,97.5]).round(3),'p+',round(float((1+(rand>=1000*z.sum()/n-1e-8).sum())/(R+1)),4))
            show('over regrouped',results[key]-sim.mean(0)[q])
    show('page - segment',results['page']-results['segment'])
    if save:
        prev=list(csv.DictReader(open(out/'states.csv')))
        assert all(x['start']==w.where() for x,w in zip(prev,words))
        assert abs(sum(float(x['constant'])-float(x['baseline']) for x in prev)-results['segment'].sum())<.001
if __name__=='__main__':
    for c,j in [('ZL',False),('IT',False),('RF',False),('ZL',True)]:
        print(c,j,flush=True);main=c=='ZL' and not j;check(stream(c,j),999 if main else 199,main)
