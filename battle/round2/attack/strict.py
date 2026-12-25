"""My own recount of the strict search and of 'passed by no program in all four matches', from the saved single measures."""
import pickle,json,math,sys; from pathlib import Path; from collections import defaultdict; import numpy as np
H=Path(__file__).resolve().parent; RU,M=pickle.load(open(H.parent/"judge1_main.pkl","rb")); TE={int(k):v for k,v in json.load(open(H.parents[1]/"tests.json",encoding="utf8")).items()}
ONE={"join_kind":-1,"pairs_js":1,"first_js":1,"last_js":1,"par_js":1}; RS=("A1","A2","B1","B2"); LS=("Markelov","Quadrada","Beyer","SachekDenis"); ID=["skribe","drift","echo","big","stream","e3","markelov","markelov_rep","chain","syll","shuffled"]
OWN={"skribe":"Quadrada","e3":"Beyer","syll":"SachekDenis","markelov":"Markelov","markelov_rep":"Markelov"}
def mark(k,v,r,f=lambda a:min(1,max(0,(4-a)/3))):
    if v is None or not math.isfinite(v): return 0.
    z=(v-RU[r][k][0])/RU[r][k][1]
    if k[0]=="Round one" and k[1] in ONE and z*ONE[k[1]]<0: z=0
    return f(abs(z))

def z(i,r,k,all_=True):
    v=[m.get(k,np.nan) for m in M[i,r]]; v=[x for x in v if x is not None and math.isfinite(x)]
    if not v: return np.nan
    q=(np.array(v)-RU[r][k][0])/RU[r][k][1]
    if k[0]=="Round one" and k[1] in ONE: q=np.where(q*ONE[k[1]]<0,0,q)
    return q.mean()
real=lambda r,k:(lambda q:0. if k[0]=="Round one" and k[1] in ONE and q*ONE[k[1]]<0 else q)((RU[r][k][2]-RU[r][k][0])/RU[r][k][1])
K=sorted({k for r in RS for k in RU[r] if k[0]!="Round one" or k[1] in sum(TE.values(),[])}); hit=[]; none=[]; relaxed=defaultdict(list)
for k in K:
    Rs=[r for r in RS if k in RU[r]]; Zs={r:np.array([z(i,r,k) for i in ID]) for r in Rs}; ok=[r for r in Rs if abs(real(r,k))<2]
    for lim in (2,1.5,1):
        for n in (11,10):
            c=max(sum((s*Zs[r]>=lim).sum()>=n for r in ok) for s in (1,-1))
            if c>=3: relaxed[lim,n].append(k)
    if len(ok)==4 and max(sum(abs(Zs[r][a])<2 for r in RS) for a in range(11))<4: none.append((k,max(sum(abs(Zs[r][a])<2 for r in RS) for a in range(11))))
print("tests",len(K)); [print(f"missed by at least {n} of 11 programs by {lim} error widths, same side, 3+ matches: {len(v)}",v[:12]) for (lim,n),v in sorted(relaxed.items(),reverse=True)]; print("strict search (11 programs, 2 widths):",len(relaxed.get((2,11),[])))
print("passed by no program in all four matches:",len(none)); [print("  ",*x) for x in none]
