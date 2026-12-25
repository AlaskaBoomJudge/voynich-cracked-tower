import sys,os,itertools,collections,importlib.util as iu,random
from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(H,"..","units")]
from bill import *; from alph import *
def load(ed,h):
    s=iu.spec_from_file_location("units_runs",os.path.join(H,"..","units","runs.py")); m=iu.module_from_spec(s); s.loader.exec_module(m)
    return list(m.vlines({"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}[ed],h))
C={}
def W(ed,h):
    if (ed,h) not in C: C[ed,h]=load(ed,h)
    return C[ed,h]
def one(a):
    ed,h,k=a; w=W(ed,h); f=A[k]; seen={}
    for x in set(w):
        t=tuple(f(x)); clash=seen.get(t,x)!=x; seen[t]=x; assert not clash or k.startswith("parts"),(k,x)  # parts: 4 words clash (ei = a)
    r=best(w,f); c=collections.Counter(u for x in w for u,_ in f(x)); n=sum(c.values()); s=0; q=0
    for u,v in c.most_common(): s+=v; q+=1; \
    None
    q=0;s=0
    for u,v in c.most_common():
        if s>=.99*n: break
        s+=v; q+=1
    h1=-sum(v/n*math.log2(v/n) for v in c.values()); r.update(ed=ed,h=h,k=k,n99=q,len=n/len(w),h1=h1); return r
def pair(a):
    ed,h,x,y=a; f=core if x!="f" and y!="f" else (lambda w:[("f",s) if s=="f" else (u,s) for u,s in core(w)]); w=W(ed,h); o=3; g=relabel(f,{y:x}); return ed,h,x,y,bill(w,g,o)[0]-bill(w,f,o)[0]
if __name__=="__main__":
    J=[(e,h,k) for e in("ZL","IT") for h in "123" for k in A]
    with Pool(10) as p:
        R=p.map(one,J,chunksize=1)
        for e in("ZL","IT"):
            for h in "123":
                S=[r for r in R if r["ed"]==e and r["h"]==h]; m=next(r for r in S if r["k"]=="middle 18"); print(f"\n{e} scribe {h}: bits a word (against middle 18, +- error) | of it restoring | context | signs for 99% | signs a word | bits a sign alone")
                for r in sorted(S,key=lambda r:r["total"]):
                    d=[a-b for a,b in zip(r["per"],m["per"])]; bl=[sum(d[i:i+400])/len(d[i:i+400]) for i in range(0,len(d)-200,400)]; mu=sum(bl)/len(bl); se=(sum((x-mu)**2 for x in bl)/max(1,len(bl)-1)/len(bl))**.5
                    print(f"  {r['k']:30s}{r['total']:6.2f} ({r['total']-m['total']:+.2f} +- {se:.2f}) | {r['restore']:.2f} | {r['order']} | {r['n99']:3d} | {r['len']:.2f} | {r['h1']:.2f}")
        L=["o","a","e","y","d","l","r","s","q","ch","sh","k","t","p","f","m","iin","in"]; P=p.map(pair,[(e,h,x,y) for e in("ZL","IT") for h in "123" for x,y in itertools.combinations(L,2)],chunksize=4)
    T=collections.defaultdict(dict)
    for e,h,x,y,d in P: T[x,y][e+h]=d
    print("\nmerging two signs into one letter: change of the bill, bits a word, scribes 1,2,3 in ZL | IT (minus = cheaper as one letter). lowest 25 by worst case, then the middle of all")
    for (x,y),d in sorted(T.items(),key=lambda t:sum(t[1].values()))[:25]: print(f"  {x+'='+y:8s}",[round(d['ZL'+h],3) for h in "123"],"|",[round(d['IT'+h],3) for h in "123"])
    v=sorted(sum(d.values())/6 for d in T.values()); print("  middle",round(v[len(v)//2],3),"highest",round(v[-1],3))
