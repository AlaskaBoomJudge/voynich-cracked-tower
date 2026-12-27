"""Independent recount of tests 1-4 and attacks. Own code; takes only the raw answers, the key, sheets.json, measures.json, feats.json."""
import json,csv,itertools,os,warnings;import numpy as np;from scipy.stats import rankdata
warnings.simplefilter('ignore');A=os.path.dirname(os.path.abspath(__file__));H=os.path.dirname(A);R=os.path.dirname(H);out=[]
def say(*x):s=' '.join(map(str,x));out.append(s);print(s,flush=True)
SH=[s for s in json.load(open(R+'/oneline/sheets.json')) if s['g']=='A-plants' and s['k'][0]<'H'];KS=[s['k'] for s in SH];B=np.array([k[0] for k in KS]);FO=np.array([s['fol'] for s in SH]);IX=[np.where(B==b)[0] for b in 'ABCDEFG']
for b,ix in zip('ABCDEFG',IX):assert len(set(FO[ix].sum(1)))==1,b
PG=[f'f{l}{z}' for s in SH for l in s['fol'] for z in 'rv'];assert PG==[p for s in SH for p in s['pages']]
PERM={n:np.array(list(itertools.permutations(range(n)))) for n in(1,2,3,4)}
def exact(T):
    """T: one likeness table per booklet. True minus other, sheet weighted; exact p by building all sums"""
    N=sum(len(t) for t in T);tot=np.zeros(1);ob=0
    for t in T:
        n=len(t)
        if n<2:continue
        s=t[np.arange(n),PERM[n]].sum(1);v=n*(s/n-(t.sum()-s)/(n*n-n))/N;ob+=v[0];tot=(tot[:,None]+v[None]).ravel()
    return ob,(tot>=ob-1e-9).mean(),(ob-tot.mean())/tot.std()
def lik(V,ix=IX):
    """V [21,2,k] scaled over the 42 leaves; likeness = minus root mean square gap"""
    F=V.reshape(42,-1);F=((F-np.nanmean(F,0))/np.nanstd(F,0)).reshape(21,2,-1);return [-np.sqrt(np.nanmean((F[i,0][:,None]-F[i,1][None])**2,2)) for i in ix]
def out_of(T,U):
    f=lambda T:np.concatenate([(t-t.mean()).ravel() for t in T]);y=f(T);X=np.stack([f(u) for u in U],1);e=y-X@np.linalg.lstsq(X,y,rcond=None)[0];r=[];i=0
    for t in T:r.append(e[i:i+t.size].reshape(t.shape));i+=t.size
    return r,1-(e@e)/(y@y)
fm=lambda q:f'{q[0]:.3f} p {q[1]:.4f}'
def subs(T,g):return [t[np.ix_(g[i],g[i])] for t,i in zip(T,IX) if g[i].sum()>1]
def fb(P,name):
    """same measure, can it match the front of a leaf to its own back? P [42,2,k] pages; dealt inside booklet, half by half so tables stay the same size"""
    F=P.reshape(84,-1);F=((F-np.nanmean(F,0))/np.nanstd(F,0)).reshape(21,2,2,-1);T=[]
    for i in IX:
        for h in(0,1):
            j=i[~np.isnan(F[i,h]).all(2).any(1)];T.append(-np.sqrt(np.nanmean((F[j,h,0][:,None]-F[j,h,1][None])**2,2)))
    N=sum(len(t) for t in T);rg=np.random.default_rng(1);a=lambda pr:sum((t[np.arange(len(t)),p].sum()-(t.sum()-t[np.arange(len(t)),p].sum())/(len(t)-1)) for t,p in zip(T,pr))/N
    o=a([np.arange(len(t)) for t in T]);d=np.array([a([rg.permutation(len(t)) for t in T]) for _ in range(5000)]);return o,(1+(d>=o-1e-9).sum())/5001
