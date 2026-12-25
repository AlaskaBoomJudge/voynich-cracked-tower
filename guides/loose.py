"""How loose may spelling be before a real language falls below zero? And: is the gain only 'strength of word order'?"""
from ruler import *
def loosen(s,share,k,seed=7):
    """share of all running words is replaced by one of k random spellings of that word (every word kind)"""
    r=random.Random(seed); return [(i,[w if r.random()>=share else f"{w}_{r.randrange(k)}" for w in x]) for i,x in s]
def split(s,top,k,seed=7):
    r=random.Random(seed); c=collections.Counter(w for _,x in s for w in x); t={w for w,_ in c.most_common(top)}; return [(i,[f"{w}_{r.randrange(k)}" if w in t else w for w in x]) for i,x in s]
def halfshuffle(s,share,seed=7):
    """destroy word order in part: this share of the words, picked at random, trade places within the section"""
    r=random.Random(seed); o=[]
    for i,x in s:
        x=list(x); p=[j for j in range(len(x)) if r.random()<share]; q=p[:]; r.shuffle(q); y=x[:]
        for a,b in zip(p,q): y[a]=x[b]
        o.append((i,y))
    return o
if __name__=="__main__":
    with Pool(int(sys.argv[1])) as p:
        g={"Latin nature":S(pl()+P("celsus*.tess")+ISI(),220),"Latin Bible":S(old("Latin"),220)}
        for nm,s,gd in(("Columella",cut(P("columella*.tess"),20000),"Latin nature"),("German gospels",gospel("German",20000),"Latin Bible"),("Hungarian gospels",gospel("Hungarian",20000),"Latin Bible")):
            for lab,q in(("as is",s),("2 spellings, 300 words",split(s,300,2)),("3 spellings, 300 words",split(s,300,3)),("5 spellings, 300 words",split(s,300,5)),("a third of words out of order",halfshuffle(s,.33)),("two thirds out of order",halfshuffle(s,.67))): print(f"{nm:18s} {lab:32s}",fmt(ruler(hide(q),g[gd],p)),flush=True)
