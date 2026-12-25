from search import *
def book(L,k,rng):
    e=lambda w:w[-k:]; b=lambda w:w[:k]; q=collections.defaultdict(collections.Counter); by=collections.defaultdict(list); F=[l[0] for l in L]; allw=[w for l in L for w in l[1:]]
    for l in L:
        for x,y in zip(l,l[1:]): q[e(x)][b(y)]+=1
    for w in allw: by[b(w)].append(w)
    O=[]
    for l in L:
        o=[rng.choice(F)]
        while len(o)<len(l):
            c=q.get(e(o[-1])); o.append(rng.choice(by[rng.choices(list(c),list(c.values()))[0]]) if c else rng.choice(allw))
        O.append(o)
    return O
if __name__=="__main__":
    J=[]; rng=random.Random(21); reps=int(sys.argv[1])
    for t,p in (("ZL","data/raw/zl/ZL3b-n.txt"),("IT","replication/IT2a-n.txt")):
        for h in "123":
            L=vlines(p,h)
            for k in (1,2):
                for r in range(reps): J.append((f"{'AB'[k-1]} like scribe {h}, {t}",book(L,k,rng),None))
    with Pool(6) as pool:
        for n,a0,a1,b0,b1,g,_ in pool.imap(search,J): print(f"{n:24s} search half {a0:+.3f} -> {a1:+.3f} | unseen half {b0:+.3f} -> {b1:+.3f} | {g}",flush=True)
