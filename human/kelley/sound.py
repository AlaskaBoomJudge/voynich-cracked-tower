from test import *
import re
def light(w):
    for a,b in (("ph","f"),("ck","k"),("ch","k"),("qu","k")): w=w.replace(a,b)
    w=w.translate(str.maketrans("cqzyjvw","kksiiuu")); w=re.sub(r"(?<=[aeiou])h","",w); return re.sub(r"(.)\1+",r"\1",w)
def heavy(w): w=light(w).replace("th","t").translate(str.maketrans("bdgmeo","ptkniu")); return re.sub(r"(.)\1+",r"\1",w)
G={"as spelled":lambda w:w,"light":light,"heavy":heavy}
def cnt(L,g,rp,reps=100):
    rows=[[(w,g(w)) if w and len(w)>=3 else None for w,_ in r] for _,r in L]; pool=[w for r in rows for w in r if w]
    f=lambda R:sum(a[0]!=b[0] and min(len(a[1]),len(b[1]))>1 and H.near(a[1],b[1])>0 for r in R for a,b in zip(r,r[1:]) if a and b); o=f(rows); e=0
    for _ in range(reps): rp.shuffle(pool); it=iter(pool); e+=f([[next(it) if w else None for w in r] for r in rows])/reps
    return [o,e]
SW={"k":"ckq","c":"ckq","q":"ckq","s":"sz","z":"sz","i":"iy","y":"iy","u":"uv","v":"uv","f":["f","ph"]}
def plant(U,share,r):
    o={}
    for k,L in U.items():
        W=[w for _,x in L for w,_ in x if w]; r.shuffle(W); it=iter(W); X=[]
        for op,x in L:
            y=[]
            for i in range(len(x)):
                w=next(it)
                if i and r.random()<share and len(y[-1])>2: j=r.randrange(len(y[-1])); w=y[-1][:j]+r.choice("aeionrlmst")+y[-1][j+1:]
                y.append(w)
            X.append((op,[("".join(r.choice(SW[c]) if c in SW and r.random()<.3 else c for c in w),False) for w in y]))
        o[k]=X
    return o
if __name__=="__main__":
    K=T["Kelley, dictated"]; r=random.Random(5); X={n:T[n] for n in ("Kelley, dictated","Volunteers","Latin (Pliny)")}; X.update({f"PLANT {int(100*s)}% near-twins, loosely spelled":plant(K,s,r) for s in (0,.02,.05)})
    print("\n=== sound-alikes next door, 3+ letters")
    for n,U in X.items():
        for g in G: c=[cnt(L,G[g],rp) for L in U.values()]; print(f"{n:44s}{g:11s}",ci(c,q(0),rg),"found",sum(x[0] for x in c),"expected %.1f"%sum(x[1] for x in c),flush=True)
    p=collections.Counter((a,b) for L in K.values() for _,x in L for (a,_),(b,_) in zip(x,x[1:]) if min(len(a),len(b))>2 and a!=b and H.near(light(a),light(b))>0); print("Kelley pairs, light:",list(p)[:30])
