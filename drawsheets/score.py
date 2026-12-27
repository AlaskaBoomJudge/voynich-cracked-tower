"""Scores tests 3 and 4 of FROZEN.md and reruns 1 and 2 from measures.json. All deals are counted, none sampled (except planted effects).
Choices the frozen text left open, fixed before the key was joined to any answer: '8 of each kind' = in each reader's answers;
'?' = missing; leaf = mean of its pages; test 4 ranks are taken inside each booklet table and scaled 0 to 1."""
import csv,warnings,itertools,functools
from measure import *
from scipy.stats import rankdata
warnings.simplefilter('ignore');A=H+'/answers';out=[]
def say(*x):
    out.append(' '.join(map(str,x)));print(out[-1],flush=True)
Q='R1 R2 R3 S1 S2 S3 L1 L2 L3 L4 H1 H2 H3 D1 D2'.split();KEY=json.load(open(H+'/key/key.json'));KS=np.array([s['k'] for s in SH]);BKL=np.array([k[0] for k in KS])
@functools.lru_cache(None)
def deals(ns):
    p=[np.array(list(itertools.permutations(range(n)))) for n in ns];g=np.indices([len(x) for x in p]).reshape(len(ns),-1)
    return [x[i] for x,i in zip(p,g)]
def ex(T,hold=False,full=False):
    if not T:return None
    x=stat(T,deals(tuple(len(t[0]) for t in T)),hold);n=x[1:];d=dict(diff=x[0],z=(x[0]-n.mean())/n.std(),p=(n>=x[0]-1e-9).mean(),sheets=sum(len(t[0]) for t in T),deals=len(n))
    if full:d['null']=n
    return d
def sub(T,use): 
    R=[]
    for ix,t in T:
        g=use[ix]
        if g.sum()>1:R.append((ix[g],t[np.ix_(g,g)]))
    return R
tab=lambda v,use=None:tables(v[:,0],v[:,1],use)
f3=lambda r:f"{r['diff']:7.3f} {r['p']:.4f}" if r else 'none'
num=np.array([int(k[1]) for k in KS])
def line(k,T,ref=None):
    a=ex(T);say(f"{k:36}{a['diff']:7.3f}{a['z']:7.2f}{a['p']:8.4f} | {f3(ex(T,True))} | {f3(ex(sub(T,num!=1)))} | {f3(ex(sub(T,num!=4)))}");return a
HEAD=f"{'':36}{'diff':>7}{'z':>7}{'p':>8} | distance held | no outermost   | no innermost   (diff, p)"
def grid(M,kind):
    G=[]
    for p in PAGES:
        o=M[p];d=o.get('draw');w=o['writing']
        G.append(nm(o['skin']) if kind=='skin' else np.concatenate([nm(x) for x in o['paint']]) if kind=='paint' and 'paint' in o else np.full(24,np.nan) if kind=='paint' else
                 np.array([np.log(d[0]),np.mean(d[1:4])]) if kind=='line' and d else np.array([np.log(w[0]),np.mean(w[1:4])]) if kind=='write' and w else np.full(2,np.nan))
    return np.array(G).reshape(21,2,2,-1)
leafv=lambda G:zs(np.nanmean(G,2).reshape(42,-1)).reshape(21,2,-1)
def netcorr(X,Y,b,rg):
    """correlation inside booklets, chance level by dealing taken off"""
    def c(X,Y):
        r=[]
        for j in range(X.shape[1]):
            x,y=X[:,j].copy(),Y[:,j].copy();g=~(np.isnan(x)|np.isnan(y))
            x,y,bb=x[g],y[g],b[g]
            for q in np.unique(bb):m=(x[bb==q].mean()+y[bb==q].mean())/2;x[bb==q]-=m;y[bb==q]-=m
            if len(x)>11 and x@x+y@y>0:r.append(2*(x@y)/(x@x+y@y))
        return np.mean(r)
    f=c(X,Y);f0=np.mean([c(X,Y[deal(b,rg)]) for _ in range(300)]);return f,f0,(f-f0)/(1-f0)
def deal(b,rg):
    o=np.arange(len(b))
    for q in np.unique(b):i=np.where(b==q)[0];o[i]=rg.permutation(i)
    return o
def pw(T,rg,N=2000):
    q=stat(T,perms([len(t[0]) for t in T],N,rg));return (1+(q[1:]>=q[0]-1e-9).sum())/(N+1)<=.0125
