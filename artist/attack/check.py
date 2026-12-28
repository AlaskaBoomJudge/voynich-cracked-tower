"""1 scoring, reader groups; 3 plain causes; 5 scribe 1 alone."""
from base import *
print('KEY check:',all(sorted(EX[d][c]['order'])==sorted(PG[KEY[d][c]]) for d in KEY for c in KEY[d]),{d:len(set(KEY[d].values())) for d in KEY})
print('\n1 OWN SCORE');[print(f'{d:9s} {test(x)[0]:+.3f} p {test(x)[1]:.4f}') for d,x in [*X.items(),*[(k,rk(v)) for k,v in RAW.items()],('lin-chop',X['lines']-X['chopped']),('sha-chop',X['shadows']-X['chopped'])]]
print('\nREADER GROUPS');G=dict(a1='K404 R552 W365|R407 looser',a2='K404 W365 R552 R407 K564|',b1='K472 M929 R991 W548|P466 weaker',b2='W548 R991 M929 K472|P466 less surely',c1='K601 M713 W501|T722 loosely')
for r,g in G.items():
    k=KEY[dict(a='lines',b='shadows',c='chopped')[r[0]]];a,b=g.split('|');print(r,'named',sorted(k[c] for c in a.split()),'| loose',[k[c] for c in b.split() if c in k])
def part(x,A,B=None):
    A=[ix[s] for s in A];B=A if B is None else [ix[s] for s in B];return np.mean([v for v,(a,b) in zip(x,PA) if (a in A and b in B) or (b in A and a in B)])
print('\nMEAN RAW POINTS 0-10: s2-s2, s1-s1, s1-s2, F1-s2, F1-s1');[print(k,*[f'{part(v,*p):.2f}' for p in((S2,),(S1,),(S1,S2),(['F1'],S2),(['F1'],S1))]) for k,v in RAW.items()]
print('\n5 CLUSTERS: likeness inside minus likeness to the rest, all sets of 5 of 16')
def clu(x,A,al):
    A=set(A);i=[v for v,(a,b) in zip(x,PA) if a in A and b in A];o=[v for v,(a,b) in zip(x,PA) if ((a in A)!=(b in A)) and a in al and b in al];return np.mean(i)-np.mean(o)
al=set(range(16));o1=set(ix[s] for s in S1);nm=lambda A:' '.join(SH[i] for i in A)
for d,x in X.items():
    s=sorted(((clu(x,A,al),A) for A in I.combinations(range(16),5)),reverse=True);t=clu(x,[ix[z] for z in S2],al);print(d,'scribe 2 five',f'{t:+.3f} rank {1+sum(v>t+1e-9 for v,_ in s)} of 4368; best others:',[(nm(A),round(v,3)) for v,A in s[:3]])
    noS2=[(v,A) for v,A in s if not set(A)&set(ix[z] for z in S2)][:2];print('   best five with no scribe 2 sheet:',[(nm(A),round(v,3)) for v,A in noS2])
    for k in(3,4,5):
        w=max((clu(x,A,o1),A) for A in I.combinations(sorted(o1),k));print(f'   scribe 1 alone, best {k} of 10: {w[0]:+.3f} {nm(w[1])}',end='')
        y=max((clu(x,A,al),A) for A in I.combinations([ix[z] for z in S2],k));print(f'  | scribe 2 best {k}, against all: {y[0]:+.3f}')
    # chance level for a best split of 10 sheets, by shuffling the 45 scribe 1 pairs
    j=[i for i,(a,b) in enumerate(PA) if a in o1 and b in o1];rng=np.random.default_rng(1);C=list(I.combinations(sorted(o1),5));P=[PA[i] for i in j]
    M=np.array([[((a in c)==(b in c)) for a,b in P] for c in map(set,C)],float);sp=lambda y:(M@y/M.sum(1)-(1-M)@y/(1-M).sum(1)).max()
    r=sp(x[j]);print(f'   scribe 1 split 5/5: {r:+.3f}, shuffled pairs give as much {np.mean([sp(rng.permutation(x[j]))>=r for _ in range(1000)]):.3f}')
    n=[A for A in I.combinations(range(16),6)];z=np.array([stat(x,set(A)) for A in n]);u=stat(x,T);v=stat(x,{ix[q] for q in S2});print(f'   frozen score of the scribes {u:+.3f}: rank {1+(z>u+1e-9).sum()} of 8008 splits 6/10; best {z.max():+.3f} {nm(n[z.argmax()])}; scribe 2 against all others {v:+.3f}')
