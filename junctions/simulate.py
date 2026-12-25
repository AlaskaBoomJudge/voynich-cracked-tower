"""Compare four ways to sample complete lines from the opposite sheets' vocabulary."""
from boundaries import *
import random
from bisect import bisect_right
from itertools import accumulate
from math import log2

@lru_cache(None)
def head(w):
    for pre in ('qo','o','y',''):
        if w.startswith(pre) and len(w)>len(pre) and w[len(pre)] in 'ktpf':return pre+'G'
    for pre in ('qo','o','da','a','ch','sh','d','y','l','s','r'):
        if w.startswith(pre):return pre
    return '*'
names='a da o qo G yG oG qoG ch sh d y l s r *'.split()
coarse=[['a','da'],['o','qo'],['G','yG','oG','qoG']]+[[k] for k in names[8:]]
classes={k:i for i,g in enumerate(coarse) for k in g}
@lru_cache(None)
def tail(w):
    x=end(w)
    return x if x in ('y','l','n','r','s','o','d') else '*'
def side(w):
    return 'q' if w.startswith('qo') else 'o' if w.startswith('o') else '-'
def slot(i,n):return 0 if not i else 1 if i==1 else 3 if i==n-1 else 2
def norm(a):return a/a.sum()

class Model:
    def __init__(self,train):
        self.bank=defaultdict(list);self.count=defaultdict(lambda:np.zeros(len(names)))
        self.codes=defaultdict(lambda:np.zeros(2));self.memo={}
        for v in train:
            for i,w in enumerate(v.t):
                if not ok(w):continue
                z=head(w);s=slot(i,len(v.t))
                for h in [v.r.hand,'all']:
                    for pos in [s,-1]:
                        self.bank[h,pos,z].append(w)
                        self.count[h,pos][names.index(z)]+=1
                    if i==0 and v.prev and side(w)!='-':
                        for f in [side(v.prev),'any']:self.codes[h,f][int(side(w)=='q')]+=1
                    if i and s!=3 and ok(v.t[i-1]):
                        for e in [tail(v.t[i-1]),'any']:self.count[h,'links',e][names.index(z)]+=1
                        if v.t[i-1].startswith('sh'):
                            self.count[h,'sh',tail(v.t[i-1])][names.index(z)]+=1
    def distribution(self,h,s,e,mode):
        key=h,s,e,mode
        if key in self.memo:return self.memo[key]
        # Smoothed position distribution, then adjust by the previous ending.
        c=self.count
        common=norm(c['all',s]+.5)
        p=norm(c[h,s]+15*common)
        q=p.copy()
        if s and mode!='base':
            def conditional(e):
                return norm(c[h,'links',e]+20*norm(c['all','links',e]+1))
            sh=e.startswith('sh:')
            if sh:e=e[3:]
            odds=conditional(e)/conditional('any')
            if sh:
                ref=norm(c['all','links',e]+1)
                adj=norm(c['all','sh',e]+60*ref)
                odds*=adj/ref
            q=norm(p*odds)
            if mode=='prefix':
                for g in coarse:
                    idx=[names.index(z) for z in g]
                    q[idx]*=p[idx].sum()/q[idx].sum()
        if s==0 and mode in ('vertical','extra') and e!='none':
            target=norm(self.codes[h,e]+8*norm(self.codes['all',e]+1))
            ix=[[names.index(w) for w in g] for g in (('o','oG'),('qo','qoG'))]
            mass=sum(p[i].sum() for i in ix)
            for t,i in enumerate(ix):q[i]*=mass*target[t]/p[i].sum()
        cum=list(accumulate(q));cum[-1]=1.
        self.memo[key]=q,cum
        return q,cum

    def sample(self,test,mode,rng):
        out=[];top={}
        for v in test:
            line=[];h=v.r.hand
            for i in range(len(v.t)):
                s=slot(i,len(v.t))
                e=tail(line[-1]) if i else top.get((v.pid,v.pos-1),'none')
                if i and mode=='extra' and line[-1].startswith('sh'):e='sh:'+e
                _,cum=self.distribution(h,s,e,mode)
                z=names[bisect_right(cum,rng.random())]
                pool=self.bank[h,s,z] or self.bank[h,-1,z] or self.bank['all',s,z] or self.bank['all',-1,z]
                line.append(rng.choice(pool))
            top[v.pid,v.pos]=side(line[0]);out.append(line)
        return out

