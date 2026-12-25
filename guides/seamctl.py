"""How much of a text's word order is only 'end of one word to start of the next'? Seam books by the Voynich recipe (last two signs to first two), for any text. Exploration, 2026-12-24."""
import sys; from why4135 import *
def seam(s,seed):
    r=random.Random(seed); q=collections.defaultdict(collections.Counter); by=collections.defaultdict(list); w=[x for _,x in s]; p=[a for a,_ in s]
    F=[w[i] for i in range(len(w)) if i==0 or p[i]!=p[i-1]]
    for i,x in enumerate(w):
        by[x[:2]].append(x)
        if i and p[i]==p[i-1]: q[w[i-1][-2:]][x[:2]]+=1
    o=[]
    for i in range(len(w)):
        c=q.get(o[-1][-2:]) if i and p[i]==p[i-1] else None
        o.append(r.choice(by[r.choices(list(c),list(c.values()))[0]]) if c else r.choice(F))
    return list(zip(p,o))
