"""Own scoring of the four decks after FROZEN.md. python score.py KEYDIR (pages.pkl). One-sided, all deals inside booklets (front/back: 200,000 draws)."""
import sys,json,pickle,itertools,warnings
import numpy as np
from PIL import Image
from scipy.stats import rankdata,spearmanr
from scipy import ndimage as nd
warnings.simplefilter('ignore')
O=[]
def say(*x):O.append(' '.join(map(str,x)));print(O[-1],flush=True)
R='../';KEY=json.load(open('key/key.json'));SH={s['k']:s['fol'] for s in json.load(open(R+'oneline/sheets.json'))}
BK='ABCDEFG';dg=json.load(open(R+'drawsheets/key/key.json'))
# --- key check
bad=0;npic=0
for d in('lines','shadows','chopped'):
    al=[]
    for n,g in KEY[d].items():
        for c,v in g['codes'].items():
            npic+=1;f=SH[v['sheet']];bad+=not(v['sheet'][0]==g['booklet'] and v['leaf']==f['XY'.index(c[0])]);al.append(v['leaf'])
    bad+=len(al)!=42 or len(set(al))!=42
for n,g in KEY['frontback'].items():
    for c,v in g['codes'].items():npic+=1;bad+=not(v['leaf'] in SH[v['sheet']] and v['side']=='rv'['XY'.index(c[0])] and v['sheet'][0]==g['booklet'])
say(f'Key against oneline/sheets.json: {npic} pictures, {bad} disagreements.')
P=pickle.load(open(sys.argv[1]+'/pages.pkl','rb'));rd=lambda d,n,c:np.asarray(Image.open(f'decks/{d}/{n}/{c}.png'))
def leafpic(vs,g=90,HT=900):
    vs=[v for v in vs if v is not None];W=np.full((HT+80,sum(v.shape[1] for v in vs)+g*(len(vs)+1)),255,np.uint8);x=g
    for v in vs:W[40:40+HT,x:x+v.shape[1]]=v;x+=v.shape[1]+g
    return W
nb=0;t=0
for d,k in(('lines','line'),('shadows','shape'),('frontback','line')):
    for n,g in KEY[d].items():
        for c,v in g['codes'].items():
            ps=[f"f{v['leaf']}{z}" for z in(v.get('side') or 'rv')];a=leafpic([P[p][k] if P[p] else None for p in ps]);b=rd(d,n,c);t+=1;nb+=not(a.shape==b.shape and (a==b).all())
say(f'Pictures rebuilt from the page results the key names: {t}, not identical: {nb}. (Chopped cannot be rebuilt: random.)')
# --- tables: list per booklet of (rowleaf,colleaf,true index per row,scores)
def table(deck,f,key=KEY,ans='answers/'):
    J=json.load(open(ans+f+'.json'));T={};tot=0
    for n,g in key[deck].items():
        X=sorted((c for c in g['codes'] if c[0]=='X'),key=lambda c:g['codes'][c]['leaf']);same='leaf' if deck=='frontback' else 'sheet'
        Y=[next(y for y in g['codes'] if y[0]=='Y' and g['codes'][y][same]==g['codes'][x][same]) for x in X]
        t=np.array([[J[n][f'{x}|{y}'] for y in Y] for x in X],float);assert len(J[n])==t.size;tot+=t.size
        T[g['booklet']]=([g['codes'][x]['leaf'] for x in X],[g['codes'][y]['leaf'] for y in Y],t)
    say(f"  {f}: {tot} pairs, range {min(t.min() for *_,t in T.values()):.0f}-{max(t.max() for *_,t in T.values()):.0f}, mean {np.concatenate([t.ravel() for *_,t in T.values()]).mean():.2f}")
    return T
rk=lambda t:(rankdata(t).reshape(t.shape)-1)/(t.size-1)
def comb(*Ts):return {b:(Ts[0][b][0],Ts[0][b][1],np.mean([rk(T[b][2]) for T in Ts],0)) for b in BK if b in Ts[0]}
rng=np.random.default_rng(1);PM={n:np.array(list(itertools.permutations(range(n)))) for n in range(1,6)}
_c={}
def deals(ns,N=200000):
    if ns not in _c:
        if max(ns)<=5:g=np.indices([len(PM[n]) for n in ns]).reshape(len(ns),-1);_c[ns]=[PM[n][i] for n,i in zip(ns,g)]
        else:_c[ns]=[np.r_[np.arange(n)[None],np.argsort(rng.random((N,n)),1)] for n in ns]
    return _c[ns]
