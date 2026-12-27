"""Attack on across/: own likeness code; only the loader, page metadata and the book dealer are reused."""
import sys,itertools; sys.path[:0]=["across","choice","order"]
import numpy as np; from run import text,SHEETS,FOUR,R4,STAR,HAND,M,words,deal,seq,SP,need,grp; from collections import Counter
from pathlib import Path; from concurrent.futures import ProcessPoolExecutor
NS=[n for s in STAR for n in SHEETS[s]]; LV=[n[:-1] for n in NS if n[-1]=="r" and n[:-1]+"v" in NS]
def mat(P,ns,kind="pair",drop_first=False):
    """line x feature counts per page; paragraph top lines out, last word out"""
    V={}; O={}
    for n in ns:
        R=[]
        for w,top,end in P[n]:
            if top: continue
            c=Counter()
            for x in w[1 if drop_first else 0:-1]:
                q="^"+x+"$"; k={"pair":2,"tri":3,"word":len(q)}[kind]
                for i in range(len(q)-k+1): c[q[i:i+k]]+=1
            R.append(c)
            for f in c: V.setdefault(f,len(V))
        O[n]=R
    for n in ns:
        X=np.zeros((len(O[n]),len(V)),np.float32)
        for i,c in enumerate(O[n]):
            for f,v in c.items(): X[i,V[f]]=v
        O[n]=X
    return O
def prof(x): x=x.sum(0); return np.sqrt(x/max(x.sum(),1))
def cut(X,k,a=1/3): n=len(X); m=max(1,round(n*a)); return X[-m:] if k=="B" else X[:m]
def unit(D,sides=True):
    """mean profile off (separately for fronts and backs), then length 1"""
    o={}
    for s in ("r","v") if sides else ("rv",):
        k=[n for n in D if n[-1] in s]; m=np.mean([D[n] for n in k],0)
        for n in k: x=D[n]-m; o[n]=x/(np.linalg.norm(x)+1e-9)
    return o
def BA(O,a=1/3,sides=True): return unit({n:prof(cut(X,"B",a)) for n,X in O.items()},sides),unit({n:prof(cut(X,"T",a)) for n,X in O.items()},sides)
def leaf(O,lv,a=1/3): B,A=BA(O,a); return np.array([B[l+"r"]@A[l+"v"]-B[l+"v"]@A[l+"r"] for l in lv])
def flip(d):
    d=np.asarray(d,float)  # float32 sums missed exact ties in the first run
    n=len(d); S=np.array(list(itertools.product((1,-1),repeat=n))) if n<=12 else np.random.default_rng(0).choice((1,-1),(20000,n)); return float((abs(S@d)>=abs(d.sum())-1e-9).mean())
def shuf(O,r): return {n:X[r.permutation(len(X))] for n,X in O.items()}
def test(O,lv,r,N=1500,a=1/3):
    d=leaf(O,lv,a); z=np.array([leaf(shuf(O,r),lv,a).mean() for _ in range(N)]); return d,flip(d),(1+(abs(z-z.mean())>=abs(d.mean()-z.mean())).sum())/(N+1),z.std()
FS=[s for s in STAR if s!="T1"]; NM=["af","ab","bf","bb"]
def E44(O): B,A=BA(O); return np.array([[[B[R4[s][x]]@A[R4[s][y]] if x!=y else 0. for y in NM] for x in NM] for s in FS])
PR=list(itertools.permutations(range(4))); nm=lambda p:" ".join(NM[i] for i in p)
def ranks(E): return np.array([[sum(e[a,b] for a,b in zip(p,p[1:]))/3 for p in PR] for e in E])
TRUE={"F":(0,1,2,3),"O":(3,0,1,2),"I":(1,2,3,0),"bf bb af ab":(2,3,0,1)}
def deal2(W,o,r):
    s=[SHEETS_[NM[i]] for SHEETS_ in SP for i in TRUE[o] if NM[i] in SHEETS_]; k=need(s); 
    return deal(W,s,r.integers(len(W)-k))[0] if len(W)>k+10 else None