print('\n3 ONE NUMBER PER SHEET, sorted (* scribe 2, + scribe 5)')
SQ=np.array([next(v['squares'] for c,v in EX['chopped'].items() if KEY['chopped'][c]==s) for s in SH])
rep=json.load(open('artist/key/repaired.json'));Kp={l.split()[0] for l in open('artist/regions.txt') if l.split()[1]=='K'}
N=dict(squares=SQ,line_len=mean('len'),abs_len=np.array([np.mean([ME[p]['len']*ME[p]['height']/900 for p in PG[s]]) for s in SH]),wh=mean('wh'),width=mean('width'),height=mean('height'),solid=mean('solid_share'),top=mean('top'),words=np.array([WORDS[s] for s in SH]),ink=mean('ink'),grain=mean('grain'),pieces=mean('pieces'),handK=np.array([sum(p in Kp for p in PG[s]) for s in SH]),repaired=np.array([sum(p in rep for p in PG[s]) for s in SH]),place=np.array([int(s[1]) for s in SH]))
s2=frozenset(ix[s] for s in S2);d2=[o for o in deals([s for s in SH if s!='F1'],S2)]
def two2(v):
    v=np.asarray(v,float);f=lambda o:abs(v[list(o)].mean()-np.mean([v[i] for i in range(16) if i not in o and i!=ix['F1']]));return np.mean([f(o)>=f(s2)-1e-9 for o in d2])
for n,v in N.items():print(f'{n:9s} p {two(v):.4f}  F1 left out {two2(v):.4f} ',' '.join(f"{SH[i]}{'*' if SH[i] in S2 else '+' if SH[i]=='F1' else ''}:{v[i]:.3g}" for i in np.argsort(-v,kind='stable')))
D=lambda v:np.array([-abs(rk(v)[a]-rk(v)[b]) for a,b in PA]);Mn=lambda v:np.array([rk(v)[a]+rk(v)[b] for a,b in PA])
def out(x,Z):Z=np.column_stack([np.ones(120),*Z]);return x-Z@np.linalg.lstsq(Z,x,rcond=None)[0]
print('\nTAKEN OUT of the reader score (difference of ranks in that number): share of score explained, then what is left')
L=[[k] for k in N]+[['squares','wh'],['words','top','height'],['handK','pieces','ink','grain'],['squares','wh','solid'],['squares','wh','words','handK']]
for q in L:
    print(f"{'+'.join(q):28s}",end='')
    for d,x in X.items():r=out(x,[D(N[k]) for k in q]);s,p=test(r);print(f' {d} r2 {1-r.var()/x.var():.2f} left {s:+.3f} p {p:.4f} |',end='')
    print()
print('\nONLY that number as the reader (frozen score)');[print(f'{k:9s} {test(rk(D(v)))[0]:+.3f} p {test(rk(D(v)))[1]:.4f}') for k,v in N.items()]
print('\nPLACE: no inner sheet is scribe 2 or 5. Inner sheets (4) left out, 81 deals, smallest p .012')
u=[s for s in SH if s[1]!='4'];de=deals(u);[print(d,'%+.3f p %.4f'%test(x,de,T,{ix[s] for s in u})) for d,x in X.items()]
for d,x in X.items():
    y=[(v,SH[a][1]==SH[b][1]) for v,(a,b) in zip(x,PA) if a in o1 and b in o1];print(d,'scribe 1 pairs, same place %.3f other place %.3f'%(np.mean([v for v,s in y if s]),np.mean([v for v,s in y if not s])))
for d,x in X.items():
    y=[(v,SH[a][0]==SH[b][0]) for v,(a,b) in zip(x,PA)];print(d,'same booklet %.3f other booklet %.3f'%(np.mean([v for v,s in y if s]),np.mean([v for v,s in y if not s])))
