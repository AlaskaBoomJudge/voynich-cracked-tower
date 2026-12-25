"""Find the recorded seam of a circular text using paragraph spellings only."""
from sides import *
import locate
from breaks import Edge
def sample_lines(code,join):
    body=rawbody(code)
    for p in paragraphs(records(code)):
        for r in p[1:]:
            if '<->' in body[loc(r)]:continue
            if r.hand=='4':continue
            ts=r.words(not join)
            if len(ts)<4 or not all(map(ok,ts)):continue
            yield circle(r,ts)
def circle(r,ts):
    # Position is used only for scoring. No position feature goes to classifier.
    return [Edge(r.page,r.locus,r.hand,i,len(ts),ts[i-1],ts[i],'gap' if i==0 else 'plain',False) for i in range(len(ts)) if ok(ts[i-1]) and ok(ts[i])]
def testcases(code,join=False):
    for r in records(code):
        if r.kind not in ('C','L','R'):continue
        ts=r.words(not join)
        if len(ts)<(5 if r.kind=='C' else 2) or not ok(ts[0]) or not ok(ts[-1]):continue
        g=circle(r,ts)
        if len(g)<(5 if r.kind=='C' else 2):continue
        yield r,all(map(ok,ts)),g
def rate(v):
    z=np.array(v)
    rnd=np.random.default_rng(635)
    # Each candidate position is equally likely under a uniformly placed seam.
    top=(rnd.random((19999,len(z)))<z[:,0]).sum(1)
    print(' N %d mean_options %.1f top1 %.2f vs %.2f top3 %.2f vs %.2f bits %.2f p+ %.5f'%(len(v),z[:,5].mean(),z[:,1].sum(),z[:,0].sum(),z[:,3].sum(),z[:,2].sum(),z[:,4].mean(),(1+sum(top>=z[:,1].sum()-1e-9))/20000))
def evaluate(code,join=False,save=False):
    training=list(sample_lines(code,join));gaps=list(locate.candidates(code,join))
    test=list(testcases(code,join))
    print(code,join,'training',len(training),'gap lines',len(gaps))
    exported=[]
    for label,train,k in [('ordinary',training,'ESCW'),('left',training,'E'),('right',training,'S'),('drawing',gaps,'ESCW')]:
        if (code!='ZL' or join) and label!='ordinary':continue
        preds=locate.fit(train,[g for r,v,g in test],k);print(label)
        groups=defaultdict(list)
        for (r,v,g),ps in zip(test,preds):
            assert g[0].tag=='gap' and sum(e.tag=='gap' for e in g)==1
            h=sum(ps>ps[0]+1e-10);t=sum(abs(ps-ps[0])<=1e-10)
            credit=lambda m:min(1,max(0,m-h)/t)
            n=len(ps);val=[1/n,credit(1),min(n,3)/n,credit(3),math.log2(n*ps[0]),n]
            groups[r.kind].append(val)
            if v:groups[r.kind+'clean'].append(val)
            if r.kind=='C':
                groups['circle_'+r.section].append(val)
                if v:groups['circle_clean_'+r.section].append(val)
                j=int(np.argmax(ps));new=g[j]
                exported.append([label,*loc(r),r.section,int(v),n,g[0].a,g[0].b,int(h)+1,int(t),round(float(ps[0]),6),new.pos+1,new.a,new.b,round(float(ps[j]),6)])
        for name in ('C','Cclean','circle_Z','circle_A','circle_C','circle_clean_Z','Lclean','Rclean'):
            if groups[name]:print(name,end='');rate(groups[name])
    if save:
        with (root/'rings.csv').open('w',newline='') as f:
            w=csv.writer(f);w.writerow(['model','page','locus','section','all_readable','candidates','last','first','rank','ties','probability','prediction_word','before','after','best_probability'])
            w.writerows(exported)
def endings(code,join=False):
    c=defaultdict(Counter)
    for r in records(code):
        if r.kind not in 'LCR':continue
        ts=r.words(not join)
        for i,w in enumerate(ts):
            if not ok(w) or not w.removesuffix('y').endswith(('r','l','s')):continue
            for section in (r.section,'*'):
                for role in ('all','multi' if len(ts)>1 else 'single'):
                    c[r.kind,section,role,i==len(ts)-1][w.endswith('y')]+=1
    for kind in 'LCR':
        for sec in ('*ZPBAC' if code=='ZL' and not join else '*'):
            for role in (('all','multi') if kind=='L' else ('all',)):
                z=[c[kind,sec,role,i] for i in (False,True)]
                if any(z):print('ending',code,join,kind,sec,role,*['%d/%d'%(t[True],t.total()) for t in z])
if __name__=='__main__':
    for code in ('ZL','IT','RF'):
        endings(code);evaluate(code,save=code=='ZL')
    endings('ZL',True);evaluate('ZL',True)