def book(a):
    f,k=a; r=np.random.default_rng(k*77+5); W=words(f); out=[]
    for o in TRUE:
        P=deal2(W,o,r)
        if P is None: continue
        O=mat(P,NS); d,pf,ps,_=test(O,LV,r,200); R=ranks(E44(O)).mean(0); out.append((o,(d>0).sum(),d.mean(),pf,ps,PR[R.argmax()]==TRUE[o],max(TRUE,key=lambda q:R[PR.index(TRUE[q])])==o))
    return out
if __name__=="__main__":
    r=np.random.default_rng(1); T={e:text(e) for e in("ZL","IT")}; f3=lambda x:np.round(x,3)
    print("1 LEAF ARROW, fronts and backs centered apart. p flip = exact sign flips of 11 leaves; p lines = lines shuffled inside each page (keeps page likeness)")
    for e in T:
        for kind in("pair","tri","word"):
            O=mat(T[e],NS,kind)
            for a in((1/3,) if kind!="pair" else (1/3,1/4,1/2)): d,p,q,s=test(O,LV,r,a=a); print(e,kind,round(a,2),f"mean {d.mean():+.3f} plus {(d>0).sum()}/11 p flip {p:.4f} p lines {q:.4f}",f3(d) if kind=="pair" and a==1/3 else "")
        O=mat(T[e],NS,"pair",True); d,p,q,_=test(O,LV,r); print(e,"first words out too",f"{d.mean():+.3f} {(d>0).sum()}/11 flip {p:.4f} lines {q:.4f}")
        O=mat(T[e],NS); k=[l for l in LV if l not in("f115",)]; O2={n:X for n,X in O.items() if n[:-1]!="f115"}; d,p,q,_=test(O2,k,r); print(e,"without 115",f"{d.mean():+.3f} {(d>0).sum()}/10 flip {p:.4f} lines {q:.4f}")
    print("\n2 DECAY: thirds of the front (rows: top middle bottom) against thirds of its own back (cols), minus other leaves' backs")
    for e in T:
        O=mat(T[e],NS); Q=[unit({n:prof(X[round(len(X)*i/3):round(len(X)*(i+1)/3)]) for n,X in O.items()}) for i in range(3)]
        print(e); print(f3(np.array([[np.mean([Q[i][l+"r"]@Q[j][l+"v"]-np.mean([Q[i][l+"r"]@Q[j][m+"v"] for m in LV if m!=l]) for l in LV]) for j in range(3)] for i in range(3)])))
        print("  inside a page: top-mid, mid-bottom, top-bottom",[round(float(np.mean([Q[i][n]@Q[j][n]-np.mean([Q[i][n]@Q[j][m] for m in NS if m!=n and m[-1]==n[-1]]) for n in NS])),3) for i,j in((0,1),(1,2),(0,2))])
    print("\n3 ALL 24 ORDERS inside the 5 full sheets, in-sheet joins only (no sheet order used)")
    for e in T:
        R=ranks(E44(mat(T[e],NS))); m=R.mean(0); o=np.argsort(-m); z=R[np.arange(5),r.integers(0,24,(40000,5))].mean(1)
        print(e,[(nm(PR[i]),round(float(m[i]),3)) for i in o[:6]],"| F rank",list(o).index(0)+1,"p of F with labels dealt %.4f"%(z>=m[0]-1e-9).mean())
        for q in list(TRUE)[1:]: d=R[:,0]-R[:,PR.index(TRUE[q])]; print("   F minus",q,f3(d),"mean %+.3f flip p %.4f"%(d.mean(),flip(d)))
        E=E44(mat(T[e],NS)); d=E[:,1,2]-E[:,2,1]; print("   inner face left>right minus right>left",f3(d),"flip p %.3f"%flip(d)); d=E[:,1,2]-E[:,3,0]; print("   inner face ab>bf minus bb>af (which leaf first)",f3(d),"flip p %.3f"%flip(d))
    print("\n4 WHAT FOLLOWS A BACK? likeness of its bottom with the top of a front, minus the mean of all other-leaf fronts")
    fr=[n for n in NS if n[-1]=="r"]; J={"inner face, ab>bf (F)":[(R4[s]["ab"],R4[s]["bf"]) for s in STAR],"next leaf in the binding":[(f"f{i}v",f"f{i+1}r") for i in range(103,116) if f"f{i}v" in NS and f"f{i+1}r" in NS],"next sheet, 105 to 103, bb>af":[(SP[i]["bb"],SP[i+1]["af"]) for i in range(5)],"next sheet, 103 to 105":[(SP[i]["bb" if "bb" in SP[i] else "bf"],SP[i-1]["af"]) for i in range(1,6) if "bb" in SP[i]],"outer face, bb>af (O)":[(R4[s]["bb"],R4[s]["af"]) for s in FS]}
    for e in T:
        B,A=BA(mat(T[e],NS)); K=lambda x,y:B[x]@A[y]-np.mean([B[x]@A[m] for m in fr if m[:-1]!=x[:-1]]); vs=[l+"v" for l in LV]
        for k,p in J.items():
            v=np.array([K(*q) for q in p]); z=[]
            ys=[y for _,y in p]
            while len(z)<4000:
                g=r.choice(len(fr),len(p),False); 
                if all(fr[i][:-1]!=x[:-1] for i,(x,_) in zip(g,p)): z.append(np.mean([K(x,fr[i]) for i,(x,_) in zip(g,p)]))
            print(e,k,f3(v),"mean %+.3f p %.4f"%(v.mean(),(1+(np.array(z)>=v.mean()).sum())/4001))
    print("\n5 OTHER SECTIONS, leaf arrow")
    G={}
    for s,p in FOUR.items():
        if s[0]!="T": G.setdefault(grp(p[0]),[]).extend(p)
    for e in T:
        al=[]
        for g,ns in G.items():
            if len(ns)<8: continue
            lv=[n[:-1] for n in ns if n[-1]=="r"]; d,p,q,_=test(mat(T[e],ns),lv,r,500); al+=list(d); print(e,g,f"{d.mean():+.3f} plus {(d>0).sum()}/{len(d)} flip {p:.3f} lines {q:.3f}")
        al=np.array(al); print(e,"all but stars",f"{al.mean():+.3f} {(al>0).sum()}/{len(al)} flip {flip(al):.3f}")
    print("\n6 BOOKS cut to the star pages"); big=[(str(p),k) for p in sorted(Path("data/raw/medieval_books").glob("*.txt")) if p.stat().st_size>80000 for k in range(3)]
    with ProcessPoolExecutor(8) as ex: B=[x for o in ex.map(book,big) for x in o]
    for o in TRUE: q=[x for x in B if x[0]==o]; print(o,len(q),"10+ of 11 plus %.2f, mean plus %.2f, flip p<=.05 and plus %.2f, lines p<=.05 and plus %.2f, exact order best of 24 %.2f, best of the 4 %.2f, mean size %.3f"%(np.mean([x[1]>=10 for x in q]),np.mean([x[2]>0 for x in q]),np.mean([x[3]<=.05 and x[2]>0 for x in q]),np.mean([x[4]<=.05 and x[2]>0 for x in q]),np.mean([x[5] for x in q]),np.mean([x[6] for x in q]),np.mean([x[2] for x in q])))
    print("\n7 PARAGRAPHS (ZL): how full are last lines, and are tall signs at page tops a page habit?")
    tall=set("ktpfKTPF"); P=T["ZL"]; C=lambda l:sum(map(len,l[0]))+len(l[0]); a=[];b=[];t=[];pt=[];ot=[]
    for n in NS:
        L=P[n]; md=np.median([C(l) for l in L if not l[2]])
        for i,l in enumerate(L):
            if l[2]: (b if i==len(L)-1 else a).append(C(l)/md>=.85)
            h=any(x in tall for x in l[0][0][:2]); (t if i==0 else pt if l[1] else ot).append(h)
    print("full last lines: page ends %d/%d, other paragraph ends %d/%d"%(sum(b),len(b),sum(a),len(a)),"| tall start: page tops %d/%d, other paragraph tops %d/%d, other lines %d/%d"%(sum(t),len(t),sum(pt),len(pt),sum(ot),len(ot)))