def power(v,s,n=400,copy=False):
    rg=np.random.default_rng(9);h=0
    for _ in range(n):
        x=v[:,0].copy();y=v[deal(BKL,rg),1]
        if copy:g=rg.random(y.shape)<s;y=np.where(g,x,y)
        else:u=s*rg.normal(size=x.shape);x=x+u;y=y+u
        z=zs(np.r_[x,y]);h+=pw(tables(z[:21],z[21:]),rg)
    return h/n
def powers(t,v,G,S=(0,.3,.4,.5,.6,.7,.8,1,1.25,1.5,2,3)):
    rg=np.random.default_rng(5);g=G.reshape(42,2,-1);fb=netcorr(g[:,0],g[:,1],np.repeat(BKL,2),rg);pr=netcorr(v[:,0],v[:,1],BKL,rg)
    w=[power(v,s) for s in S];ok=[s for s,x in zip(S,w) if x>=.8]
    say(f"{t}: front-back likeness net {fb[2]:.2f}; partner leaves net {pr[2]:.2f}");say('  found:','  '.join(f's={s}: {x:.0%}' for s,x in zip(S,w)),'| 80% from s =',ok[0] if ok else 'none',f"(partner correlation {ok[0]**2/(1+ok[0]**2):.2f})" if ok else '')
    r=max(0,fb[2]);r2=2*r/(1+r);s1,s2=(np.sqrt(q/(1-q)) for q in (r,r2))
    say(f"  medium effect: as coded in measure.py (correlation {r:.2f}, s {s1:.2f}) found {power(v,s1):.0%}; corrected for leaf = mean of two pages (correlation {r2:.2f}, s {s2:.2f}) found {power(v,s2):.0%}")
def resid(T,U):
    """take table(s) U out of table T, slope shared, booklet means out"""
    y=np.concatenate([(t-t.mean()).ravel() for _,t in T]);X=np.stack([np.concatenate([(t-t.mean()).ravel() for _,t in u]) for u in U],1);e=y-X@np.linalg.lstsq(X,y,rcond=None)[0];R=[];i=0
    for ix,t in T:R.append((ix,e[i:i+t.size].reshape(t.shape)));i+=t.size
    return R
