"""Does the fast solver give the same score and answers as match2.py?"""
from st_base import *
import time
if __name__=="__main__":
    for e in("ZL","IT"):
        v=vtext(e,"12345"); print(e,{nm:(len([1 for x in v if x[0][1] in pg]),len(pg),size([x for x in v if x[0][1] in pg])) for nm,pg in(("star",STAR),("bath",BATH))},"all",size(v),len(v))
    B=lang("latin")
    for h in("latin_platearius_practica","latin_michael_scot_liber_introductorius"):
        G=S([x for a,v in B.items() if a!=h for x in v],220); H,K=disguise(cut(B[h],9907),7); T=S(H,130); gs=set(G.names); right=lambda c:sum(K[w]==G.names[j] for w,j in list(zip(T.names,c))[:100] if K[w] in gs)
        for isl,n0,st in((8,40,9000),(16,40,9000),(16,40,60000)):
            t=time.time(); R=solvemany([(T,G,1)],isl,n0,st)[0]; Q=terms(T,G); L=linear(T,G); print(h[:20],isl,n0,st,"sec",round(time.time()-t,1),"best",[round(v) for v,_ in R[:6]],"value checked in python",round(value(Q,L,R[0][1]),1),"right",[right(c) for _,c in R[:6]],"of",sum(K[w] in gs for w in T.names[:100]),"agree",round(agree(R)[:100].mean(),2),flush=True)
        sh,f,c=truth(T,G); print("   value of the truth on shared words",round(f(c)),"best found on the same",round(f(R[0][1])))