KEY=json.load(open(H+'/key/key.json'))
for d in('gray','color'):
    for v in KEY[d].values():
        for c,x in v['codes'].items():s=SH[KS.index(x['sheet'])];assert s['fol']['XY'.index(c[0])]==x['leaf'] and v['booklet']==x['sheet'][0]
say('Leaf pairing in the key agrees with oneline/sheets.json; page numbers of each sheet add up to one constant per booklet.')
def table(f,d):
    J=json.load(open(f'{H}/answers/{f}.json'));T=[]
    for i in IX:
        n,cs=next((n,v['codes']) for n,v in KEY[d].items() if v['booklet']==B[i[0]]);C={x['leaf']:c for c,x in cs.items()};T.append(np.array([[J[n][C[a]+'|'+C[b]] for b in FO[i,1]] for a in FO[i,0]],float))
    return T
rk=lambda T:[(rankdata(t).reshape(t.shape)-1)/(t.size-1) for t in T];av=lambda *Q:[sum(t)/len(t) for t in zip(*Q)]
RW={k:table(k,k[:-2]) for k in('gray_1','gray_2','color_1','color_2')};G=av(rk(RW['gray_1']),rk(RW['gray_2']));C=av(rk(RW['color_1']),rk(RW['color_2']))
say('\n1. TEST 4 RECOUNT');say('gray',fm(exact(G)),'| color',fm(exact(C)))
def dbl(t):return t-t.mean(1,keepdims=True)-t.mean(0,keepdims=True)
num=np.array([int(k[1]) for k in KS]);kk=np.array(KS)
for n,T in(('gray',G),('color',C)):
    say(n,'raw score, leaf habits (row and column means) out:',fm(exact([dbl(t) for t in av(RW[n+'_1'],RW[n+'_2'])])));o=sorted([(exact(subs(T,~np.isin(kk,q)))[1],q) for q in itertools.combinations(KS,2)])[::-1][:3];say('  any two sheets out, worst:',[(q,round(p,4)) for p,q in o])
    o=sorted([(exact(subs(T,~np.isin(B,q)))[1],q) for q in itertools.combinations('ABCDEFG',2)])[::-1][:3];say('  any two booklets out, worst:',[(q,round(p,4)) for p,q in o])
    # is the best full matching of each booklet the true one?
    say('  booklets whose best full matching is the true one:',''.join(b for b,t in zip('ABCDEFG',T) if t.trace()>=t[np.arange(len(t)),PERM[len(t)]].sum(1).max()-1e-9))
    # exact p with same-distance-only comparison: true pair d against false pairs, slope of score on leaf distance among false pairs
    D=np.concatenate([(np.abs(FO[i,0][:,None]-FO[i,1][None]))[~np.eye(len(i),dtype=bool)] for i in IX]);y=np.concatenate([(t-t[~np.eye(len(t),dtype=bool)].mean())[~np.eye(len(t),dtype=bool)] for t in T]);say(f'  false pairs only: score against leaf distance r {np.corrcoef(D,y)[0,1]:.2f}')
    nx=np.concatenate([np.abs(num[i][:,None]-num[i][None])[~np.eye(len(i),dtype=bool)] for i in IX]);say(f'  false pairs: one sheet apart {y[nx==1].mean():.3f}, two {y[nx==2].mean():.3f}, three {y[nx==3].mean():.3f} (0 = mean false pair)')
say('\n2. TRAITS OF THE GRAY PICTURES (lines redrawn one pixel wide for shape traits)');F=json.load(open(A+'/feats.json'));M=json.load(open(H+'/measures.json'))
def pv(ks,D=F,f=None):
    L={p:np.concatenate([np.atleast_1d(D[p][k]) for k in ks]) for p in PG if p in D};n=len(next(iter(L.values())));return np.array([L.get(p,np.full(n,np.nan)) for p in PG]).reshape(42,2,n)
