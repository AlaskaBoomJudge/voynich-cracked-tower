from vload import table
from label import label
from core import *
A=table("1","A","HP",True); B=table("2","B","HB",False); S3=table("3","B","S",False)
f=lambda T,i,t=lambda q:True:[(k,u) for k,u in sorted(T.items()) if k[0]==i and t(k[1]) and len(u)>=100]
Hq=lambda s:f(A,"H",lambda q:q[0] in s); st=f(S3,"S")
T=[("V1 scribe 1: plants v jars",f(A,"H"),f(A,"P"),500),("V2 scribe 2: plants v bathing",f(B,"H"),f(B,"B"),340),
 ("C1 scribe 1 plants: quires A-D v later",Hq("ABCD"),Hq("EFGOQ"),500),("C2 star list: first 3 sheets v last 3",st[:3],st[3:],700),("C3 scribe 1: later plants v jars",Hq("EFGOQ"),f(A,"P"),500),
 ("C4 plants: scribe 1 A v scribe 2 B",f(A,"H"),f(B,"H"),340),("C5 bathing (2) v star list (3)",f(B,"B"),st,700)]
if __name__=="__main__":
    print("gains in bits a word x1000: ALL, WORD beyond recipe, REC beyond words, CARRY to common words | p for the same")
    for n,a,b,c in T:
        rng=np.random.default_rng(7); U=[u for _,u in a+b]; y=[0]*len(a)+[1]*len(b); o,z,p=run(U,y,c,rng,K=200,draws=20)
        print(f"{n:42s} {len(a)} v {len(b)}",*(f"{1000*x:5.0f}" for x in o)," z",*(f"{x:5.1f}" for x in z)," p",*(f"{x:.3f}" for x in p)," ->",label(o,p),flush=True)
