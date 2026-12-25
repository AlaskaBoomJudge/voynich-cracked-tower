"""Cheaters built to slip past the copying check (runs of FOUR words): do they, and what would they score?"""
from lib import *
def segs(learn):
    st,pa,mid,en=[],[],[],[]
    for b in learn:
        for p in b["pages"]:
            for ps,l in p["lines"]:
                if len(l)<4: continue
                (pa if ps else st).append(l[:3]); en.append(l[-3:]); mid+=[l[i:i+3] for i in range(1,len(l)-3)]
    return st,pa,mid,en
def snip(learn,judged,rng):
    """every line pasted together from snippets of three real words"""
    st,pa,mid,en=segs(learn); o=[]
    for b in judged:
        P=[]
        for p in b["pages"]:
            X=[]
            for ps,l in p["lines"]:
                n=len(l); a=list(rng.choice(pa if ps else st)); z=list(rng.choice(en)); m=[]
                while len(m)<n-6: m+=rng.choice(mid)
                w=(a+m[:max(0,n-6)]+z) if n>=6 else (a+z)[:n]; X.append((ps,w))
            P.append(dict(name=p["name"],lines=X))
        o.append(dict(key=b["key"],pages=P))
    return o
SW={"k":"t","t":"k","ch":"sh","sh":"ch","o":"a","a":"o","r":"l","l":"r","e":"ee","ee":"e","iin":"in","in":"iin"}
def smudge(learn,judged,rng):
    """real pages reprinted; one sign changed in every fourth word"""
    x=learn[:]; rng.shuffle(x); o=[]; k=0
    for b in x:
        P=[]
        for p in b["pages"]:
            X=[]
            for ps,l in p["lines"]:
                w=[]
                for u in l:
                    k+=1; u=list(u)
                    if k%4==0:
                        j=[i for i,s in enumerate(u) if s in SW]
                        if j: i=rng.choice(j); u[i]=SW[u[i]]
                        else: u=["o"]+u
                    w.append(tuple(u))
                X.append((ps,w))
            P.append(dict(name=p["name"],lines=X))
        o.append(dict(key=b["key"],pages=P))
    return o
def one(a):
    k,r,s=a; learn,judged=halves(*ROUNDS[r]); t=normal(dict(snip=snip,smudge=smudge)[k](learn,judged,random.Random(s))); rj,v=ref(judged),set(T.words_of(learn)); return k,r,measure(t,rj,v,s),copied(t,learn) if s<3 else None
if __name__=="__main__":
    D=json.load(open(B/"results.json",encoding="utf8")); M=defaultdict(list);C=defaultdict(list)
    with ProcessPoolExecutor(3) as pool:
        for k,r,m,c in pool.map(one,[(k,r,s) for k in ("snip","smudge") for r in ("A1","A2","B1","B2") for s in range(10)]):
            M[k,r].append(m); c and C[k,r].append(c)
    for k in ("snip","smudge"):
        t=[]
        for r in ("A1","A2","B1","B2"): b=board(D["ruler"][r],M[k,r]); t.append(b["total"]); print(k,r,"%.1f"%b["total"],{i:round(v) for i,v in b["kinds"].items()},"| known, runs4, longest, slack runs4, slack longest",np.mean(C[k,r],axis=0).round(1).tolist(),"real",np.round(D["rounds"][r]["REAL judged pages"]["copied"],1).tolist(),"OUT" if np.mean(C[k,r],axis=0)[1]>D["rounds"][r]["REAL judged pages"]["copied"][1]+2 else "PASSES THE CHECK")
        print(k,"average %.1f"%np.mean(t),flush=True)