lf=lambda P:np.nanmean(P,1).reshape(21,2,-1);SET={'line thickness':['thick'],'fineness of detail':['fine'],'line directions':['orient'],'ink by height':['vert'],'width by height':['width'],'picture shape':['aspect'],'straight cut edge':['cutedge'],'plant size on the page (removed from deck)':['size'],'ALL SHAPE (fineness, directions, heights, widths, aspect)':['fine','orient','vert','width','aspect'],'SHAPE without fineness':['orient','vert','width','aspect']};TB={}
f=lambda T:np.concatenate([(t-t.mean()).ravel() for t in T]);cr=lambda T,U:np.corrcoef(f(T),f(U))[0,1]
for n,k in SET.items():
    P=pv(k);T=TB[n]=lik(lf(P));o,p=fb(P,n);say(f"  {n:58} partners {fm(exact(T))} | own front-back {o:.3f} p {p:.4f} | goes with helpers gray {cr(T,G):.2f}")
ink=lambda o,k:[np.log(o[k][0]),np.mean(o[k][1:4])] if o.get(k) else [np.nan]*2
def mv(g):return np.array([g(M[p]) for p in PG],float).reshape(42,2,-1)
W={'writing ink':mv(lambda o:ink(o,'writing')),'drawing ink':mv(lambda o:ink(o,'draw')),'skin':mv(lambda o:o['skin']),'paint':mv(lambda o:[np.nan if v is None else v for q in o['paint'] for v in q] if 'paint' in o else [np.nan]*24)}
for n,P in W.items():TB[n]=lik(lf(P));o,p=fb(P,n);say(f"  {n:58} partners {fm(exact(TB[n]))} | own front-back {o:.3f} p {p:.4f} | goes with helpers gray {cr(TB[n],G):.2f}, color {cr(TB[n],C):.2f}")
say('\n3. HELPERS WITH THINGS TAKEN OUT (straight line on likeness tables)');Sh='ALL SHAPE (fineness, directions, heights, widths, aspect)'
wh=['fine'];each=lambda k:[lik(lf(pv([k]))[...,[j]]) for j in range(pv([k]).shape[2])]
for n,U in(('line thickness',[TB['line thickness']]),('ink: thickness, writing, drawing',[TB[k] for k in('line thickness','writing ink','drawing ink')]),('ink and fineness',[TB[k] for k in('line thickness','writing ink','drawing ink','fineness of detail')]),('ink, fineness, skin, paint, plant size, cut edge',[TB[k] for k in('line thickness','writing ink','drawing ink','fineness of detail','skin','paint','plant size on the page (removed from deck)','straight cut edge')]),('shape without fineness only',[TB['SHAPE without fineness']])):
    for m,T in(('gray',G),('color',C)):
        r,q=out_of(T,U);e=exact(r);w=exact(T)[0]-e[0];say(f"  {m:5} minus {n:50} left {fm(e)} | removed {w:.3f} of {exact(T)[0]:.3f}; share of helper scores explained {q:.0%}; all would go if the controls were only {w/exact(T)[0]:.2f} reliable")