def dist(T):return [np.abs(np.subtract.outer(np.array(a),np.array(b))).astype(float) for a,b,_ in T.values()]
def stat(T,hold=False):
    """true minus other over all deals; first = as bound. hold: leaf distance in the same regression"""
    L=list(T.values());ns=tuple(len(t) for *_,t in L);D=deals(ns);W=sum(ns)
    if not hold:
        out=0
        for n,(a,b,t),p in zip(ns,L,D):s=t[np.arange(n),p].sum(1);out=out+n*(s/n-(t.sum()-s)/(n*n-n))
        return out/W
    m=len(D[0]);dd=dy=0;ii=sum(n-1 for n in ns);iy=np.zeros(m);id_=np.zeros(m)
    for n,(a,b,t),p,d in zip(ns,L,D,dist(T)):
        d=d-d.mean();y=t-t.mean();dd+=(d*d).sum();dy+=(d*y).sum();iy+=y[np.arange(n),p].sum(1);id_+=d[np.arange(n),p].sum(1)
    return (dd*iy-id_*dy)/(dd*ii-id_**2)
pv=lambda x:(x>=x[0]-1e-9).mean()
def r2(T,h=False):x=stat(T,h);return x[0],pv(x)
f2=lambda r:f'{r[0]:6.3f} {r[1]:.4f}'
def drop(T,leaf=(),bk=''):
    U={}
    for b,(a,c,t) in T.items():
        if b in bk:continue
        g=[i for i in range(len(a)) if a[i] not in leaf and c[i] not in leaf]
        if len(g)>1:U[b]=([a[i] for i in g],[c[i] for i in g],t[np.ix_(g,g)])
    return U
def top(T):return sum((r[i]==r.max())/(r==r.max()).sum() for *_,t in T.values() for i,r in enumerate(t))
def cc(T,U):
    x=np.concatenate([(t-t.mean()).ravel() for *_,t in T.values()]);y=np.concatenate([(U[b][2]-U[b][2].mean()).ravel() for b in T]);return np.corrcoef(x,y)[0,1]
say('\nReader files');A={}
for d in('lines','shadows','chopped','frontback'):
    for i in(1,2):
        if d=='frontback' and i==2:continue
        A[d+str(i)]=table(d,f'{d}_{i}')
C={d:comb(A[d+'1'],A[d+'2']) for d in('lines','shadows','chopped')};C['frontback']=comb(A['frontback1'])
G={'gray'+i:table('gray','gray_'+i,dg,R+'drawsheets/answers/') for i in '12'};C['gray']=comb(G['gray1'],G['gray2'])
POOR={('B513','Y40'):'r',('B380','X40'):'r',('B380','Y19'):'r',('B993','Y64'):'r',('B923','Y36'):'v',('B319','Y53'):'v',('B319','Y97'):'r',('B923','Y38'):'r',('B319','X20'):'v',('B411','X12'):'v',('B513','X25'):'v',('B655','X76'):'r',('B655','Y73'):'r'}
poor={KEY['lines'][n]['codes'][c]['leaf'] for n,c in POOR};poorp={f"{KEY['lines'][n]['codes'][c]['leaf']}{z}" for (n,c),z in POOR.items()}
say(f"\nLeaves with a poor page: {len(poor)}; sheets left without them: {sum(not(set(f)&poor) for k,f in SH.items() if k in {v['sheet'] for g in KEY['lines'].values() for v in g['codes'].values()})} of 21; pages {sorted(poorp)}")
say(f"\n{'':30}{'diff':>6} {'p':>6} |  dist. held  | without A1   | without poor | top pick\n(top pick by chance: 7 of 21 sheets, 7 of 41 leaves in front/back)")
def row(n,T):
    say(f"{n:30}{f2(r2(T))} | {f2(r2(T,True))} | {f2(r2(drop(T,(1,8))))} | {f2(r2(drop(T,poor)))} | {top(T):.1f}")
for d in('lines','shadows','chopped'):
    row(d.upper(),C[d]);[row(f'  reader {i} alone',comb(A[d+str(i)])) for i in(1,2)]
