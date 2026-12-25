"""Re-reads the stored rows: other cuts, unreported comparisons, mark 3 by kind of book, size ladder uncertainty."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from st_judge import *
X,C,V,F,L,M=[load(p) for p in("exam","ctl","voy","even","ladder","mix")]
for n in("star","bath"):
    print("####",n)
    for q in KS+("own",):
        g={k:sorted(top(R,q)[q] for kk,R in C.items() if kk.startswith(n) and k in kk) for k in("shuffled","join+place","copy-change")}
        for e in("ZL","IT"):
            v=top(V[f"{n}|{e}|VOYNICH"],q)[q]; me=sorted(top(R,q)[q] for kk,R in C.items() if kk.startswith(f"{n}|{e}|"))
            print(f" {q:7s}{e} Voynich {v:.3f} | above", {k:f"{sum(v>x for x in z)}/{len(z)} (max {z[-1]:.3f})" for k,z in g.items()},"| own-transliteration controls above",sum(v>x for x in me),"of",len(me))
    ex={k:R for k,R in X.items() if k.startswith(n)}; cw=max(top(R)["wagree"] for k,R in C.items() if k.startswith(n))
    up=[(k.split("|")[1],top(R)) for k,R in ex.items() if not k.endswith(NOG) and top(R)["wagree"]>cw and top(R)["same"]]
    for t,f in(("all",lambda k:1),("gospels",lambda k:k.startswith("gospel")),("not gospels",lambda k:not k.startswith("gospel"))):
        z=[d for k,d in up if f(k)]; a=sum(d["sureright"] for d in z); b=sum(d["nsure"] for d in z); print("  mark 3",t,len(z),"books",a,b,round(100*a/b)); 
        if t!="gospels":
            r=np.random.default_rng(1); s=[]; ar=np.array([(d["sureright"],d["nsure"]) for d in z])
            for _ in range(4000): i=r.integers(0,len(ar),len(ar)); q=ar[i].sum(0); s.append(q[0]/q[1])
            print("     by-book bootstrap 95%",np.percentile(s,[2.5,97.5]).round(2),"mean of books",round(np.mean([d["sureright"]/d["nsure"] for d in z if d["nsure"]]),2))
    hv=[(top(R,"halves")) for k,R in ex.items() if not k.endswith(NOG) and top(R,"halves")["same"] and top(R,"halves")["halves"]>max(top(Q,"halves")["halves"] for kk,Q in C.items() if kk.startswith(n))]
    print("  mark 3 in its first wording (words on which the halves agree):",sum(d["agright"] for d in hv),sum(d["nag"] for d in hv))
    for k,R in ex.items():
        if k.endswith(NOG[1:]): b=top(R); print("  no guide in its language:",k,round(b["wagree"],2),b["guide"],"cut",round(cw,3))
print("#### ladder, clean, bootstrap over the six books")
r=np.random.default_rng(1)
Z={s:np.array([(R[0]["sureright"],R[0]["nsure"]) for k,R in L.items() if k.startswith(f"{s}|") and k.endswith("clean")]) for s in(4000,7000,10000,15000,20000,40000,80000)}
for s,z in Z.items():
    b=[]; 
    for _ in range(4000): q=z[r.integers(0,6,6)].sum(0); b.append(q[0]/max(q[1],1))
    print(s,z.tolist(),round(z[:,0].sum()/z[:,1].sum(),2),np.percentile(b,[2.5,97.5]).round(2),"mean of books",np.mean(z[:,0]/np.maximum(z[:,1],1)).round(2))
D=[]
for _ in range(4000): i=r.integers(0,6,6); a=Z[20000][i].sum(0); b=Z[10000][i].sum(0); D.append(a[0]/a[1]-b[0]/b[1])
print("20,000 minus 10,000:",np.percentile(D,[2.5,50,97.5]).round(2),"share above 0",np.mean(np.array(D)>0))
print("#### even test per pair (share right)")
for n in("star","bath"):
    for t,l in(("Latin","latin"),("Castilian","castilian")):
        a=[top(R)["right"]/top(R)["of"] for k,R in F.items() if k.startswith(n) and "mixed "+t in k]; b={k.split("one book ")[1][:20]:round(top(R)["right"]/top(R)["of"],2) for k,R in F.items() if k.startswith(n) and "one book "+l in k}; bb=sorted(b.values()); print(n,t,"mix",np.round(a,2),round(np.mean(a),2),"one",b,"mean",round(np.mean(bb),2),"without the worst book",round(np.mean(bb[1:]),2),"median",bb[2],"| pairs mix>one by all 25:",np.mean([x>y for x in a for y in bb]))