def loss(model,xs):
    values=[]
    for v,j,a,b in links(xs):
        i=names.index(head(b));e=tail(a);g=coarse[classes[head(b)]]
        r=[]
        for mode in ('base','prefix','local','extra'):
            if mode=='extra' and a.startswith('sh'):e='sh:'+e
            p=model.distribution(v.r.hand,1 if j==1 else 2,e,mode)[0]
            r.extend([-log2(p[i]),-log2(sum(p[names.index(z)] for z in g))])
        values.append(r)
    return values

def metric(xs,lines):
    top={};n=Counter();d=Counter()
    def record(k,x):d[k]+=1;n[k]+=int(x)
    for v,t in zip(xs,lines):
        f=side(t[0]);g=top.get((v.pid,v.pos-1),'-')
        if f!='-' and g!='-':record('vertical_flip',f!=g)
        top[v.pid,v.pos]=f
        record('bench2',B(t[1]))
        record('bench5',B(t[4]))
        if B(t[1]):record('q3_after_'+start(t[1]),t[2].startswith('q'))
        for i,(a,b) in enumerate(zip(t,t[1:-1])):
            x=end(a)
            if b.startswith(('a','da')) and a!='y' and x in ('y','r','s'):
                record('d_rule',(x=='y')==b.startswith('d'))
            if side(b)!='-' and a!='y' and x in ('y','l','r','n'):
                record('q_rule',(x=='y')==b.startswith('q'))
            if x=='n':record('k_after_n',b.startswith('k'))
            if x=='y':record('a_after_y',b.startswith('a'))
            if x=='r':record('a_after_r',b.startswith('a'))
            record('repeat',a==b)
            record('edit1',a!=b and within_one_edit(a,b))
            if i:record('lag2_repeat',t[i-1]==b)
    return {k:100*n[k]/d[k] for k in d}

def run(xs,reps=40):
    models=[];losses=[]
    for h in (0,1):
        train=[v for v in xs if v.half!=h]
        assert not {v.sheet for v in train}&{v.sheet for v in xs if v.half==h}
        model=Model(train)
        test=[v for v in xs if v.half==h]
        models.append((model,[v for v in test if all(map(ok,v.t))]))
        a=loss(model,test);losses+=a
        print('test',h,'n',len(a),'bits fine and coarse for base, prefix, local, extra',np.round(np.mean(a,axis=0),5))
    z=np.mean(losses,axis=0)
    print('pooled n',len(losses),'bits',np.round(z,5),'gain from within families, across families, total',np.round([z[0]-z[2],z[1]-z[5],z[0]-z[4]],5))
    tested=[v for model,ss in models for v in ss]
    real=metric(tested,[v.t for v in tested]);print('clean lines',len(tested),'sims per mode',reps)
    print('percent, real, then simulation median [5th,95th]')
    modes=['base','prefix','local','vertical','extra']
    draws={}
    with (dest/'synthetic.txt').open('w',encoding='utf8') as f:
        f.write('ARTIFICIAL TEXT. Sample 1 of each model. Training words from opposite sheets. Row order follows the test layout.\n')
        for mode in modes:
            sims=[]
            for k in range(reps):
                rng=random.Random(531+k)
                lines=[t for model,ss in models for t in model.sample(ss,mode,rng)]
                sims.append(metric(tested,lines))
                if not k:
                    f.write('\nMODEL '+mode+'\n')
                    for v,row in zip(tested,lines):f.write('synthetic '+v.pid+' line '+str(v.pos+1)+' | '+' '.join(row)+'\n')
            draws[mode]=sims
    print('metric real',*modes)
    with (dest/'simulations.csv').open('w',newline='',encoding='utf8') as f:
        wr=csv.writer(f);wr.writerow(['mode','run',*real]);wr.writerow(['actual',0,*real.values()])
        for mode in modes:
            for k,sim in enumerate(draws[mode]):wr.writerow([mode,k+1,*[sim[k] for k in real]])
    for m in real:
        print(m,round(real[m],2),*['%.2f [%.2f, %.2f]'%tuple(np.percentile([s[m] for s in draws[mode]],[50,5,95])) for mode in modes])
if __name__=='__main__':run(rows())
