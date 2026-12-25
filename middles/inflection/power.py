"""Could the tests see it? Plants grammar into look-alike Voynich text (f_parts) with Voynich word parts. Written after the Voynich score.
families: each stem is given one of three classes; a class allows only a third of the 12 commonest endings (applied to a share q of stems).
agreement: with chance q a word's ending is set by the ending before it, through a fixed table of unlike partners."""
from run import *
def plant(kind,sh,q,seed):
    P=f_parts(shape(sh),seed); r=random.Random(seed); C=Counter(cut_blunt(w)[2] for p in P for l in p[3] for w in l if len(w)>2); E=[e for e,_ in C.most_common(12)]; K={}; O=[]
    cls=[[E[(3*i+k)] for i in range(4)] for k in range(3)]; rank={e:i//3 for i,e in enumerate(E)}
    part=dict(zip(E[:8],[next(x for x in E[i%4*2+1::-1]+E if not set(x)&set(E[i])) if any(not set(x)&set(E[i]) for x in E) else None for i in range(8)]))
    for n,h,s,L in P:
        o=[]
        for l in L:
            m=[]
            for w in l:
                a,b,e=cut_blunt(w)
                if e in rank and len(w)>2:
                    if kind=="families":
                        k=K.setdefault(a+b,r.randrange(3) if r.random()<q else None)
                        if k is not None: e=cls[k][rank[e]]
                    elif m:
                        x=part.get(cut_blunt(m[-1])[2])
                        if x and r.random()<q: e=x
                m.append(a+b+e)
            o.append(m)
        O.append((n,h,s,o))
    return O
def pj(c):
    k,sh,q,i,r=c; o=score(plant(k,sh,q,i),r); o.update(case=[k,sh,"planted",f"{q} {i}"],rule=r); return o
if __name__=="__main__":
    J=[(k,"s2",q,i,r) for k,Q in(("families",(.5,1.)),("agreement",(.05,.1,.2))) for q in Q for i in(1,2) for r in("blunt","learned")]
    with Pool(4) as p, open(HERE+"power.jsonl","w",encoding="utf8") as g:
        for o in p.imap_unordered(pj,J): g.write(json.dumps(o,default=float,ensure_ascii=False)+"\n"); g.flush()
