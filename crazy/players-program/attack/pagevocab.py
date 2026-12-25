"""plants that keep each line's own Voynich words: only their order in the line is changed so that stock A (random half of the word list) prefers one parity"""
from hmm import *
def inplace(L,H,lapse,restart,seed=0):
    r=np.random.default_rng(seed);pp=None;t=0;o=[]
    for l in L:
        if restart or l["par"]!=pp:t=0
        pp=l["par"];w=[x for x in l["w"]];p={0:[x for x in w if x in H],1:[x for x in w if x not in H]}
        for v in p.values(): r.shuffle(v)
        q=[]
        for _ in w:
            q.append((p[t] or p[1-t]).pop())
            if r.random()>=lapse:t=1-t
        o.append(dict(l,w=q))
    return o
for h in("23","1"):
    f=load(Z,h);V=sorted(set(flat(f)));H=set(np.random.default_rng(3).permutation(V)[:len(V)//2])
    for lapse in(.1,.25):
        for rs in(True,False):
            L=inplace(f,H,lapse,rs);(a,p),_=twoplayers(L,999);print(f"own page words, {h}, lapse {lapse}, restart {rs}: flip test z {a:+.1f} p {p:.3f}",flush=True)
            if not rs: run(f"  same, hidden-turn model",L,19)
