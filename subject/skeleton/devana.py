import sys;sys.path.insert(0,"subject/skeleton")
from model import *
R=pickle.load(open("subject/skeleton/dev.pkl","rb"));TR=R
if len(sys.argv)>1: R=pickle.load(open(f"subject/skeleton/{sys.argv[1]}.pkl","rb"))
SEC4=list(SEC)
for nm,c in SETS.items():
    c=list(c);M={l:train(TR,c,50,l) for l in("LA","CA","IT")}
    for N in(30,50,100):
        print(f"{nm:12s} N={N}",end=" ")
        for s in SEC4:
            D=[(l,d) for n,l,ss,NN,k,d in R if k=="real" and ss==s and NN==N]; a=[auc(pred(M[l],d["X"][:,c]),d["y"]) for l,d in D]; b=[auc_f(pred(M[l],d["X"][:,c]),d["y"],d["cnt"]) for l,d in D]
            print(f"| {s} {np.nanmedian(a):.2f} like-freq {np.nanmedian(b):.2f}",end=" ")
        print()
print("fixed score",[round(np.nanmedian([auc(fixed(d["X"]),d["y"]) for n,l,ss,NN,k,d in R if k=="real" and ss==s and NN==50]),2) for s in SEC4],"loose",)
c=list(SETS["all"]);M={l:train(TR,c,50,l) for l in("LA","CA","IT")};m=train(TR,c);print("weights",dict(zip(NAMES,m[2].round(2))))
for s in SEC4:
    for kk in("loose","loose3","loose5","messy"):
        D=[(l,d) for n,l,ss,NN,k,d in R if k==kk and ss==s]; print(kk,s,round(np.nanmedian([auc(pred(M[l],d["X"][:,c]),d["y"]) for l,d in D]),2))
    P=[(pred(M[l],d["X"][:,c]),d["y"]) for n,l,ss,NN,k,d in R if k=="real" and ss==s and NN==50]; p=np.concatenate([x for x,_ in P]);y=np.concatenate([x for _,x in P])
    print("  p>.8: words",(p>.8).sum()/len(P),"right",y[p>.8].mean().round(2),"base",y.mean().round(2))
print("\ntext numbers, median [10,90]% and share of books above own fake")
for s in SEC4:
    base={}
    for k in("real","loose","loose3","loose5","messy","deal","copy","copy hard","chain","seam","seam+page"):
        T=[(n,tstats(d,pred(M[l],d["X"][:,c]))) for n,l,ss,NN,kk,d in R if kk==k and ss==s and NN==50]
        if k=="real": base={n:t for n,t in T}
        print(f"{s} {k:10s}"," ".join(f"{q} {np.median([t[q] for _,t in T]):.2f}({np.mean([base[n][q]>t[q] for n,t in T]):.2f})" for q in T[0][1]))
