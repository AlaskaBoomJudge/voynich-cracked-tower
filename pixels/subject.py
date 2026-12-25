from cliff2 import *
from itertools import combinations
# pages by scribe, spelling type, picture kind; paragraph words without top lines and line edges; whole sheets shuffled
I={}
for n,L in PG:
    m=meta.get(n,{}); q=[w for l in L if not l[1] for w in l[0][1:-1]]
    if len(q)>=30 and "H" in m: I[n]=(m["H"],m.get("L","?"),m["I"],m["Q"]+m.get("B","?"),np.mean([f6[w] for w in q],0)/60,len(q))
print(sorted(Counter(v[:3] for v in I.values()).items()))
def like(A,B,same):
    s=[];
    for a in A:
        for b in B:
            if same and a[3]==b[3]: continue
            s.append(((a[4]-b[4])**2).mean())
    return np.mean(s)
def noise(A): return np.mean([1/a[5] for a in A])
def dist(A,B): # squared distance beyond luck from page size (each feature has variance about 1-p over its share)
    return like(A,B,False)-NV*(noise(A)+noise(B))
pp=np.concatenate(fr); NV=np.mean((1-pp))
def inside(A): return like(A,A,True)-NV*2*noise(A)
S=lambda h=None,l=None,i=None:[v for v in I.values() if (h is None or v[0]==h) and (l is None or v[1]==l) and (i is None or v[2]==i)]
def test(t,A,B,K=2000):
    ob=dist(A,B)-(inside(A)+inside(B))/2; al=A+B; sh=sorted({a[3] for a in al}); k={s:(sum(a[3]==s for a in A)>sum(a[3]==s for a in B)) for s in sh}; na=sum(k.values()); c=0;T=0
    from math import comb
    mc=comb(len(sh),na)
    for _ in range(min(K,300)):
        ch=set(rng.permutation(sh)[:na]); a=[x for x in al if x[3] in ch]; b=[x for x in al if x[3] not in ch]
        try: v=dist(a,b)-(inside(a)+inside(b))/2
        except Exception: continue
        T+=1; c+=v>=ob
    print(f"{t:62s} gap {100*ob:6.1f}  luck p {(c+1)/(T+1):.3f}  ({len(A)} and {len(B)} pages, {len(sh)} sheets)",flush=True)
print("SAME scribe and spelling type, DIFFERENT pictures")
test("scribe 1 A: plants v jars",S("1","A","H"),S("1","A","P")); test("scribe 2 B: plants v bathing",S("2","B","H"),S("2","B","B"))
for h,l,i,j in(("3","B","H","S"),("3","B","H","T"),("3","B","S","T"),("1","A","H","T")):
    if len(S(h,l,i))>2 and len(S(h,l,j))>2: test(f"scribe {h} {l}: {i} v {j}",S(h,l,i),S(h,l,j))
print("SAME pictures, DIFFERENT scribe or type")
test("plants: scribe 1 A v scribe 2 B",S("1","A","H"),S("2","B","H")); 
if len(S("3","B","H"))>2: test("plants B: scribe 2 v scribe 3",S("2","B","H"),S("3","B","H"))
print("DIFFERENT pictures and scribe, same type"); test("bathing (2) v star list (3)",S("2","B","B"),S("3","B","S"))
