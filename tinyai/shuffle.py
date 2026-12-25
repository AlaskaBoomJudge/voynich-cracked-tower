"""Same words on the same page, order shuffled (line shapes kept). Flavor stays, order goes."""
import json,random
for f in("zl","latin"):
    j=json.load(open(f"tinyai/{f}.json")); r=random.Random(7)
    for _,L in j["PG"]:
        w=[x for l,_,_ in L for x in l]; r.shuffle(w); it=iter(w)
        for q in L: q[0]=[next(it) for _ in q[0]]
    json.dump(j,open(f"tinyai/{f}_mix.json","w"))
