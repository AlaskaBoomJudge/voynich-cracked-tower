from odd import *
from multiprocessing import Pool
N=8000; K=(1,2,3,4)
def parts(w):
    m=re.match(r"^(q?o?|y|d|s|)(.*?)((?:e*[oa]?i*[nrlmsd]?y?))$",w); return m.groups()
def table_book(W,rng):
    P=list(zip(*[parts(w) for w in W])); out=[]
    while len(out)<len(W):
        w="".join(rng.choice(c) for c in P)
        if w: out.append(w)
    return out
def job(a):
    kind,X,Y,seed=a; rng=random.Random(seed)
    if kind=="table": X,Y=table_book(X,rng),table_book(Y,rng)
    elif kind!="real": g=int(kind); RX,RY=Rule(X,g),Rule(Y,g); X,Y=[RX.make(rng) for _ in X],[RY.make(rng) for _ in Y]
    return kind,[[e[0] for e in excess(X,Y,k,rng)] for k in K],[excess(X,Y,2,rng)[0][1:]]
if __name__=="__main__":
    reps=int(sys.argv[1]) if len(sys.argv)>1 else 40
    T=[("ZL","data/raw/zl/ZL3b-n.txt",False,(("2","3"),("1","2"),("1","3"))),("IT","replication/IT2a-n.txt",False,(("2","3"),("1","2"),("1","3"))),("ZL, doubtful spaces joined","data/raw/zl/ZL3b-n.txt",True,(("2","3"),))]
    with Pool(max(2,os.cpu_count()-1)) as pool:
        for name,p,join,prs in T:
            V=voynich(p,join); print("==",name,{h:sum(map(len,v)) for h,v in V.items()},flush=True)
            for x,y in prs:
                S=[(cut(V[x],N,random.Random(i)),cut(V[y],N,random.Random(100+i))) for i in range(10)]
                jobs=[("real",*S[i],i) for i in range(10)]+[(g,*S[i%10],1000+i) for g in("3","5","table") for i in range(reps if (x,y)==("2","3") and not join else reps//2)]
                R=collections.defaultdict(list); ob=[]
                for kd,e,o in pool.imap_unordered(job,jobs):
                    R[kd].append(e)
                    if kd=="real": ob.append(o[0])
                print(f"-- scribes {x} and {y}: odd words found {st.mean(o[0] for o in ob):.0f}, expected at 2 back {st.mean(o[1] for o in ob):.0f}")
                for h,hn in ((0,"odd"),(1,"likely")):
                    for kd,lab in(("real","Voynich"),("3","rule, 3 back"),("5","rule, 5 back"),("table","three-part table")):
                        print(f"   {hn:7s}{lab:18s}"+"".join(f" | {k} back {st.mean(r[i][h] for r in R[kd]):+5.1f} [{min(r[i][h] for r in R[kd]):+5.1f},{max(r[i][h] for r in R[kd]):+5.1f}]" for i,k in enumerate(K)),flush=True)
