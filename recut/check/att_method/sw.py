from costlib import *; import contextlib as _c,io as _i
with _c.redirect_stdout(_i.StringIO()): from ab import abbr,rebreak
from clean import byn
import math
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
def swap(L,seed,e,B=1000,far=0):
    """project swap; far = only trade places when the two words differ by at least that many signs. Returns text, share changed, mean bits needed to name the new word inside its group"""
    r=random.Random(seed); O=[list(x) for x in L]; st=0; ch=0; inf=0.
    while st<len(L):
        n=0; en=st
        while en<len(L) and n<B: n+=len(L[en]); en+=1
        g=collections.defaultdict(list)
        for i in range(st,en):
            for j,w in enumerate(L[i]): g[0 if j==0 else 2 if j==len(L[i])-1 else 1,w[:e],w[-e:],min(len(w),e)].append((i,j))
        for p in g.values():
            if far:
                q=p[:]; r.shuffle(q)
                for x,y in zip(q[::2],q[1::2]):
                    if lev(L[x[0]][x[1]],L[y[0]][y[1]])>=far: O[x[0]][x[1]],O[y[0]][y[1]]=L[y[0]][y[1]],L[x[0]][x[1]]
            else:
                q=p[:]; r.shuffle(q)
                for (i,j),(a,b) in zip(p,q): O[i][j]=L[a][b]
            c=collections.Counter(L[i][j] for i,j in p); m=len(p)
            for i,j in p:
                if O[i][j]!=L[i][j]: ch+=1; inf-=math.log2(c[L[i][j]]/m)
        st=en
    return O,ch/sum(map(len,L)),inf/max(ch,1)