row('FRONT AND BACK (one reader)',C['frontback']);row('earlier gray',C['gray'])
def gap(a,b,f=lambda T:T):x=stat(f(C[a]))-stat(f(C[b]));return f2((x[0],pv(x)))
say('LINES MINUS CHOPPED',gap('lines','chopped'),'| without A1',gap('lines','chopped',lambda T:drop(T,(1,8))),'| without poor',gap('lines','chopped',lambda T:drop(T,poor)));say('shadows minus chopped (extra)',gap('shadows','chopped'));say('gray minus lines (extra)',gap('gray','lines'))
for d in C:
    T=C[d];say(f"{d}: by booklet",' '.join(f"{b} {stat({b:T[b]})[0]:.2f}" for b in T),'| one booklet out, p',' '.join(f"{b} {r2(drop(T,bk=b))[1]:.4f}" for b in T))
    un=[[l] for t in T.values() for l in t[0]] if d=='frontback' else [f for k,f in SH.items() if any(f[0] in t[0] for t in T.values())]
    q=sorted(((r2(drop(T,u))[1],tuple(u)) for u in un),reverse=True);say(f"   one {'leaf' if d=='frontback' else 'sheet'} out, p worst:",', '.join(f'{u} {p:.4f}' for p,u in q[:3]),'best:',f'{q[-1][1]} {q[-1][0]:.4f}')
q=sorted(((gap('lines','chopped',lambda T:drop(T,bk=b)),b) for b in BK),key=lambda x:x[0].split()[1],reverse=True);say('lines minus chopped, one booklet out:',', '.join(f'{b} {g}' for g,b in q))
say('\nAgreement inside booklets (correlation):',', '.join(f'{d} readers {cc(comb(A[d+"1"]),comb(A[d+"2"])):.2f}' for d in('lines','shadows','chopped')))
say('  '+', '.join(f'{a}-{b} {cc(C[a],C[b]):.2f}' for a,b in(('lines','gray'),('shadows','gray'),('chopped','gray'),('lines','shadows'),('lines','chopped'),('shadows','chopped'))))
def offd(T):return {b:(a,c,np.where(np.eye(len(t),dtype=bool),np.nan,t)) for b,(a,c,t) in T.items()}
def part(T,U,true):
    x=[];y=[]
    for b in T:
        t,u=T[b][2],U[b][2];e=np.eye(len(t),dtype=bool);m=e if true else ~e;x+=list(t[m]);y+=list(u[m])
    return spearmanr(x,y)
for d in('lines','shadows'):a,b=part(C[d],C['gray'],1),part(C[d],C['gray'],0);say(f'  {d}-gray, true pairs only {a[0]:.2f} (21), other pairs only {b[0]:.2f} (46)')
# front/back deck used for the sheet question
fb=KEY['frontback'];say('\nFRONT/BACK DECK, partner leaves (extra, same line pictures, one reader)')
S2={};mm=[]
for b,(a,c,t) in C['lines'].items():
    ra,rc,ft=C['frontback'][b];g=[i for i in range(len(a)) if a[i] in ra and c[i] in ra];x=[ra.index(a[i]) for i in g];y=[ra.index(c[i]) for i in g]
    S2[b]=([a[i] for i in g],[c[i] for i in g],(ft[np.ix_(x,y)]+ft[np.ix_(y,x)].T)/2);mm.append((np.diag(ft).mean(),len(ft)))
q=sum(m*n for m,n in mm)/sum(n for _,n in mm);say(f"  front of one leaf against back of its partner, minus the other pairs across the halves, all deals: {f2(r2(S2))} | distance held {f2(r2(S2,True))} | top pick {top(S2):.1f} of {sum(len(t) for *_,t in S2.values())}")
n=[len(t) for *_,t in S2.values()];say(f"  mean rank: same leaf {q:.2f}, partner leaf {np.average([np.diag(t).mean() for *_,t in S2.values()],weights=n):.2f}, others across the halves {np.average([(t.sum()-np.trace(t))/(t.size-len(t)) for *_,t in S2.values()],weights=n):.2f}")
# --- traits per leaf
M=json.load(open(R+'drawsheets/measures.json'));F={}
def edge(v):b=v<128;h,w=b.shape;return max(max(np.diff(np.flatnonzero(np.diff(np.r_[0,e,0]))[::1])[::2],default=0) for e in(b[:,:4].any(1),b[:,-4:].any(1),b[:4].any(0),b[-4:].any(0)))/900
for p in P:
    if not P[p]:continue
    m=P[p]['meas'];o=M[p];d=o['draw'];w=o['writing'];l=P[p]['line'];s=P[p]['shape']
    F[p]=dict(ink=np.mean(d[1:4]),width=np.log(d[0]),write_ink=np.mean(w[1:4]) if w else np.nan,write_width=np.log(w[0]) if w else np.nan,pieces=np.log(m['pieces']),share=np.log(m['share']),boxshare=np.log(m['boxshare']),ends=np.log(m['endrate']),length=np.log(m['len']),size=np.log(m['size']),shape_w=np.log(l.shape[1]),shadow_fill=(s<128).mean(),shadow_pieces=np.log(nd.label(s<128)[1]),cut_edge=edge(l),skin=o['skin'][0])
