"""Added AFTER the scores were seen (the round two reviewers asked for it, I forgot it in the protocol): how much of a fake page can one single learned page supply, words in any order? Not used for ranking."""
from judge3 import *
def f(a):
    i,r=a; L,J=halves(*ROUNDS[r]); X=[J] if i=="JUDGED" else get(i,r)[:20]; P=[Counter(w for _,l in p["lines"] for w in l) for b in L for p in b["pages"]]; o=[]
    for t in X:
        for b in t:
            for p in b["pages"]: c=Counter(w for _,l in p["lines"] for w in l); o.append(max(sum((c&q).values()) for q in P)/c.total())
    return i,r,100*float(np.mean(o))
if __name__=="__main__":
    I=["JUDGED"]+RANKED+SIDES; D=defaultdict(dict)
    with PPE(3) as p:
        for i,r,v in p.map(f,[(i,r) for i in I for r in ROUNDS]): D[i][r]=v
    for i in sorted(I,key=lambda i:-np.mean(list(D[i].values()))): print(f"{LABEL.get(i,'Real judged pages'):46s}{np.mean(list(D[i].values())):5.0f}%  ",[round(D[i][r]) for r in ROUNDS])
    json.dump(D,open(R3/"pagecopy.json","w"))
