"""Astra 77: starless starts in the exact middle by count. Another basis: only what the transcribers marked, each list by itself."""
import csv,re,numpy as np; from collections import defaultdict
S=defaultdict(list); col={}
for r in csv.DictReader(open("sheet_survey/star_clues/placement.csv",encoding="utf8")): S[r["p"]].append((int(float(r["start"])),r["listed"]))
for p in S: S[p].sort()
print("stars per side",{p:len(v) for p,v in S.items()})
print("colors, 106v:",S["f106v"]); print("colors, 113r:",S["f113r"])
def starts(path):
    P=defaultdict(list); new=True; last=None
    for l in open(path,encoding="utf8",errors="replace"):
        m=re.match(r"<(f\d+[rv])\.(\d+)[a-z]?,(.)(P\d)[^>]*>\s*(.*)",l)
        if not m or m[1] not in S: continue
        p,n,_,_,t=m.groups(); n=int(n)
        if p!=last: new=True; last=p
        if "<%>" in t or new: P[p].append(n)
        new="<$>" in t
    return P
FACE={}
for a,b in ((103,116),(104,115),(105,114),(106,113),(107,112),(108,111)):
    FACE[f"f{a}r"]=FACE[f"f{b}v"]=(a,"out"); FACE[f"f{a}v"]=FACE[f"f{b}r"]=(a,"in")
rng=np.random.default_rng(1); import glob
for name in ("data/raw/zl/ZL3b-n.txt","replication/IT2a-n.txt"):
    P=starts(name)
    for tol in (0,1,2):
        miss=[]
        for p,v in P.items():
            st=[n for n,_ in S[p]]
            for n in v[1:]:
                if all(abs(n-x)>tol for x in st) and any(x<n for x in st) and any(x>n for x in st): miss.append((p,n,sum(x<n for x in st),sum(x>n for x in st)))
        mid=[m for m in miss if m[2]==m[3]]
        # chance: every one of the misses falls in a random inner slot of its own side; how often >= as many in the exact middle; and two of them on one face
        k=[S_ for S_ in (len(S[m[0]]) for m in miss)]
        def draw():
            h=[(m[0]) for m,q in zip(miss,k) if rng.integers(1,q)*2==q]; return h
        D=[draw() for _ in range(20000)]; a=np.mean([len(h)>=max(1,len(mid)) for h in D]); f=lambda h:len({FACE[p] for p in h})<len(set(h)); b=np.mean([len(set(h))>=2 and f(h) for h in D])
        print(name.split("/")[-1],"tolerance",tol,"starts",sum(map(len,P.values())),"starless inside column",[f"{p}.{n} {x}/{y}" for p,n,x,y in miss],f"| exact middle {len(mid)}, chance {a:.4f}; two middles sharing a face, chance {b:.4f}")
# colors: do they skip the empty place?
rep=n=0
for p,v in S.items():
    c=[x for _,x in v if x in("RED","yel")]
    if len(c)==len(v): rep+=sum(a==b for a,b in zip(c,c[1:])); n+=len(c)-1
print("sides with every color known: same color twice in a row",rep,"of",n)
for p,l in (("f106v",22),("f113r",25),("f108v",12),("f112v",25)): print(p,l,"star above",[x for a,x in S[p] if a<l][-1],"star below",[x for a,x in S[p] if a>l][0])
