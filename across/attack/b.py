"""Second batch: which leaf first, power of each null, transcriber drift, the starting end."""
import sys; sys.path[:0]=["across/attack"]
from a import *
BO=sorted(NS,key=lambda n:(int(n[1:-1]),n[-1])); FO=seq(SP,"F",0); IN=[(s["ab"],s["bf"]) for s in SP]; BD=[(x,y) for x,y in zip(BO,BO[1:]) if x[-1]=="v" and int(y[1:-1])==int(x[1:-1])+1]
OG=[n for s,p in FOUR.items() if s[0]!="T" for n in p]
def joins(O):
    B,A=BA(O); fr=[n for n in O if n[-1]=="r"]; K=lambda x,y:B[x]@A[y]-np.mean([B[x]@A[m] for m in fr if m[:-1]!=x[:-1]])
    inn=np.array([K(*q) for q in IN]); bd=np.array([K(*q) for q in BD]); d=np.array([K(s["ab"],s["bf"])-K(s["bb"],s["af"]) for s in SP[:5]])
    bs=np.array([K(SP[i]["bb"],SP[i+1]["af"]) for i in range(5)]); rv=np.array([K(SP[i]["bb"] if "bb" in SP[i] else SP[i]["bf"],SP[i-1]["af"]) for i in range(1,6)])
    return inn,bd,d,bs,rv
def others(O):
    G={}
    for s,p in FOUR.items():
        if s[0]!="T": G.setdefault(grp(p[0]),[]).extend(p)
    return np.concatenate([leaf({n:O[n] for n in v},[n[:-1] for n in v if n[-1]=="r"]) for v in G.values() if len(v)>=8])
def bk(a):
    f,k=a; r=np.random.default_rng(900+k); W=words(f); o=[]
    for nm_,s in(("F",FO),("bound",BO),("bf first",[SPx[x] for SPx in SP for x in("bf","bb","af","ab") if x in SPx])):
        m=need(s)
        if len(W)>m+10: i,b,d,bs,rv=joins(mat(deal(W,s,r.integers(len(W)-m))[0],NS)); o.append((nm_,i.mean()-b.mean(),b.mean(),d.mean(),flip(d),(d>0).sum(),bs.mean()-rv.mean()))
    m=need(OG)
    if len(W)>m+10: d=others(mat(deal(W,OG,r.integers(len(W)-m))[0],OG)); o.append(("others",d.mean(),flip(d)))
    return o
if __name__=="__main__":
    big=[(str(p),k) for p in sorted(Path("data/raw/medieval_books").glob("*.txt")) if p.stat().st_size>80000 for k in range(4)]
    with ProcessPoolExecutor(8) as ex: B=[x for o in ex.map(bk,big) for x in o]
    for e in("ZL","IT"):
        i,b,d,bs,rv=joins(mat(text(e),NS)); print(e,"inner %.3f bound next leaf %.3f | ab>bf minus bb>af %s mean %+.3f flip p %.3f | next sheet 105 first %.3f, 103 first %.3f (5 joins each)"%(i.mean(),b.mean(),d.round(2),d.mean(),flip(d),bs.mean(),rv.mean()))
        x=others(mat(text(e),OG)); print("   leaf arrow outside the stars %+.3f flip %.3f"%(x.mean(),flip(x)))
    for k in("F","bound","bf first"):
        q=np.array([x[1:] for x in B if x[0]==k]); print("books written",k,len(q),"inner > bound next leaf %.2f, bound join mean %.3f, front leaf first by sign %.2f, 5 of 5 %.2f, 0 of 5 %.2f, 105-first sign %.2f"%((q[:,0]>0).mean(),q[:,1].mean(),(q[:,2]>0).mean(),(q[:,4]==5).mean(),(q[:,4]==0).mean(),(q[:,5]>0).mean()))
    q=[x for x in B if x[0]=="others"]; print("books: leaf arrow on the pages outside the stars",len(q),"right %.2f, right and flip p<=.05 %.2f, size %.3f"%(np.mean([x[1]>0 for x in q]),np.mean([x[1]>0 and x[2]<=.05 for x in q]),np.mean([x[1] for x in q])))