say('\n4. CUT EDGES (straight vertical cut, share of height with ink at the very side)');ce={p:F[p]['cutedge'][0] for p in F};say(' ',sorted(((round(v,2),p) for p,v in ce.items()))[::-1][:12])
g=~np.isin(kk,['A3','G1']);say('  gray without A3 and G1, whose leaves both show a sheared side:',fm(exact(subs(G,g))));g=g&(kk!='A1');say('  and without A1 (half-empty picture):',fm(exact(subs(G,g))))
say('\n5. PAINT AGAINST SKIN');P=TB['paint'];say('  paint',fm(exact(P)),'; skin',fm(exact(TB['skin'])),'; paint minus skin table',fm(exact(out_of(P,[TB['skin']])[0])),'; minus skin, writing and drawing ink',fm(exact(out_of(P,[TB['skin'],TB['writing ink'],TB['drawing ink']])[0])))
g=num!=1;say('  no outermost sheets: paint',fm(exact(subs(P,g))),'; paint minus skin',fm(exact(subs(out_of(P,[TB['skin']])[0],g))))
say('\n6. SHAPE QUESTIONS');Q='R1 R2 R3 S1 S2 S3 L1 L2 L3 L4 H1 H2 H3 D1 D2'.split();v=lambda x:np.nan if x.strip()=='?' else float(x)
AS={r['page']:[v(r[q]) for q in Q] for r in csv.DictReader(open(R+'/sheet_survey/plant_traits/first.csv',encoding='utf8'))};HE={}
for r in list(csv.reader(open(H+'/answers/shapes.csv')))[1:]:HE.setdefault(KEY['single'][r[0]],[v(x) for x in r[1:]])
X=[np.array([D.get(p,[np.nan]*15) for p in PG]).reshape(42,2,15) for D in(AS,HE)];X.append(np.nanmean(X,0));kp=[Q.index(q) for q in 'R1 R2 S2 S3 L1 L2 H2 H3 D1 D2'.split()];TS=lik(lf(X[2][...,kp]))
say('  helpers gray with shape answers r %.2f, color %.2f'%(cr(TS,G),cr(TS,C)))
for n,x in zip(('Astra','helper','both'),X):
    for m,k in(('10 kept',kp),('all 15',range(15))):
        o,p=fb(x[...,list(k)],'');say(f'  {n:6} {m}: partners {fm(exact(lik(lf(x[...,list(k)]))))} | own front-back {o:.3f} p {p:.4f}')
rg=np.random.default_rng(3);ps=[];
for _ in range(1500):
    k=rg.random(15)<.6
    if k.sum()>=4:ps.append(exact(lik(lf(X[2][...,k])))[1])
say(f'  1500 random question lists: median p {np.median(ps):.3f}, at or under .0125 {np.mean(np.array(ps)<=.0125):.1%}, smallest {min(ps):.4f}')
say('  Astra one question at a time, p:',' '.join(f"{q} {exact(lik(lf(X[0][...,[j]])))[1]:.3f}" for j,q in enumerate(Q) if q not in('L3','L4')))
allS=[s for s in json.load(open(R+'/oneline/sheets.json')) if s['g'] in('A-plants','B-plants') and s['k'][0]<'H' and len(s['fol'])==2 and all(p in AS for p in s['pages'][2:])]
lv=lambda s:[np.nanmean([AS.get(p,[np.nan]*15) for p in s['pages'][i:i+2]],0) for i in(0,2)]
Z=np.array([lv(s) for s in allS]);bb=np.array([s['k'][0] for s in allS]);sty=np.array([s['g'][0] for s in allS]);z=(Z-np.nanmean(Z,(0,1)))/np.nanstd(Z,(0,1));tt=lambda ks:[-np.sqrt(np.nanmean((z[i,0][:,None]-z[i,1][None])**2,2)) for q in ks for i in[np.where(q)[0]] if len(i)>1]
say(f'  Astra, all 15, {len(allS)} plant sheets A-G: styles mixed in a booklet',fm(exact(tt([bb==b for b in "ABCDEFG"]))),'; same style only',fm(exact(tt([(bb==b)&(sty==s) for b in "ABCDEFG" for s in "AB"]))))
say('\n7. POWER: how strong must a real shared habit be?')
def power(P,s,n=300):
    rg=np.random.default_rng(7);V=lf(P);sd=np.nanstd(V.reshape(42,-1),0);h=0
    for _ in range(n):
        x=V.copy()
        for i in IX:x[i,1]=x[i,1][rg.permutation(len(i))]
        u=rg.normal(size=(21,1,V.shape[2]))*sd*s;h+=exact(lik(x+u))[1]<=.0125
    return h/n
for n,P in(('shape questions',X[2][...,kp]),('redrawn shape without fineness',pv(SET['SHAPE without fineness'])),('paint',W['paint'])):say(f'  {n}:',' '.join(f'partner r {r}: {power(P,np.sqrt(r/(1-r))):.0%}' for r in(.1,.2,.3,.4,.5)))
open(A+'/attack.txt','w',encoding='utf8').write('\n'.join(out)+'\n')
