"""Is the jump the whole page (as a key would make it) or only foot-of-front against head-of-back? And the side of the sheet, by section. With power."""
import sys; sys.path[:0]=["jumpslide/attack","jumpslide"]
from b_known import *
def whole(P):
    """claimant's piece vectors; per section and sheet"""
    W=R.Text({n:[(l[0],l[3]) for l in L] for n,L in P.items()}).pieces(5); o={}
    for g in G:
        K=5 if g in LONG else 2; q={}
        for s,ns in G[g].items():
            u={R.UNIT[n]["pos"]:n for n in ns if n in W and R.UNIT[n]["ok"]}; A=R.Acc()
            def add(k,n,i,m,j): A.add(k,float(W[n][0][i]@W[m][0][j]),W[n][1][i]*W[m][1][j])
            for n in u.values():
                for i in range(K):
                    for j in range(i): add("page",n,j,n,i); add(f"d{i-j}",n,j,n,i)
                add("ends",n,0,n,K-1)
            for a,c,k in(("af","ab","leaf"),("bf","bb","leaf"),("af","bb","side"),("ab","bf","side"),("af","bf","diag"),("ab","bb","diag")):
                if a in u and c in u:
                    for i in range(K):
                        for j in range(K):
                            if i!=j: add(k,u[a],i,u[c],j); k!="leaf" and add("other leaf",u[a],i,u[c],j)
                    if k=="leaf": add("turn",u[a],K-1,u[c],0); add("reverse",u[a],0,u[c],K-1)
            q[s]=A
        o[g]=q
    return o
T_=[("page","leaf"),("d1","turn"),("ends","turn"),("ends","reverse"),("leaf","other leaf"),("side","diag"),("side","leaf"),("leaf","diag")]
def con(o,a,c,gs,rng):
    d=[((A.r(a)-A.r(c))*1e3,1/(1/A[a][1]+1/A[c][1])**.5) for g in gs for A in o[g].values() if a in A and c in A]; return test(np.array([x for x,_ in d]),np.array([w for _,w in d]),rng,2000) if len(d)>2 else (np.nan,1.,0)
GS=[(g[:9].strip(", "),[g]) for g in G]+[("plants A+B",[g for g in G if g[:5]=="plant"]),("long",LONG),("all",list(G))]
def job2(a): l,sp,k=a; o=whole(plant(*sp[:2],k,*sp[2:])); r=np.random.default_rng(k); return l,{(a,c,n):con(o,a,c,gs,r) for a,c in T_ for n,gs in GS}
if __name__=="__main__":
    rng=np.random.default_rng(1); V={}
    for s in("ZL","IT"):
        o=whole(load(s)); V[s]={(a,c,n):con(o,a,c,gs,rng) for a,c in T_ for n,gs in GS}
        for n,gs in GS:
            C=R.Acc(); [C.add(k,*v) for g in gs for A in o[g].values() for k,v in A.items()]; print(s,n,{k:round(C.r(k)*1e3,2) for k in("page","d1","ends","turn","reverse","leaf","side","diag") if k in C})
    KI={"key per page":("page",.7),"key per page, half":("page",.5),"sheet key + page key":("sheet+page",.7),"sheet+page+random":("sheet+page+random",.7),"sheet+side+random":("sheet+side+random",.7),"sheet key + smooth drift":("sheet+drift",.7),"key per side, a quarter":("sheet+sheet+sheet+side",.7)}; Q=defaultdict(list)
    KI["key per side, a quarter"]=("sheet+side+drift+none",.7)
    with PPE(5) as p:
        for l,x in p.map(job2,[(l,s,k) for l,s in KI.items() for k in range(40)]): Q[l].append(x)
    for a,c in T_:
        print(f"\n{a} minus {c}")
        for n,_ in GS:
            print(f"  {n:10s} ZL {V['ZL'][a,c,n][0]:+.2f} p {V['ZL'][a,c,n][1]:.3f} IT {V['IT'][a,c,n][0]:+.2f} p {V['IT'][a,c,n][1]:.3f} n{V['ZL'][a,c,n][2]} || mean, share fired, share at or below ZL: "+" | ".join(f"{l}: {np.mean([x[a,c,n][0] for x in q]):+.1f} {np.mean([x[a,c,n][1]<=.05 for x in q]):.2f} {np.mean([x[a,c,n][0]<=V['ZL'][a,c,n][0] for x in q]):.2f}" for l,q in Q.items()))
    v,Q=pickle.load(open("jumpslide/attack/b.pkl","rb")); print("\nMy line-distance turn: share of planted runs at or below ZL")
    for l,q in Q.items(): print(f"  {l:36s}",{k[8:]:round(np.mean([o[k][0]<=v[k][0] for o in q]),2) for k in v if k[:7]=="my turn"})
