"""Pen-and-paper rules. usage: pen.py LEARN LAYOUT OUT count seed [key=value ...]   Reads only these two files.
Handbook: lists of fronts, middles and ends with tallies (own lists for the start and end of a line), small whole words, sign pairs that go well or badly across a space, a few chances.
1 PAGE STACK  Before a sheet, draw a stack of cards from the lists; before a page, a smaller stack from the sheet's. Mostly use those cards.
2 MAKE A WORD front + middle + end from the cards, or a small whole word.
3 LOOK BACK   Sometimes take a word already on this page, near by, and change one part of it.
4 FIT         Make a few words, keep one that goes well with the word before it.
5 LINES       First and last words use their own lists. A first word starting with ch or sh often gets one more sign in front.
6 PARAGRAPHS  The first word gets a tall sign and is long. On the top line, k and t often become p and f."""
import sys,re,random,math
from collections import Counter,defaultdict
G=re.compile(r"\{[^}]*\}|@\d+;|ckh|cth|cph|cfh|ch|sh|[A-Za-z]"); TALL={"t","k","p","f"}; B={"cth","ckh","cph","cfh"}; K=TALL|B|{"ch","sh"}
un=lambda w:tuple(G.findall(w))
def split(u):
    i=[n for n,x in enumerate(u) if x in K]
    if not i: return None
    j=i[-1]+1
    while j<len(u) and u[j]=="e": j+=1
    return u[:i[0]],u[i[0]:j],u[j:]
def read(p):
    T=[]
    for l in open(p,encoding="utf8"):
        l=l.rstrip("\n"); k,_,v=l.partition(" ")
        if k=="@sheet": T.append((v,[]))
        elif k=="@page": T[-1][1].append((v,[]))
        elif k in("P","L"): T[-1][1][-1][1].append((k=="P",[un(w) for w in v.split()]))
    return T
