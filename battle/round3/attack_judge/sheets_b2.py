"""(b) sheet swings of the Kestrel-skribe lead measured afresh: A 30 draws of 8 sheets x 10 texts, B all 3 pairs x 40 texts, 34 tests only -> sheets_b2.pkl"""
import judge3 as j3,random,pickle,sys,time; from judge3 import *; H=Path(__file__).resolve().parent
def draws_(r): g=random.Random(77+int(r[1])); return [tuple(sorted(g.sample(range(12),8))) for _ in range(30)] if r[0]=="A" else [(0,1),(0,2),(1,2)]
def f(a):
    i,r,n,k=a; L,J=halves(*ROUNDS[r]); J2=j1.cut(J,k); t=lambda m:{("Round one",x):v for x,v in m.items()}
    if i=="0": return a,(t(measure(L,ref(J2),set(T.words_of(J2)),0,12)) if n else t(measure(J2,ref(J2),set(T.words_of(L)),0,12)))
    return a,t(measure(j1.cut(get(i,r)[n],k),ref(J2),set(T.words_of(L)),9000+n))
if __name__=="__main__":
    t0=time.time(); JB=[]
    for r in ROUNDS:
        for q,k in enumerate(draws_(r)):
            m=10 if r[0]=="A" else 40; JB+=[("0",r,0,k),("0",r,1,k)]+[(i,r,(m*q+n)%40,k) for i in ("kestrel","skribe") for n in range(m)]
    with PPE(4) as p: O=dict(p.map(f,JB,chunksize=6))
    pickle.dump(O,open(H/"sheets_b2.pkl","wb")); print(len(O),round(time.time()-t0),"s")
