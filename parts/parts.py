import sys; SRC=open("cube/data.py",encoding="utf8").read(); exec(SRC.split("O={}; print")[0]); from scipy.optimize import linear_sum_assignment as lsa
T["Latin medicine 2"]=f(B+"latin_platearius_practica.txt",.95); T["Castilian stones"]=f(B+"castilian_lapidario_alfonso_x.txt"); T["Italian colours"]=f(B+"italianmed_libro_dei_colori_sec15.txt")
K=(20,20,18); P={t:(lambda e:[e[x] for x in w])(edges(w)) for t,w in T.items()}; REL=[("in",0,1),("in",1,2),("in",0,2)]+[("next",a,b) for a in range(3) for b in range(3)]
def rel(p,r): k,a,b=r; return ([x[a] for x in p],[x[b] for x in p]) if k=="in" else ([x[a] for x in p[:-1]],[x[b] for x in p[1:]])
nm=["beg","mid","end"]; print("WIRING, bits (x100)\n"+" "*22+" ".join(f"{(nm[a]+('-' if k=='in' else '>')+nm[b]):>8s}" for k,a,b in REL)); W={}
for t,p in P.items(): W[t]=np.array([mi(*rel(p,r)) for r in REL]); print(f"{t:22s}"+" ".join(f"{100*x:8.1f}" for x in W[t]),flush=True)
def tabs(p):
    top=[[x for x,_ in Counter(q[s] for q in p).most_common(K[s])] for s in range(3)]; ix=[{x:i for i,x in enumerate(a)} for a in top]; R=[]
    for r in REL:
        a,b=rel(p,r); m=np.zeros((K[r[1]],K[r[2]]))
        for x,y in zip(a,b):
            if x in ix[r[1]] and y in ix[r[2]]: m[ix[r[1]][x],ix[r[2]][y]]+=1
        e=m.sum(1,keepdims=True)*m.sum(0,keepdims=True)/m.sum(); z=np.arcsinh((m-e)/np.sqrt(e+.5)); R.append(z/np.linalg.norm(z))
    return top,R
Q={t:tabs(p) for t,p in P.items()}
def match(s,t,starts=60):
    A,Bb=Q[s][1],Q[t][1]; best=(-9,None)
    for _ in range(starts):
        X=[rng.permutation(k) for k in K]; old=-9
        for it in range(40):
            for u in rng.permutation(3):
                C=np.zeros((K[u],K[u]))
                for (k,a,b),Ra,Rb in zip(REL,A,Bb):
                    if a==u: C+=Ra[:,:]@(Rb[:,X[b]]).T
                    if b==u: C+=Ra.T@Rb[X[a],:]
                X[u]=lsa(-C)[1]
            sc=sum((Ra*Rb[np.ix_(X[a],X[b])]).sum() for (k,a,b),Ra,Rb in zip(REL,A,Bb))/len(REL)
            if sc<=old+1e-9: break
            old=sc
        if sc>best[0]: best=(sc,[x.copy() for x in X])
    ok=n=0
    for u in range(3):
        bt=Q[t][0][u]
        for i,x in enumerate(Q[s][0][u]):
            if x in bt: n+=1; ok+=bt[best[1][u][i]]==x
    return best[0],ok,n,best[1]
print("\nBLIND MATCHING: fit, same-spelled pieces paired right"); same=[("Latin medicine","Latin herbal"),("Latin medicine","Latin stars"),("Latin herbal","Latin stars"),("Latin medicine","Latin medicine 2"),("Castilian","Castilian stones"),("Italian","Italian colours")]
for a,b in same: s,ok,n,_=match(a,b); print(f"  one language: {a} / {b}: fit {s:.2f}, right {ok} of {n} ({100*ok/max(1,n):.0f}%)",flush=True)
for a,b in(("Latin medicine","Italian"),("Latin herbal","Castilian"),("Latin medicine","German"),("Latin medicine","Old Turkish"),("Italian","Castilian")): print(f"  two languages: {a} / {b}: fit {match(a,b)[0]:.2f}",flush=True)
G=["Latin medicine","Latin herbal","Latin stars","Italian","Castilian","German","Old Turkish"]; print("\nfit onto:"+" "*18+" ".join(f"{x[:12]:>13s}" for x in G))
for t in("Voynich A","Voynich B","Fake: letter chain","Fake: self-copying"): print(f"{t:26s} "+" ".join(f"{match(t,g,40)[0]:13.2f}" for g in G),flush=True)
