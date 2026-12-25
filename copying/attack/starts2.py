"""Does 'signs are always added' fail only because the program marks too many lines? Same rule at rates that give the book's share of y,d,s,t line starts. 22 sheets, study's five numbers + share"""
import sys,random,math,numpy as np
from own import *; sys.path.insert(0,str(ROOT/"copying"))
import linestart as L
from firsts import sh
from starts import ls
K=["drop_first","second_sign","bare_bench","unknown","page"]
def f(t): r=L.lsm(t); a=ls(t); return [r[k] for k in K]+[a[0]-a[1],100*sh(t)["ydst"]]
if __name__=="__main__":
    A=L.ALL; r=np.array(f(A)); J=np.array([f(A[:i]+A[i+1:]) for i in range(len(A))]); se=np.sqrt((len(A)-1)/len(A)*((J-J.mean(0))**2).sum(0)); print("columns",K+["first minus inside","share ydst"]); print("book",r.round(1),"+-",se.round(1))
    for pf in (.63,.35,.2):
        for p in (0,1):
            X=np.array([f(L.V(L.ex,{**HIS,"prefer":p,"p_first":pf},random.Random(700+i)).write(A)) for i in range(30)]); print("rate",pf,"existing" if p else "added",X.mean(0).round(1),"z",((X.mean(0)-r)/np.hypot(se,X.std(0,ddof=1))).round(1),flush=True)
