"""The C# search against the Python search it replaces (match2.island), same text, same guide, same stages."""
import sys,os; A=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(A,".."))
from st_run import *
from match2 import island
if __name__=="__main__":
    with Pool(3) as p:
        for k in("latin_platearius_practica","classic_celsus","castilian_sevillana_medicina"):
            h,K=disguise(cut(tup(k),9907),7); T=S(h,130); g="Castilian all" if k[0]=="c" and k[1]=="a" else "Latin all"; G=guides((k,))[g]; st=((40,60),(80,130),(len(T.names),220)); gs=set(G.names)
            rt=lambda c:sum(K[w]==G.names[j] for w,j in list(zip(T.names,c))[:100])
            C=solvemany([(T,G,3)],6,30,threads=2)[0]; P_=sorted(p.map(island,[(T,G,900+i,30,st) for i in range(6)],chunksize=1),key=lambda z:-z[0])
            for n,R in(("C#",C),("python",P_)): print(k,g,n,"values",[round(v) for v,_ in R],"right",[rt(c) for _,c in R],"of",sum(K[w] in gs for w in T.names[:100]),"agree4",round(agree(R,4)[:100].mean(),2),flush=True)
