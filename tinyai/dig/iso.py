"""Context-free oddness: a letter chain inside the word only (order 3, smoothed), learned on all other sheets of the same style. No neighbors can leak in."""
from base import *
def isoscore(D,O=3):
    G=defaultdict(lambda:[defaultdict(Counter) for _ in range(O+1)])
    def add(T,w,s):
        z="^"*O+w+"$"
        for t in range(O,len(z)):
            for o in range(O+1): T[o][z[t-o:t]][z[t]]+=s
    TOT={}
    for L in set(d["L"] for d in D):
        T=[defaultdict(Counter) for _ in range(O+1)]
        for d in D: add(T,d["w"],1)if d["L"]==L or L=="U" else None
        TOT[L]=T
    out=np.zeros(len(D)); by=defaultdict(list)
    for r,d in enumerate(D): by[d["sh"]].append(r)
    for sh,rows in by.items():
        for r in rows:
            for L,T in TOT.items():
                if D[r]["L"]==L or L=="U": add(T,D[r]["w"],-1)
        for r in rows:
            T=TOT[D[r]["L"]]; z="^"*O+D[r]["w"]+"$"; b=0
            for t in range(O,len(z)):
                p=1/35
                for o in range(O+1):
                    c=T[o][z[t-o:t]]; n=sum(c.values()); k=sum(1 for v in c.values() if v>0); p=(c[z[t]]+max(k,1)*p)/(n+max(k,1))
                b-=np.log2(p)
            out[r]=b/(len(z)-O)
        for r in rows:
            for L,T in TOT.items():
                if D[r]["L"]==L or L=="U": add(T,D[r]["w"],1)
    return out
iso=isoscore(D); np.save("tinyai/dig/iso.npy",iso)
print("chain alone",iso.mean(),"Jackdaw",y.mean(),"link between the two, word by word",np.corrcoef(iso,y)[0,1])
