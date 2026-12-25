"""Spots where the model was at least 95% sure of one sign and something else stands there. Compared with the IT2a reading and ZL's own doubts."""
from base import *
from difflib import SequenceMatcher
T=np.load("tinyai/dig/tables.npz"); V=list(T["V"]); ix={c:i for i,c in enumerate(V)}; E=[ix[c] for c in " \n="]
K=[k for k in range(len(V)) if k not in E and not V[k].startswith("<")]; names=[V[k] for k in K]+[" "]; id_={c:i for i,c in enumerate(names)}
S=[]; row=defaultdict(list)
for r,d in enumerate(D): row[d["n"]].append(r)
def it_map(n):
    """for every sign of a ZL line: what IT2a has there (None = nothing, '-' = no such line)"""
    L=defaultdict(list)
    for r in row[n]: L[D[r]["i"]].append(D[r]["w"])
    M={}; I=dict(IT.get(n,[]))
    for i,ws in L.items():
        a=" ".join(ws)+" "; b=" ".join(w for w,*_ in words(I.get(locof[n,i],"")))+" "
        m=[None]*len(a)
        for op,a0,a1,b0,b1 in SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
            if op=="equal":
                for k in range(a1-a0): m[a0+k]=b[b0+k]
            elif op=="replace":
                if a1-a0==b1-b0:
                    for k in range(a1-a0): m[a0+k]=b[b0+k]
                else:
                    for k in range(a0,a1): m[k]="("+b[b0:b1]+")"
            elif op=="delete":
                for k in range(a0,a1): m[k]=""
        if len(b)<2: m=["-"]*len(a)
        M[i]=m
    return M
for n in row:
    p=T[n]; q=np.c_[p[:,K],p[:,E].sum(1)]; t=0; M=it_map(n); at=Counter()
    for r in row[n]:
        w=D[r]["w"]; 
        for k,c in enumerate(w+" "):
            a=at[D[r]["i"]]; best=int(q[t].argmax()); S.append((r,k,id_[c],best,float(q[t,best]),float(q[t,id_[c]]),M[D[r]["i"]][a] if a<len(M[D[r]["i"]]) else "")); at[D[r]["i"]]+=1; t+=1
import pickle; pickle.dump((names,S),open("tinyai/dig/signs.pkl","wb"))
nm=lambda i:"|" if names[i]==" " else un(names[i]); f=lambda s:"|" if s==" " else un(s) if s else "nothing"
if __name__=="__main__":
    print("signs",len(S))
    for lo,hi in((.95,.98),(.98,.99),(.99,1.01)):
        X=[s for s in S if lo<=s[4]<hi]; m=sum(s[2]!=s[3] for s in X); print(f"model {lo}-{hi}: spots {len(X)}, missed {m}, expected if its odds are honest {sum(1-s[4] for s in X):.0f}")
    X=[s for s in S if s[4]>=.95]; miss=[s for s in X if s[2]!=s[3]]
    exp=Counter(s[3] for s in X); print("what it was sure of:",[(nm(k),v,sum(1 for s in miss if s[3]==k)) for k,v in exp.most_common(10)])
    c=Counter((s[3],s[2]) for s in miss); 
    print("swaps expected>written: count | IT2a agrees with ZL, IT2a has the expected sign, something else | ZL marks doubt in the word")
    for (e,w),k in c.most_common(32):
        Y=[s for s in miss if (s[3],s[2])==(e,w)]; a=sum(s[6]==names[w] for s in Y); b=sum(s[6]==names[e] for s in Y); print(f"  {nm(e)} > {nm(w)}: {k}  IT same {a}, expected {b}, other {k-a-b} | doubt {sum(D[s[0]]['alt'] for s in Y)}  e.g.",[(un(D[s[0]]["w"]),D[s[0]]["n"]+"."+str(locof[D[s[0]]["n"],D[s[0]]["i"]])) for s in Y[:4]])
    # doubt rate against a fair control: same written sign, unsurprising (own odds above 50%)
    def rate(Y): Y=[s for s in Y if s[6]!="-"]; return np.mean([s[6]!=names[s[2]] for s in Y]),len(Y)
    good=defaultdict(list)
    for s in S:
        if s[5]>.5: good[s[2]].append(s)
    print("IT2a disagrees at missed spots:",rate(miss)," at spots where the sure sign stands:",rate([s for s in X if s[2]==s[3]]),"all signs",rate(S))
    m2=[s for s in miss if not D[s[0]]["odd"] and names[s[2]] not in " "]; print("  real signs only (no ? or odd signs, no spaces):",rate(m2)," same written signs where expected:",np.average([rate(good[s[2]])[0] for s in m2 if good[s[2]]]))
    print("  of those disagreements IT2a has just the expected sign:",sum(s[6]==names[s[3]] for s in m2),"of",sum(s[6]!=names[s[2]] for s in m2))
    # curve: disagreement by own odds
    o=np.array([-np.log2(max(s[5],1e-9)) for s in S]); dis=np.array([s[6]!=names[s[2]] for s in S]); ok=np.array([not D[s[0]]["odd"] and names[s[2]]!=" " and s[6]!="-" for s in S])
    for a,b in((0,.5),(.5,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8),(8,20)): q=ok&(o>=a)&(o<b); print(f"   surprise {a}-{b} bits: n {q.sum()}, IT2a differs {100*dis[q].mean():.1f}%")
