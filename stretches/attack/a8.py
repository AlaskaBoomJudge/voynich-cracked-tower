"""Bathing and the Hungarian Bible: it came out on top again and again with fresh seeds. Same guide alone, many searches, Voynich against made-up text and page mixes."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from a2 import *
from st_sum import load
if __name__=="__main__":
    C=load("ctl"); 
    for n in SZ: print(n,"best guide among stored controls:",collections.Counter(max(R,key=lambda d:d["wagree"])["guide"] for k,R in C.items() if k.startswith(n)).most_common(6))
    G=guides(())["Hungarian Bible"]; n="bath"
    I=[(f"VOYNICH {e}",pages(stretch(e,n))) for e in VL]+[(x[0],x[1]) for x in controls(n,2,10,99,300)]+[(f"page mix {e} {i}",pagemix(e,6800,i)) for e in VL for i in range(5)]
    jobs=[];H=[]
    for k,s in I:
        h,K=disguise(s,7); T=S(h,130); H.append((k,K,T)); jobs+=[(T,G,1000+q) for q in range(8)]
    R=solvemany(jobs,6,30,threads=4); D=collections.defaultdict(list); sol={}
    for z,(k,K,T) in enumerate(H):
        r=R[8*z:8*z+8]; a=[float(agree(x,4)[:100].mean()) for x in r]; al=sorted([y for x in r for y in x],key=lambda y:-y[0]); m=al[:8]; b=float((np.array([c for _,c in m])==m[0][1]).mean(0)[:100].mean())
        D["VOYNICH" if "VOY" in k else "page mix" if "mix" in k else k.split("|")[2].split()[0]].append((round(np.mean(a),3),round(b,3))); 
        if "VOY" in k: print(k,"8 runs of 6:",np.round(a,2),"mean",round(np.mean(a),3),"best 8 of 48 agree",round(b,3)); sol[k]={K[w]:G.names[j] for w,j in list(zip(T.names,m[0][1]))[:100]}
    for k,v in D.items(): print(k,"mean of 8 runs:",sorted(x for x,_ in v),"| best 8 of 48:",sorted(y for _,y in v))
    a,b=sol.values(); w=[x for x in a if x in b]; print("common words given the same Hungarian word in ZL and IT:",sum(a[x]==b[x] for x in w),"of",len(w))