N=list(F['f2r']);LV={}
for l in {f for k,f in((k,x) for k,ff in SH.items() for x in ff)}:
    q=[[F[f'f{l}{z}'][n] for n in N] for z in 'rv' if f'f{l}{z}' in F]
    if q:LV[l]=np.nanmean(q,0)
use=[l for t in C['lines'].values() for l in t[0]+t[1]];Z=np.array([LV[l] for l in use]);sd=np.nanstd(Z,0);LV={l:v/sd for l,v in LV.items()}
def lik(n):j=N.index(n);return {b:(a,c,-np.abs(np.subtract.outer([LV[x][j] for x in a],[LV[y][j] for y in c]))) for b,(a,c,_) in C['lines'].items()}
U={n:lik(n) for n in N}
sq={v['leaf']:v['squares'] for g in KEY['chopped'].values() for v in g['codes'].values()};U['squares']={b:(a,c,-np.abs(np.subtract.outer([sq[x] for x in a],[sq[y] for y in c]))/np.std(list(sq.values()))) for b,(a,c,_) in C['lines'].items()}
cen=lambda T:np.concatenate([(t-np.nanmean(t)).ravel() for *_,t in T.values()])
def out(T,ns):
    """likeness in these traits taken out by a straight line inside booklets"""
    y=cen(T);X=np.nan_to_num(np.stack([cen(U[n]) for n in ns],1));e=y-X@np.linalg.lstsq(X,y,rcond=None)[0];Q={};i=0
    for b,(a,c,t) in T.items():Q[b]=(a,c,e[i:i+t.size].reshape(t.shape));i+=t.size
    return Q
say(f"\nTRAITS. Likeness in each trait: does it match by sheet, does it go with the scores (correlation), and what is left when it is taken out\n{'trait':14}{'by sheet':>14} | {'lines':>6}{'shad.':>6}{'chop.':>6}{'gray':>6} | lines without it | shadows without it")
for n in U:
    T={b:(a,c,np.nan_to_num(t,nan=np.nanmean(t))) for b,(a,c,t) in U[n].items()};U[n]=T;say(f"{n:14}{f2(r2(T)):>14} |"+''.join(f'{cc(C[d],T):6.2f}' for d in('lines','shadows','chopped','gray')),'|',f2(r2(out(C['lines'],[n]))),'|',f2(r2(out(C['shadows'],[n]))))
pq=lambda p:np.array([0 if v is None else v for r in M[p]['paint'] for v in r[:1]],float) if 'paint' in M[p] else np.full(4,np.nan)
PT={l:np.nanmean([pq(f'f{l}{z}') for z in 'rv'],0) for l in use};ps=np.nanstd(np.array(list(PT.values())),0)
U['paint_share']={b:(a,c,-np.array([[np.sqrt((((PT[x]-PT[y])/ps)**2).mean()) for y in c] for x in a])) for b,(a,c,_) in C['lines'].items()}
say('Do the traits go with the scores among the 46 pairs that are NOT partners? rank correlation, booklet means taken out; p one-sided by dealing leaves')
def off(T,n,K=4000):
    r=np.random.default_rng(5);X=[];b_=list(T)
    def co(Us):
        x=[];y=[]
        for b in b_:
            t=T[b][2];u=Us[b];e=~np.eye(len(t),dtype=bool);x+=list(rankdata(t[e])-e.sum()/2);y+=list(rankdata(u[e])-e.sum()/2) 
        return np.corrcoef(x,y)[0,1]
    a=co({b:U[n][b][2] for b in b_});q=[]
    for _ in range(K):
        d={}
        for b in b_:u=U[n][b][2];m=len(u);p=r.permutation(m);d[b]=u[np.ix_(p,p)] if r.random()<.5 else u[np.ix_(p,p)].T
        q.append(co(d))
    return f'{a:5.2f} (p {(1+sum(z>=a-1e-9 for z in q))/(K+1):.3f})'
