"""Basic counts again, three added-sign definitions, both readings, each scribe."""
from lib import *
rng=np.random.default_rng(0)
for src in ("ZL","IT"):
    Q=lines(src); O=[l for l in Q if not l["first"] and len(l["w"][0])>1 and "?" not in l["w"][0][:3] and l["w"][0][0].isalpha()]
    print("\n",src,"ordinary readable lines",len(O),"sheets",len({l["sheet"] for l in O}))
    for H in ("123","1","2","3"):
        q=[l for l in O if l["H"] in H]; c=[core(l["w"][0]) for l in q]; c=[x for x in c if x]; a=[x for x in c if x[0]!="-"]
        mid=[core(w) for l in Q if l["H"] in H and not l["first"] for j,w in enumerate(l["w"]) if j>1 and j not in l["gap"] and j<len(l["w"])-1]; mid=[x for x in mid if x]; r=np.mean([x[0]!="-" for x in mid])
        pl=len(c)-len(a); print(f"  scribe {H}: clean {len(c)} with sign {len(a)} = {100*len(a)/len(c):.0f}%; inside {100*r:.1f}%; so ordinary words among the signed ones about {pl*r/(1-r):.0f}; all first words in y d s t o p: {np.mean([l['w'][0][0] in A for l in q]):.2f}; which",Counter(x[0] for x in a).most_common())
    print("  under q none:",*["%s %.0f%% of %d;"%(u,100*np.mean([x=='-' for x in v]),len(v)) for u in "qstyd" for v in [[core(l['w'][0])[0] for l in O if core(l['w'][0]) and l['up'] and l['up']['w'][0][0]==u]]])
    # after drawings, within-page shuffle, by scribe and without d
    for nm,keep in (("all signs",A),("without d","ystop"),("d only","d")):
        by=defaultdict(list)
        for l in Q:
            if l["first"] or not l["gap"]: continue
            for j,w in enumerate(l["w"]):
                x=core(w)
                if j and x: by[l["pg"]].append((j in l["gap"],x[0] in keep))
        ob=sum(a and b for v in by.values() for a,b in v); n=sum(a for v in by.values() for a,b in v); s=[]
        for _ in range(4000): s.append(sum(np.dot([a for a,b in v],rng.permutation([b for a,b in v])) for v in by.values()))
        print(f"  after a drawing (paragraph-first lines left out), {nm}: {ob} of {n}, shuffled within pages {np.mean(s):.1f}, p {(1+np.sum(np.array(s)>=ob))/4001:.4f}")
