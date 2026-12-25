"""Letter chain with fallback (Witten-Bell), runs across words, ends pooled. Same training groups as the AI."""
from common import *
END={" ":" ","\n":" ","=":" "}; nz=lambda s:[END.get(c,c) for c in s]
NV=len({c for _,s,_ in P for c in nz(s)})+1
def fit(S,o):
    T=[defaultdict(Counter) for _ in range(o+1)]
    for s in S:
        s=[" "]*o+nz(s)
        for i in range(o,len(s)):
            for k in range(o+1): T[k][tuple(s[i-k:i])][s[i]]+=1
    return [{c:(v,sum(v.values()),len(v)) for c,v in t.items()} for t in T]
def bits(T,s,o):
    s=[" "]*o+nz(s); r=np.zeros(len(s)-o)
    for i in range(o,len(s)):
        p=1/NV
        for k in range(o+1):
            c=T[k].get(tuple(s[i-k:i]))
            if c: p=(c[0][s[i]]+c[2]*p)/(c[1]+c[2])
        r[i-o]=-np.log2(p)
    return r
TRAIN=lambda k:[(n,s) for n,s,_ in P if f[n] not in(k,(k+1)%8)]
