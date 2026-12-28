"""python score.py KEYDIR ANSWERDIR   Written before any answer was seen."""
import sys,json,csv,itertools as I,numpy as np
from scipy.stats import rankdata
K,A=sys.argv[1:3];key=json.load(open(K+'/key.json'));SH=sorted('D1 D2 D3 D4 E1 E2 E3 E4 F1 F2 F3 F4 G1 G2 G3 G4'.split());ix={s:i for i,s in enumerate(SH)}
OT={'D2','E1','E2','F1','F3','G2'};true=np.array([s in OT for s in SH]);n=16;U=np.triu_indices(n,1)
deals=[np.concatenate(c) for c in I.product(*[[np.isin(range(4),x) for x in I.combinations(range(4),k)] for k in(1,2,2,1)])]
G=np.array(deals);assert len(G)==576 and (G==true).all(1).sum()==1
same=G[:,U[0]]&G[:,U[1]];one=~G[:,U[0]]&~G[:,U[1]];mix=~(same|one);W=(same/same.sum(1)[:,None]+one/one.sum(1)[:,None])/2-mix/mix.sum(1)[:,None]
t0=int(np.where((G==true).all(1))[0][0])
def name(v): return v['sheet'] if isinstance(v,dict) else v
def load(f,deck):
    M=np.full((n,n),np.nan);k=key[deck]
    for r in csv.reader(open(f)):
        if len(r)<3 or r[0] not in k:continue
        a,b=ix[name(k[r[0]])],ix[name(k[r[1]])];assert np.isnan(M[a,b]);M[a,b]=M[b,a]=float(r[2])
    x=M[U];assert not np.isnan(x).any(),f;return x
rk=lambda x:rankdata(x)/len(x)
def test(x,lab):
    s=W@x;p=(s>=s[t0]-1e-12).mean();print(f'{lab:34s} stat {s[t0]:+.3f}  z {(s[t0]-s.mean())/s.std():+.2f}  p {p:.4f}');return s
def out(x,Z): Z=np.c_[np.ones(len(x)),Z];return x-Z@np.linalg.lstsq(Z,x,rcond=None)[0]
R={d:[load(f'{A}/{f}.csv',d) for f in fs] for d,fs in dict(lines=['a1','a2'],shadows=['b1','b2'],chopped=['c1']).items()}
X={d:np.mean([rk(x) for x in v],0) for d,v in R.items()}
print('MAIN');S={d:test(X[d],d) for d in X};test(X['lines']-X['chopped'],'lines minus chopped');test(X['shadows']-X['chopped'],'shadows minus chopped (look)')
print('\nREADERS');[test(rk(x),f'{d} reader {i+1}') for d,v in R.items() for i,x in enumerate(v)]
C=[('lines 1-2',*R['lines']),('shadows 1-2',*R['shadows']),('lines-shadows',X['lines'],X['shadows']),('lines-chopped',X['lines'],X['chopped'])];print('  '.join(f'{l} {np.corrcoef(rk(a),rk(b))[0,1]:+.2f}' for l,a,b in C))
print('\nPOWER: points added to same-group pairs under every label deal; share found at p<=.025')
for d in('lines','shadows'):
    for add in(.5,1,1.5,2,2.5,3,4):
        hit=0
        for g in range(576):
            x=np.mean([rk(np.clip(r-r.mean()*0+add*~mix[g],0,10)) for r in R[d]],0);s=W@x;hit+=(s>=s[g]-1e-12).mean()<=.025
        print(d,add,f'{hit/576:.2f}',end='  ')
    print()
print('\nLEAVE OUT F1 (scribe 5)');keep=(U[0]!=ix['F1'])&(U[1]!=ix['F1'])
for d in X:
    w=(same&keep)/np.maximum((same&keep).sum(1),1)[:,None]/2+(one&keep)/(one&keep).sum(1)[:,None]/2-(mix&keep)/(mix&keep).sum(1)[:,None];g=G[:,ix['F1']];s=w[g]@X[d];t=int(np.where((G[g]==true).all(1))[0][0]);print(d,f'{s[t]:+.3f} p {(s>=s[t]-1e-12).mean():.4f} of {g.sum()} deals')
print('\nPLAIN MEASURES by group, and scores with their differences taken out')
m=json.load(open(K+'/meas.json'));FO=dict(zip('DEFG',(25,33,41,49)));pages={s:[f'f{f}{z}' for f in(FO[s[0]]+int(s[1])-1,FO[s[0]]+8-int(s[1])) for z in 'rv'] for s in SH};print(sorted(m['f25r']) if 'f25r' in m else list(m)[:3])
cols=[c for c in m['f25r'] if isinstance(m['f25r'][c],(int,float))];V=np.array([[np.mean([m[p][c] for p in pages[s]]) for c in cols] for s in SH],float)
Vr=np.array([rankdata(v) for v in V.T]).T
for j,c in enumerate(cols):
    s=np.array([V[g,j].mean()-V[~g,j].mean() for g in G]);print(f'{c:12s} scribe 1 {V[~true,j].mean():9.3f}  others {V[true,j].mean():9.3f}  two-sided p {(abs(s)>=abs(s[t0])-1e-12).mean():.3f}')
Z=np.array([-abs(Vr[U[0],j]-Vr[U[1],j]) for j in range(len(cols))]).T
for d in X:test(out(X[d],Z),d+', measures out')
for d in('lines','shadows'):test(out(X[d],X['chopped'][:,None]),d+', chopped out')