D=dict(ns=250,np=80,stack=.85,reuse=.4,change=.85,back=10,m=6,cut=1,long=2,avoid=.5,lastj=1,ownfirst=1,pw=1,lines=1,para=1)
class Book:
    def __init__(s,T,**o):
        s.o={**D,**o}; s.F=Counter();s.F1=Counter();s.F2=Counter();s.C=Counter();s.CF=defaultdict(Counter);s.C1=Counter();s.E=Counter();s.EC=defaultdict(Counter);s.EL=Counter();s.S=Counter();s.SL=Counter();s.S1=Counter();s.op=Counter();s.add=Counter()
        J=Counter();A=Counter();Z=Counter(); h=Counter(); pf=Counter(); ok=lambda w:all(x[0] not in"@{?" for x in w)
        for _,P in T:
            for _,L in P:
                for q,(top,l) in enumerate(L):
                    para_top=top
                    for i,w in enumerate(l):
                        if i and ok(l[i-1]) and ok(w): J[l[i-1][-1],w[0]]+=1; A[l[i-1][-1]]+=1; Z[w[0]]+=1
                        if not ok(w): continue
                        first,last=i==0,i==len(l)-1 and i>0
                        if first and top:
                            h["op"]+=1
                            if w[0] in TALL: s.op[w[0]]+=1
                            continue
                        for x in w:
                            if x in TALL|B: pf[top,x in("p","f","cph","cfh")]+=1
                            if x in("p","f"): s.op["_"+x]+=1
                        r=split(w); place="first" if first else "last" if last else "in"; h[place]+=1
                        if r is None: h[place,"small"]+=1; (s.SL if last else s.S1 if first else s.S)[w]+=1; continue
                        f,c,e=r; c=tuple({"p":"k","f":"k","cph":"cth","cfh":"ckh"}.get(x,x) for x in c)
                        (s.F1 if first else s.F2 if i==1 else s.F)[f]+=1; s.C[c]+=1; s.CF[('1',f) if first and s.o['ownfirst'] else f][c[0]]+=1; (s.EL if last else s.E)[e]+=1; s.EC[c[-1]][e]+=1
        n=J.total(); s.J={}
        for a in A:
            for b in Z:
                x=(J[a,b]+2)/(A[a]*Z[b]/n+2); s.J[a,b]=2**max(-3,min(2,round(math.log2(x))))
        s.small={p:h[p,"small"]/max(1,h[p]) for p in("first","last","in")}; s.tall=sum(v for k,v in s.op.items() if k[0]!="_")/max(1,h["op"]); s.pf={t:pf[t,True]/max(1,pf[t,True]+pf[t,False]) for t in(True,False)}
        s.ppf=s.op["_p"]/max(1,s.op["_p"]+s.op["_f"]); s.op=Counter({k:v for k,v in s.op.items() if k[0]!="_"}); s.F+=s.F2
        for c in(s.F,s.F1,s.F2,s.C,s.E,s.EL,s.S,s.SL,s.S1):
            for k in [k for k,v in c.items() if v<s.o["cut"]]: del c[k]
        c0=Counter()
        for k,v in s.C.items(): c0[k[0]]+=v
        t0=s.C.total(); s.cf={f:{x:(s.CF[f][x]+3*c0[x]/t0)/(s.CF[f].total()+3)/(c0[x]/t0) for x in c0} for f in list(s.CF)}
        e0=s.E+s.EL; m=e0.total(); s.ec={c:{e:(s.EC[c][e]+3*v/m)/(s.EC[c].total()+3)/(v/m) for e,v in e0.items()} for c in s.EC}
        s.size=sum(map(len,(s.F,s.F1,s.F2,s.C,s.E,s.EL,s.S,s.SL,s.S1,s.op)))+sum(1 for v in s.J.values() if v!=1)
    def draw(s,c,n,r): return Counter(r.choices(list(c),list(c.values()),k=max(1,n))) if c else c
    def pick(s,name,r,w=None):
        c=s.page.get(name) if r.random()<s.o["stack"] else None; c=c or getattr(s,name)
        ks=list(c); v=[c[k]*(w(k) if w else 1) for k in ks]; return r.choices(ks,v)[0] if sum(v)>0 else r.choice(ks)
    def make(s,place,second,r):
        if r.random()<s.small[place]: return s.pick("SL" if place=="last" and s.SL else "S1" if place=="first" and s.S1 else "S",r)
        f=s.pick("F1" if place=="first" else "F",r); g=s.cf.get(('1',f) if place=="first" and s.o['ownfirst'] else f,{}); c=s.pick("C",r,lambda k:g.get(k[0],1.)); q=s.ec.get(c[-1],{}); e=s.pick("EL" if place=="last" else "E",r,lambda k:q.get(k,1.)); return f+c+e
    def alter(s,w,r):
        x=split(w)
        if x is None: return s.pick("S",r)
        f,c,e=x; k=r.random()
        if k<.3: f=s.pick("F",r)
        elif k<.6: g=s.cf.get(f,{}); c=s.pick("C",r,lambda z:g.get(z[0],1.))
        else: q=s.ec.get(c[-1],{}); e=s.pick("E",r,lambda z:q.get(z,1.))
        return f+c+e
    def write(s,lay,r):
        o=s.o; out=[]; names=("F","C","E","S")
        for sh,P in lay:
            S={n:s.draw(getattr(s,n),int(o["ns"]),r) for n in names}; Q=[]
            for pn,L in P:
                s.page={n:s.draw(S[n],int(o["np"]),r) for n in names}; past=[]; X=[]
                for top,l in L:
                    t=[]
                    for i in range(len(l)):
                        place="in" if not o["lines"] else "first" if i==0 else "last" if i==len(l)-1 else "in"
                        if top and i==0 and o["para"]:
                            w=max((s.make("in",False,r) for _ in range(int(o["long"]))),key=len)
                            if r.random()<s.tall:
                                w=tuple(x for x in w); w=w[1:] if w[0] in TALL|{"q"} and len(w)>2 else w; w=(r.choices(list(s.op),list(s.op.values()))[0],)+w
                            t.append(w); past.append(w); continue
                        cand=[]
                        for _ in range(int(o["m"])):
                            if place=="in" and past and r.random()<o["reuse"]:
                                w=past[-min(len(past),1+int(r.random()**1.5*o["back"]))]; w=tuple({"p":"k","f":"t","cph":"cth","cfh":"ckh"}.get(x,x) for x in w); w=s.alter(w,r) if r.random()<o["change"] else w
                            else: w=s.make(place,i==1,r)
                            cand.append(w)
                        if place=="last" and not o["lastj"]: w=cand[0]
                        elif i: w=r.choices(cand,[s.J.get((t[-1][-1],w[0]),1.)**o["pw"] for w in cand])[0]
                        else: w=cand[1] if X and cand[0][0]==X[-1][1][0][0] and r.random()<o["avoid"] else cand[0]
                        rate=s.pf[top] if o['para'] else sum(s.pf.values())/8; w=tuple(({"k":"p" if r.random()<s.ppf else "f","t":"p" if r.random()<s.ppf else "f","cth":"cph","ckh":"cfh"}[x] if x in("k","t","cth","ckh") and r.random()<rate else x) for x in w)
                        t.append(w); past.append(w)
                    X.append((top,t))
                Q.append((pn,X))
            out.append((sh,Q))
        return out
def dump(T,i): return f"@text {i}\n"+"".join(f"@sheet {sh}\n"+"".join(f"@page {p}\n"+"".join(("P " if t else "L ")+" ".join("".join(w) for w in l)+"\n" for t,l in L) for p,L in P) for sh,P in T)
if __name__=="__main__":
    a=sys.argv; o={k:float(v) for k,v in(x.split("=") for x in a[6:])}; b=Book(read(a[1]),**o); lay=read(a[2])
    open(a[3],"w",encoding="utf8").write("# pen-and-paper rules\n"+"".join(dump(b.write(lay,random.Random(int(a[5])+i)),i) for i in range(int(a[4])))); print("handbook entries",b.size,"openers with a tall sign %.2f"%b.tall,b.pf,"small",b.small)
