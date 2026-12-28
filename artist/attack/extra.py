"""Follow-up looks, chosen after check.txt."""
from base import *
L=mean('len');A=np.array([np.mean([ME[p]['len']*ME[p]['height']/900 for p in PG[s]]) for s in SH]);W=np.array([WORDS[s] for s in SH],float);z=lambda v:rankdata(v)
def res(y,*q):Z=np.column_stack([np.ones(16),*map(z,q)]);y=z(y);return y-Z@np.linalg.lstsq(Z,y,rcond=None)[0]
print('sheet number left after others are taken out (ranks), two-sided p over the 576 deals')
for n,v in(('line length',L),('line length at page size',A),('width/height',mean('wh'))):
    for m,q in(('ink darkness',[mean('ink')]),('words',[W]),('height+top',[mean('height'),mean('top')]),('words+height+top',[W,mean('height'),mean('top')])):print(f'{n:25s} minus {m:18s} p {two(res(v,*q)):.4f}')
    print()
print('words, with line length taken out p %.4f'%two(res(W,L)));print('rank correlation: line length and words %+.2f, all 16; scribe 1 only %+.2f'%(np.corrcoef(z(L),z(W))[0,1],np.corrcoef(z(L[[ix[s] for s in S1]]),z(W[[ix[s] for s in S1]]))[0,1]))
print('six sheets with least line:',sorted(SH[i] for i in np.argsort(L)[:6]))
o1={ix[s] for s in S1};j=[i for i,(a,b) in enumerate(PA) if a in o1 and b in o1];d=np.array([-abs(z(L)[a]-z(L)[b]) for a,b in PA])
print('inside scribe 1 (45 pairs): reader score against likeness in line length',{k:round(np.corrcoef(rankdata(x[j]),rankdata(d[j]))[0,1],2) for k,x in X.items()})
Kp={l.split()[0] for l in open('artist/regions.txt') if l.split()[1]=='K'};c=lambda S:sum(p in Kp for s in S for p in PG[s]);print('pages with hand-marked lost parts: scribe 2 %d/20, scribe 5 %d/4, scribe 1 %d/40'%(c(S2),c(['F1']),c(S1)))
n=[S for S in I.combinations(range(16),5) if [sum(SH[i][0]==b for i in S) for b in 'DEFG']==[1,2,1,1]];print('sets of five:',4368,'; with the right number per booklet:',len(n))
