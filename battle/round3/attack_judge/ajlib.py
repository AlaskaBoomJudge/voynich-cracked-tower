"""Own reader of round three's stored numbers. Marks and lists computed again from the raw values, not with report2.py."""
import pickle,json,math,sys,numpy as np; from pathlib import Path; from collections import defaultdict
H=Path(__file__).resolve().parent; B=H.parents[1]; ld=lambda p:pickle.load(open(B/p,"rb"))
RS=("A1","A2","B1","B2"); LS=("Markelov","Quadrada","Beyer","SachekDenis","adourish","lingengyuan")
RK=["markelov","markelov_rep","big","stream","echo","drift","chain","shuffled","skribe","e3","syll","kestrel","pen","jackdaw","line","grille"]; SD=["line1","line3","line4","line2_pub","grille_pub"]
AU=dict(markelov="Markelov",markelov_rep="Markelov",skribe="Quadrada",e3="Beyer",syll="SachekDenis",line="adourish",line1="adourish",line3="adourish",line4="adourish",line2_pub="adourish",grille="lingengyuan",grille_pub="lingengyuan")
ONE={"join_kind":-1,"pairs_js":1,"first_js":1,"last_js":1,"par_js":1}
RU,M=ld("round3/judge1_main.pkl"); T34={int(k):[("Round one",t) for t in v] for k,v in json.load(open(B/"tests.json",encoding="utf8")).items()}
KK=[k for k in T34 if T34[k]]; A34=[t for k in KK for t in T34[k]]
KEY={r:A34+[k for l in LS for k in RU[r] if k[0]==l] for r in RS}; IX={r:{t:j for j,t in enumerate(KEY[r])} for r in RS}
def marks(ms,r,z0=None):
    o=np.full((len(ms),len(KEY[r])),np.nan)
    for j,t in enumerate(KEY[r]):
        c,e=RU[r][t][:2]
        if z0: c=(z0[1] if t[0]=="Round one" and t[1] in ONE else z0[0]).get(t,np.nan)
        o[:,j]=[(m.get(t,np.nan)-c)/e for m in ms]
        if t[0]=="Round one" and t[1] in ONE: o[:,j]=np.where(o[:,j]*ONE[t[1]]<0,0,o[:,j])
    return o
def pt(z): return np.where(np.isfinite(z),np.clip((4-np.abs(z))/3,0,1),0.)
Z={k:marks(v,k[1]) for k,v in M.items()}; P={k:pt(v) for k,v in Z.items()}; MU={k:v.mean(0) for k,v in P.items()}
W34={r:np.array([1/len(KK)/len(T34[k]) for k in KK for _ in T34[k]]) for r in RS}   # weight of each of the 34
s34=lambda i:100*np.mean([MU[i,r][:len(A34)]@W34[r] for r in RS])
def lists(mu,use):
    """use: {r: {list: indices}} -> score per list"""
    return np.array([np.mean([100*mu[r][use[r][l]].mean() for r in RS if len(use[r].get(l,()))]) for l in next(iter(use.values()))])
def ranks(O,ids,ls):
    R=defaultdict(list)
    for j,l in enumerate(ls):
        o=sorted([i for i in ids if AU.get(i)!=l],key=lambda i:-O[i][j]); [R[i].append(1+a*(len(ids)-1)/(len(o)-1)) for a,i in enumerate(o)]
    return {i:float(np.mean(R[i])) for i in ids}
USE={r:{l:np.array([j for j,k in enumerate(KEY[r]) if k[0]==l]) for l in LS} for r in RS}
