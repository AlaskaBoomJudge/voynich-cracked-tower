import sys; sys.path.insert(0,"tinyai"); from map import *; sys.path.insert(0,"starcheck")
u=lambda w:w.translate(UN); rng=np.random.default_rng(1)
allw=Counter(w for n in PG for _,_,w,_ in R[n]); print({k:sum(c for w,c in allw.items() if u(w)==k) for k in "saiin daiin raiin oechedy oroiir daar oraro ro ry choloro lr qoy adeeody shapchedyfchy odeeody shopchedyfchy orchedy oraiir orary cholory".split()})
print("f115r lines 1-12:"); L=defaultdict(list); [L[i].append(sc(b)) for i,q,w,b in R["f115r"]]; m={i:np.mean(v) for i,v in L.items()}
def blk(p,k):
    a=[sc(b) for i,q,w,b in R[p] if i<k]; b_=[sc(b) for i,q,w,b in R[p] if i>=k]; return np.mean(a)-np.mean(b_),len(a),len(b_)
Q=[n for n in PG if meta[n].get("Q")=="T" and max(i for i,*_ in R[n])>25]
for k in (12,18): d={n:blk(n,k)[0] for n in Q}; o=sorted(d,key=d.get,reverse=True); print("top",k,"lines minus rest, surprise: f115r",round(d["f115r"],3),blk("f115r",k)[1:],"rank",o.index("f115r")+1,"of",len(o),"| typical",round(np.median(list(d.values())),3))
# odd words: seen nowhere else, but one sign away from a word used 20+ times. Share by scribe, plain mid-line words of styles kept apart
com={w for w,c in allw.items() if c>=20}; al=sorted({c for w in allw for c in w})
def near(w): return any(w[:i]+a+w[i+1:] in com for i in range(len(w)) for a in al if a!=w[i])
T=defaultdict(lambda:[0,0,0]); bysheet=defaultdict(lambda:[0,0])
for n in PG:
    M=meta[n]; last=Counter()
    for i,q,*_ in R[n]: last[i]=max(last[i],q)
    top=[t for _,t,_ in dict(j["PG"])[n]]
    for i,q,w,b in R[n]:
        if q==0 or q==last[i] or top[i]: continue
        H=M.get("H"); 
        if n=="f115r": H="2 (f115r top)" if i<12 else "3"
        k=(M.get("L"),M.get("I"),H); t=T[k]; t[0]+=1; h=allw[w]==1 and near(w); t[1]+=h; t[2]+=allw[w]==1
print("mid-line words, not in paragraph top lines: single-use words one sign from a common word | all single-use")
for k,(n_,a,c) in sorted(T.items(),key=str):
    if n_>=60: print(f"  style {k[0]} {k[1]} scribe {k[2]:14s} {n_:5d} words  {100*a/n_:4.1f}%  | {100*c/n_:4.1f}%")
