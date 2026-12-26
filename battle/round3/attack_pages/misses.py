"""misses.py : what Kestrel gets wrong, from round three's stored results. Rule: 2+ error widths, same side, 3 of 4 matches, real other half within 2 in those matches."""
import sys; from pathlib import Path; ME=Path(__file__).resolve().parent; sys.dont_write_bytecode=True; sys.path[:0]=[str(ME.parents[1]/"round2"),str(ME.parents[1])]
from store import *; from detective import FAM
RU,M=pickle.load(open(ME.parent/"judge1_main.pkl","rb")); D2=pickle.load(open(ME.parent/"judge2_main.pkl","rb")); RS=list(ROUNDS)
NEW_=["line","line1","line3","line4","line2_pub","grille","grille_pub"]; OLD_=[i for i in dict.fromkeys(k[0] for k in M) if i not in NEW_+["REAL","kestrel"]]
def z(i,r,k):
    z0,e,_=RU[r][k]; v=np.array([m.get(k,np.nan) for m in M[i,r]],float); q=(v-z0)/e
    if k[0]=="Round one" and k[1] in ONE: q=np.where(q*ONE[k[1]]>0,q,0.)
    return float(np.nanmean(q)) if np.isfinite(q).any() else float("nan")
KS=sorted({k for r in RS for k in RU[r]}); T_={(i,k):[z(i,r,k) if k in RU[r] else float("nan") for r in RS] for i in ["REAL","kestrel"]+NEW_+OLD_ for k in KS}
def wrong(i,k):
    a,b=T_[i,k],T_["REAL",k]
    for s in(1,-1):
        h=[s*x>=2 and abs(y)<2 for x,y in zip(a,b)]
        if sum(h)>=3: return s
    return 0
def right(i,k): return sum(abs(x)<2 for x in T_[i,k])>=3
if __name__=="__main__":
    f=lambda v:" ".join(f"{x:+5.1f}" for x in v)
    print("tests in all:",len(KS),Counter(k[0] for k in KS)); print("tests missed by this rule:",{i:sum(wrong(i,k)!=0 for k in KS) for i in ["kestrel"]+OLD_+NEW_})
    W=[k for k in KS if wrong("kestrel",k)]; print("\nKESTREL'S MISSES (mean miss in error widths, A1 A2 B1 B2) | real | who gets it right (within 2 in 3 of 4)")
    for k in W: print(f"{k[0]+': '+k[1]:58s} {f(T_['kestrel',k])} | real {f(T_['REAL',k])} | newcomers: "+(", ".join(i for i in NEW_ if right(i,k)) or "none")+" | others: "+(", ".join(i for i in OLD_ if right(i,k)) or "none"))
    print("\nrights among Kestrel's misses, against rights among all tests (%)")
    for i in NEW_+OLD_: print(f"{i:14s} {sum(right(i,k) for k in W)} of {len(W)}   all tests {100*np.mean([right(i,k) for k in KS]):.0f}%")
    print("\nNEWCOMERS on Kestrel's misses"); [print(f"{k[1][:44]:44s} "+" | ".join(f"{i} {f(T_[i,k])}" for i in ("line","line2_pub","line3","grille"))) for k in W]
    # style A only / B only: both matches
    for s,ix in (("A",(0,1)),("B",(2,3))):
        print(f"\nmissed in both matches of style {s} only:",[(k[0],k[1],[round(T_['kestrel',k][j],1) for j in ix]) for k in KS if k not in W and any(all(g*T_['kestrel',k][j]>=2 and abs(T_['REAL',k][j])<2 for j in ix) for g in(1,-1))])
    # detective
    G={i:{r:D2[i,r]["gaps"] for r in RS} for i in ["REAL","kestrel"]+NEW_+[x for x in OLD_ if (x,"A1") in D2]}
    def d(i,k):
        o=[]
        for r in RS: v=G[i][r].get(k); o.append((v[1]-v[0])/v[2] if v and v[2]>0 else 0.)
        return o
    ks=set.intersection(*[set(G["kestrel"][r]) for r in RS]); same=lambda v:min(v)>0 or max(v)<0; C=[]
    for k in ks:
        v=d("kestrel",k); q=d("REAL",k)
        if same(v) and min(map(abs,v))>=.3: C.append((min(map(abs,v)),k,v,q))
    print("\nDETECTIVE: gap fake minus real in spreads between chunks. features in all four:",len(ks),"| same side in all four, smallest gap 0.3 or more:",len(C)," | for the real other half the same count:",sum(same(d('REAL',k)) and min(map(abs,d('REAL',k)))>=.3 for k in ks),"| newcomers:",{i:sum(same(d(i,k)) and min(map(abs,d(i,k)))>=.3 for k in ks) for i in G if i not in("REAL","kestrel")})
    for m,k,v,q in sorted(C,key=lambda x:-x[0])[:45]: print(f"{FAM[k[0]]+' '+str(k[1:]):74s} {f(v)} | real {f(q)} | line {f(d('line',k))} | line3 {f(d('line3',k))} | grille {f(d('grille',k))}")
