import sys,os,random,collections
from concurrent.futures import ProcessPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,"..","alphabets"))
import voynich as V
from alph import core; from bill import *
CM=["o","e","y","a","d","l","k","t","r","s","q","p","m","ch","sh","in","iin","n","i"]
def text():
    R=[]
    for h in "123": R+=[tuple(core(w)) for w in V.W("ZL",h)]
    return R
def b(T,m,o): return bill(T,lambda t:[(m.get(u,u),s) for u,s in t],o)[0]*len(T)
def fix(T): return [tuple((("f",s) if u=="p" and s=="f" else (u,s)) for u,s in t) for t in T]
def rank(a):
    kind,x,n,seed=a; T=text(); r=random.Random(seed)
    if kind=="fake":
        P=[(i,j) for i,t in enumerate(T) for j,(u,s) in enumerate(t) if u==x and s==x]; S=set(r.sample(P,min(n,len(P)))); T=[tuple(("#","#") if (i,j) in S else z for j,z in enumerate(t)) for i,t in enumerate(T)]; q="#"
    else: q=x
    c=sum(u==q for t in T for u,_ in t); b0=b(T,{},2); d=sorted((b(T,{q:y},2)-b0,y) for y in CM); return kind,x,c,[(y,round(v,1)) for v,y in d[:5]],round(d[1][0]-d[0][0],1)
def whole(m): return b(text(),m,2)
if __name__=="__main__":
    c=collections.Counter(u for t in text() for u,_ in t); print("rare signs:",{k:v for k,v in c.items() if v<400}); real=[x for x in("c","h","g","b","j","u","x","v","z") if c[x]>=5]
    claim=dict(c="e",h="e",g="m",b="n",j="d")
    with ProcessPoolExecutor(6) as p:
        print("\nreal rare letters: best matches (change of the bill in bits; minus = cheaper), lead over the second")
        for _,x,n,d,g in p.map(rank,[("real",x,0,0) for x in real]): print(f"  {x} ({n} uses) REVA says {claim.get(x,'-')}: {d} lead {g}",flush=True)
        F=[("fake",x,n,s) for n in(10,80,120) for x in("e","m","iin","d","o","r","s","l") for s in(1,2)]; ok=collections.defaultdict(list)
        for _,x,n,d,g in p.map(rank,F): ok[n].append((x,d[0][0],g))
        print("\nproof, fake rare letters:")
        for n,v in ok.items(): print(f"  {n} uses: right sign first {sum(a==q for a,q,_ in v)} of {len(v)}; misses",[(a,q,g) for a,q,g in v if a!=q])
        M=[{},{"c":"e"},{"h":"e"},{"g":"m"},{"b":"n"},{"j":"d"},{"c":"e","h":"e","g":"m","b":"n","j":"d"},{"s":"r"}]; R=list(p.map(whole,M)); print("\nwhole text, bits:",round(R[0]),"| change:",[(" ".join(f"{a}={q}" for a,q in m.items()),round(v-R[0])) for m,v in zip(M[1:],R[1:])],"| words",len(text()))