for n in('ink','write_ink','skin','width','size','shape_w','share','cut_edge','paint_share'):say(f'  {n:12}',' | '.join(f'{d} {off(C[d],n)}' for d in('lines','shadows','chopped','gray')))
say('paint share out:',' | '.join(f"{d} {f2(r2(out(C[d],['paint_share'])))}" for d in('lines','shadows','chopped')))
INK=['ink','width','write_ink','write_width'];DR=['pieces','share','boxshare','ends','length','squares'];ROOM=['size','shape_w','cut_edge']
for n,s in(('ink and width',INK),('amount and breaks',DR),('size, picture shape, cut edge',ROOM),('shadow fill, pieces',['shadow_fill','shadow_pieces']),('all of these and skin',list(U))):say(f"{n+' out:':32}",' | '.join(f"{d} {f2(r2(out(C[d],s)))}" for d in('lines','shadows','chopped','gray')))
def outT(d,e):
    y,x=cen(C[d]),cen(C[e]);k=(x@y)/(x@x);return {b:(a,c,t-k*C[e][b][2]) for b,(a,c,t) in C[d].items()}
say('chopped scores out of lines:',f2(r2(outT('lines','chopped'))),'| chopped out of shadows:',f2(r2(outT('shadows','chopped'))),'| lines out of gray:',f2(r2(outT('gray','lines'))),'| gray out of lines:',f2(r2(outT('lines','gray'))))
cu=sorted(((np.nanmax([F[f'f{l}{z}']['cut_edge'] for z in 'rv' if f'f{l}{z}' in F]),l) for l in use),reverse=True)[:6];say('straightest cut edges (share of height, leaf):',[(float(round(a,2)),b) for a,b in cu]);ce=(3,6,49,56)
say('without sheets A3 and G1 (sheared sides seen earlier):',' | '.join(f'{d} {f2(r2(drop(C[d],ce)))}' for d in('lines','shadows','chopped')),'| lines minus chopped',gap('lines','chopped',lambda T:drop(T,ce)))
# leaf habit: row and column means out
def dbl(T):return {b:(a,c,t-t.mean(1,keepdims=True)-t.mean(0)+t.mean()) for b,(a,c,t) in T.items()}
say('leaf habit out (a leaf liked by all):',' | '.join(f'{d} {f2(r2(dbl(C[d])))}' for d in('lines','shadows','chopped')))
# --- pairs
say('\nTRUE PAIRS, rank inside booklet, mean of two readers (sheet: lines shadows chopped gray)')
for b in BK:
    a=C['lines'][b][0];say('  '+' ; '.join(f"f{x}+f{C['lines'][b][1][i]} "+' '.join(f"{C[d][b][2][i,i]:.2f}" for d in('lines','shadows','chopped','gray')) for i,x in enumerate(a)))
# --- power
def plant(d,add,n=600,al=.025,B=2000):
    r=np.random.default_rng(3);ks=[k for k in A if k.startswith(d)] if d!='gray' else list(G);S=[(A|G)[k] for k in ks];h=0;st=[]
    for _ in range(n):
        pm={b:r.permutation(len(S[0][b][0])) for b in S[0]};W=[]
        for T in S:W.append({b:(a,c,t[:,pm[b]]+add*np.eye(len(t))) for b,(a,c,t) in T.items()})
        T=comb(*W);num=np.zeros(B+1);w=0
        for a,c,t in T.values():
            m=len(t);q=np.r_[np.arange(m)[None],np.argsort(r.random((B,m)),1)];s=t[np.arange(m),q].sum(1);num+=n*0+m*(s/m-(t.sum()-s)/(m*m-m));w+=m
        h+=pv(num)<=al;st.append(num[0]/w)
    return h/n,np.mean(st)
say('\nPLANTED EFFECT: partners dealt at random, d points of 10 added to true pairs of each reader; share found at p <= .025 (mean diff)')
for d in('lines','shadows','chopped','frontback'):
    say(f'  {d:10}','  '.join(f'd={x}: {a:.0%} ({m:.2f})' for x in(0,.5,1,1.5,2,2.5,3) for a,m in[plant(d,x)]))
raw=lambda T:np.concatenate([np.diag(t) for *_,t in T.values()]).mean()-np.concatenate([t[~np.eye(len(t),dtype=bool)] for *_,t in T.values()]).mean()
say('  seen, points of 10:',{k:float(round(raw(T),2)) for k,T in(A|G).items()})
def sdnull(x):return x[1:].std()
x=stat(C['lines'])-stat(C['chopped']);c=np.quantile(x,.95);say(f"  lines minus chopped: a gap of {c:.2f} is needed for p .05, and {c+.84*x.std():.2f} to pass 80% of the time (rough)")
for d in('lines','shadows','chopped','frontback'):x=stat(C[d]);c=np.quantile(x,.975);say(f"  {d}: diff needed for p .025: {c:.2f}; for 80% power about {c+.84*x.std():.2f}")
open('score.txt','w',encoding='utf8').write('\n'.join(O)+'\n')