cc=lambda T,U:np.corrcoef(np.concatenate([(t-t.mean()).ravel() for _,t in T]),np.concatenate([(t-t.mean()).ravel() for _,t in U]))[0,1]
if __name__=='__main__':
    # check of the shared statistic by a plain loop
    rg=np.random.default_rng(0);v=rg.normal(size=(21,2,3));T=tab(v);b=sum(len(i)*(np.trace(t)/len(i)-(t.sum()-np.trace(t))/(len(i)**2-len(i))) for i,t in T)/21;assert abs(b-ex(T)['diff'])<1e-9
    say(f"Deals counted: {ex(T)['deals']} (all). Pass: p <= .0125, one-sided.\n\nTESTS 1 AND 2 AGAIN, from measures.json\n"+HEAD)
    M=json.load(open(H+'/measures.json'));G={k:grid(M,k) for k in ('skin','paint','line','write')};L={k:leafv(g) for k,g in G.items()}
    for k,n in (('skin','skin alone'),('paint','TEST 1 paint'),('line','TEST 2 outline'),('write','writing on the same leaves')):line(n,tab(L[k]))
    a,s=(ex(tab(L[k]),full=True) for k in('paint','skin'));zz=[(np.r_[x['diff'],x['null']]-x['null'].mean())/x['null'].std() for x in(a,s)];d=zz[0]-zz[1];say(f"paint beats skin alone: z gap {d[0]:.2f}, p {(d[1:]>=d[0]-1e-9).mean():.4f}")
    a=ex(tab(L['paint'],(num!=1)&(num!=4)));say(f"middle sheets only (neither 1 nor 4): {a['sheets']} sheets, {a['deals']} deals, so the smallest p possible is {1/a['deals']:.3f}")
    # ---- test 3
    say('\nTEST 3 SHAPES');v=lambda x:np.nan if x.strip()=='?' else float(x)
    AS={r['page']:[v(r[q]) for q in Q] for r in csv.DictReader(open(R+'/sheet_survey/plant_traits/first.csv',encoding='utf8'))}
    rows=list(csv.reader(open(A+'/shapes.csv')))[1:];S=KEY['single'];bad=[r[0] for r in rows if len(r)!=16 or any(x not in('0','1','?') for x in r[1:])]
    say(f"rows {len(rows)} of {len(S)}, unknown codes {len({r[0] for r in rows}-set(S))}, malformed {len(bad)}; Astra has {sum(p in AS for p in PAGES)} of 84 pages, missing: {[p for p in PAGES if p not in AS]}")
    HE={};rep=[]
    for r in rows:
        p=S[r[0]];x=[v(q) for q in r[1:]]
        if p in HE:rep.append((p,int(np.sum(np.array(HE[p])!=np.array(x)))))
        else:HE[p]=x
    say('repeats, answers that differ (copied by the helper, so no check):',rep)
    PA=np.array([AS.get(p,[np.nan]*15) for p in PAGES]);PB=np.array([HE[p] for p in PAGES]);keep=[]
    say(f"{'':4}{'pages':>6}{'same':>7}{'yes agr':>9}{'kappa':>7}{'Astra yes':>11}{'helper yes':>12}  kept")
    for j,q in enumerate(Q):
        g=~np.isnan(PA[:,j]+PB[:,j]);x,y=PA[g,j],PB[g,j];n=g.sum();sm=(x==y).mean();pa=2*(x*y).sum()/max(x.sum()+y.sum(),1);e=x.mean()*y.mean()+(1-x.mean())*(1-y.mean());c=min(x.sum(),y.sum(),n-x.sum(),n-y.sum())
        k=sm>=.8 and pa>=.6 and c>=8;keep+=[j]*int(k);say(f"{q:4}{n:6}{sm:7.0%}{pa:9.2f}{(sm-e)/(1-e) if e<1 else 0:7.2f}{int(x.sum()):11}{int(y.sum()):12}  {'KEPT' if k else 'fails '+', '.join(w for w,z in(('80%',sm<.8),('yes .6',pa<.6),('8 each',c<8)) if z)}")
    say('kept:',[Q[j] for j in keep]);allq=list(range(15));gr=lambda P,c:P[:,c].reshape(21,2,2,-1);MN=np.nanmean([PA,PB],0)
    say('\n'+HEAD);TT={}
    if keep:
        TT['s']=tab(leafv(gr(MN,keep)));line('TEST 3 kept questions, two readers',TT['s']);line('  Astra alone, kept',tab(leafv(gr(PA,keep))));line('  helper alone, kept',tab(leafv(gr(PB,keep))))
    line('  all 15 questions, two readers',tab(leafv(gr(MN,allq))));line('  Astra alone, all 15',tab(leafv(gr(PA,allq))));line('  helper alone, all 15',tab(leafv(gr(PB,allq))))
    for j in keep:a=ex(tab(leafv(gr(MN,[j]))));say(f"  part {Q[j]}: diff {a['diff']:.3f} p {a['p']:.3f}")
    if keep:
        z=zs(MN[:,keep]).reshape(21,2,2,-1);say('  faces:','; '.join(f"{n} {f3(ex(tables(z[:,0,i],z[:,1,k])))}" for n,i,k in(('outer',0,1),('inner',1,0),('front-front',0,0),('back-back',1,1))))
        say('  true minus other by booklet:',' '.join(f"{b} {ex(sub(TT['s'],BKL==b))['diff']:.2f}" for b in 'ABCDEFG'))
    # ---- test 4
    say('\nTEST 4 FIND THE PARTNER')
    def tb(f,d):
        J=json.load(open(f'{A}/{f}.json'));T=[];miss=0;tot=0;K={v['booklet']:(n,v['codes']) for n,v in KEY[d].items()};extra=0
        for b in 'ABCDEFG':
            ix=np.where(BKL==b)[0];n,cs=K[b];c={(x['sheet'],k[0]):k for k,x in cs.items()};J[n]=J.get(n,{})
            t=np.array([[J[n].get(f"{c[KS[i],'X']}|{c[KS[j],'Y']}",np.nan) for j in ix] for i in ix],float);miss+=np.isnan(t).sum();tot+=t.size;extra+=len(J[n])-t.size;T.append((ix,t))
        x=np.concatenate([t.ravel() for _,t in T]);say(f"{f}: {tot-miss} of {tot} pairs, extra {extra}, range {np.nanmin(x):.0f}-{np.nanmax(x):.0f}, mean {np.nanmean(x):.1f}");return T
    rk=lambda T:[(ix,(rankdata(t).reshape(t.shape)-1)/(t.size-1)) for ix,t in T]
    av=lambda T,U:[(i,(t+u)/2) for (i,t),(_,u) in zip(T,U)]
    RW={k:tb(k,k[:-2]) for k in('gray_1','gray_2','color_1','color_2')};RK={k:rk(t) for k,t in RW.items()};g=av(RK['gray_1'],RK['gray_2']);c=av(RK['color_1'],RK['color_2'])
    def top(T):
        """leaves of the first half whose best-scored partner is the true one, ties shared"""
        return sum(float(r[i]==r.max())/(r==r.max()).sum() for _,t in T for i,r in enumerate(t))
    say('\n'+HEAD);line('TEST 4 gray, two helpers',g);line('  gray helper 1',RK['gray_1']);line('  gray helper 2',RK['gray_2']);line('  gray, raw scores averaged',av(RW['gray_1'],RW['gray_2']))
    line('beside it: color, two helpers',c);line('  color helper 1',RK['color_1']);line('  color helper 2',RK['color_2'])
    tl={k:sub(tab(L[k]),np.ones(21,bool)) for k in L}
    line('  gray, outline (test 2) taken out',resid(g,[tl['line']]));line('  color, paint (test 1) taken out',resid(c,[tl['paint']]));line('  color, paint and skin taken out',resid(c,[tl['paint'],tl['skin']]))
    a1=KS!='A1';line('  gray without sheet A1 (f1r blank)',sub(g,a1));line('  color without sheet A1',sub(c,a1))
    say('true partner is the top pick, of 21 (chance 7):',', '.join(f"{n} {top(t):.1f}" for n,t in(('gray',g),('gray 1',RK['gray_1']),('gray 2',RK['gray_2']),('color',c),('color 1',RK['color_1']),('color 2',RK['color_2']))))
    say(f"helpers agree (correlation inside booklets): gray {cc(RK['gray_1'],RK['gray_2']):.2f}, color {cc(RK['color_1'],RK['color_2']):.2f}, gray with color {cc(g,c):.2f}; gray with measured outline {cc(g,tl['line']):.2f}, color with measured paint {cc(c,tl['paint']):.2f}"+(f", gray with shapes {cc(g,TT['s']):.2f}, color with shapes {cc(c,TT['s']):.2f}" if keep else ''))
    for n,t in(('gray',g),('color',c)):
        say(f"{n}: by booklet",' '.join(f"{b} {ex(sub(t,BKL==b))['diff']:.2f}" for b in 'ABCDEFG'),'| leave one booklet out, p',' '.join(f"{b} {ex(sub(t,BKL!=b))['p']:.3f}" for b in 'ABCDEFG'));q=sorted(((ex(sub(t,KS!=k))['p'],k) for k in KS))[::-1][:3];say('  worst when one sheet is left out:',', '.join(f'{k} {p:.3f}' for p,k in q))
    say('\nPLANTED EFFECT, share found at p <= .0125 (400 runs each)');powers('Test 1 paint',L['paint'],G['paint']);powers('Test 2 outline',L['line'],G['line'])
    if keep:
        X=gr(MN,keep);powers('Test 3 shapes',leafv(X),X);say('  same, but the partner copies each kept answer with chance c:','  '.join(f'c={q}: {power(leafv(X),q,copy=True):.0%}' for q in(0,.1,.2,.3,.4,.5,.6,.8)))
    say('Test 4: partners dealt at random, then d points of 10 added to the true pairs of both helpers, before ranking')
    for n in('gray','color'):
        rg=np.random.default_rng(4);w=[]
        for d in(0,.5,1,1.5,2,2.5,3,4):
            h=0;tp=0
            for _ in range(400):
                P=[rg.permutation(len(i)) for i,_ in RW['gray_1']];pl=lambda T:rk([(i,t[:,p]+d*np.eye(len(i))) for (i,t),p in zip(T,P)]);T=av(pl(RW[n+'_1']),pl(RW[n+'_2']));h+=pw(T,rg);tp+=top(T)
            w.append(f"d={d}: {h/400:.0%} (top pick {tp/400:.0f})")
        say(f"  {n}:",'  '.join(w))
    r=[np.concatenate([np.diag(t) for _,t in RW[k]]).mean()-np.concatenate([t[~np.eye(len(t),dtype=bool)] for _,t in RW[k]]).mean() for k in RW];say('  seen, true minus other in points of 10:',dict(zip(RW,np.round(r,2).tolist())))
    open(H+'/score.txt','w',encoding='utf8').write('\n'.join(out)+'\n')
