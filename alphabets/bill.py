import math,collections,random,re
class Coder:
    """adaptive Witten-Bell mixing coder; new symbols are spelled out"""
    def __init__(s,o,spell): s.o=o; s.C={}; s.spell=spell; s.V=set()
    def cost(s,ctx,x):
        """ctx: tuple, most recent last; returns bits, then learns"""
        p=0.; new=x not in s.V; ks=[ctx[len(ctx)-k:] for k in range(min(s.o,len(ctx))+1)]
        for k,c in enumerate(ks):
            d=s.C.get((k,c))
            if d is None: continue
            n,t,D=d; p=(D.get(x,0)+t*p)/(n+t)
            if k==0: esc=t/(n+t)
        if new:
            d=s.C.get((0,())); e=1. if d is None else d[1]/(d[0]+d[1]); b=-math.log2(e)+s.spell(x)
            for c in range(1,len(ks)):
                d=s.C.get((c,ks[c]))
                if d: b-=math.log2(d[1]/(d[0]+d[1]))
            s.V.add(x)
        else: b=-math.log2(p)
        for k,c in enumerate(ks):
            d=s.C.setdefault((k,c),[0,0,{}]); d[0]+=1
            if x not in d[2]: d[1]+=1; d[2][x]=0
            d[2][x]+=1
        return b
def bill(words,parse,o,detail=False):
    """words: list of hashables; parse(w) -> list of (unit, surface). '_' ends a word."""
    A=26; sp=lambda x:(len(x)+1)*math.log2(A) if isinstance(x,str) else 10*math.log2(A)
    U=Coder(o,sp); S=Coder(3,sp); h=("_",)*o; bu=bs=0.; per=[]; forms=collections.defaultdict(set); cache={}
    for w in words:
        t=cache.get(w)
        if t is None: t=cache[w]=parse(w)
        un=[u for u,_ in t]+["_"]; b0=bu+bs
        for u in un: bu+=U.cost(h[-o:] if o else (),u); h=(h+(u,))[-max(o,1):]
        for i,(u,f) in enumerate(t):
            forms[u].add(f); prev=un[i-1] if i else "_"; bs+=S.cost((("n",un[i+1]),("p",prev),("u",u)),f) if not(len(forms[u])==1 and f==u) else 0
        per.append(bu+bs-b0)
    return (bu+bs)/len(words),bu/len(words),bs/len(words),per
def best(words,parse,orders=(1,2,3,4,5)):
    r=[(bill(words,parse,o),o) for o in orders]; (b,o)=min(r,key=lambda x:x[0][0]); return dict(total=b[0],units=b[1],restore=b[2],order=o,o1=r[0][0][0],o2=r[1][0][0],per=b[3])
