"""Shared: own loading, own score, the 576 deals. Written from FROZEN.md, not from score.py."""
import csv,json,itertools as I,numpy as np
from scipy.stats import rankdata
SH=[b+str(i) for b in 'DEFG' for i in (1,2,3,4)];ix={s:i for i,s in enumerate(SH)}
S2=['D2','E1','E2','F3','G2'];OT=S2+['F1'];S1=[s for s in SH if s not in OT]
first=dict(D=25,E=33,F=41,G=49);PG={s:[f'f{f}{z}' for f in(first[s[0]]+int(s[1])-1,first[s[0]]+8-int(s[1])) for z in 'rv'] for s in SH}
KEY=json.load(open('artist/key/key.json'));EX=json.load(open('artist/key/extra.json'));ME=json.load(open('artist/key/meas.json'))
WORDS={s['k']:s['n'] for s in json.load(open('oneline/sheets.json'))}
PA=list(I.combinations(range(16),2))
def reader(f,deck):
    d={}
    for a,b,v in csv.reader(open(f'artist/answers/{f}.csv')):
        k=frozenset((ix[KEY[deck][a]],ix[KEY[deck][b]]));assert len(k)==2 and k not in d;d[k]=float(v)
    assert len(d)==120;return np.array([d[frozenset(p)] for p in PA])
RAW={f:reader(f,d) for f,d in(('a1','lines'),('a2','lines'),('b1','shadows'),('b2','shadows'),('c1','chopped'))}
rk=lambda x:rankdata(x)/len(x)
X=dict(lines=(rk(RAW['a1'])+rk(RAW['a2']))/2,shadows=(rk(RAW['b1'])+rk(RAW['b2']))/2,chopped=rk(RAW['c1']))
T=frozenset(ix[s] for s in OT)
def deals(sheets=SH,ot=OT):
    o=[]
    for c in I.product(*[I.combinations([s for s in sheets if s[0]==b],sum(s[0]==b for s in ot)) for b in 'DEFG']):o.append(frozenset(ix[s] for x in c for s in x))
    return o
DE=deals();assert len(DE)==576
def stat(x,o,use=None):
    q=[[],[],[]]
    for v,(a,b) in zip(x,PA):
        if use is None or (a in use and b in use):q[(a in o)+(b in o)].append(v)
    return (np.mean(q[2])+np.mean(q[0]))/2-np.mean(q[1])
def test(x,de=DE,t=T,use=None):
    s=np.array([stat(x,o,use) for o in de]);r=stat(x,t,use);return r,(s>=r-1e-9).mean()
def two(v,de=DE,t=T):
    """two-sided test of a sheet number"""
    v=np.asarray(v,float);f=lambda o:abs(v[list(o)].mean()-np.delete(v,list(o)).mean());return (np.array([f(o) for o in de])>=f(t)-1e-9).mean()
mean=lambda c:np.array([np.mean([ME[p][c] for p in PG[s]]) for s in SH])
