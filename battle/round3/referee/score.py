"""2. the corrected grille through the judges, unedited, 40 texts per match (seeds as in round three); and the drift wheel's round three texts through the detective -> score.pkl"""
import sys,os; from pathlib import Path
A=Path(__file__).resolve().parent; sys.path.insert(0,str(A.parent))
import judge3 as J3; from judge3 import *; from collections import defaultdict
def texts(i,r): return get(i,r) if i in("drift","grille") else parse((A/f"texts/{i}.{r}.txt").read_text(encoding="utf8"))
_h={}
def lst(a):
    i,r,ns=a
    if r not in _h: L,J=halves(*ROUNDS[r]); _h[r]=(L,ref(J),set(T.words_of(L)))
    L,rj,v=_h[r]; X=texts(i,r); return i,r,ns,[j1.full(X[n],rj,v,r,L,9000+n) for n in ns]
def dt(a): i,r=a; return i,r,j2.job((i,r,False,texts(i,r),True))[2]
def cp(a): i,r,n=a; j1.get=texts; return i,r,j1.cjob((i,r,n))[2]
if __name__=="__main__":
    I=("grille_fixed","grille_careful"); L=defaultdict(dict); D={}; C=defaultdict(list)
    with PPE(4) as p:
        for i,r,ns,m in p.map(lst,[(i,r,tuple(range(k,k+5))) for i in I for r in ROUNDS for k in range(0,40,5)]+[("grille",r,(0,1,2)) for r in ROUNDS]): L[i,r].update(zip(ns,m))
        print("lists done",flush=True)
        for i,r,o in p.map(dt,[(i,r) for i in I+("drift",) for r in ROUNDS]): D[i,r]=dict(plain=o["plain"],boost=o["boost"],hard=o["hard"]); print(i,r,"detective %.2f"%(100*np.mean([J3.total_(x) for x in o["plain"]])),flush=True)
        for i,r,v in p.map(cp,[(i,r,n) for i in I for r in ROUNDS for n in range(8)]): C[i,r].append(v)
    print({k:np.round(np.mean(v,axis=0),1).tolist() for k,v in C.items()})
    pickle.dump((dict(L),D),open(A/"score.pkl","wb"))
