"""Tunes as steps of the plain scale (1 = home note, 8 = octave above, 0 and below = under home). Old common tunes, written down from memory, so small slips are possible."""
import random
T=[("Ut queant laxis (hymn, D=2)","1 2 4 2 3 2|2 2 1 2 3 3|3 5 3 2 3 1 2|4 5 6 5 4 2 2|5 6 5 3 4 5 2|6 5 6 4 5 6 6|5 6 4 3 2 1 2"),
("Ah vous dirai-je","1 1 5 5 6 6 5|4 4 3 3 2 2 1|5 5 4 4 3 3 2|5 5 4 4 3 3 2|1 1 5 5 6 6 5|4 4 3 3 2 2 1"),
("Frere Jacques","1 2 3 1|1 2 3 1|3 4 5|3 4 5|5 6 5 4 3 1|5 6 5 4 3 1|1 -2 1|1 -2 1"),
("Ode to joy","3 3 4 5 5 4 3 2 1 1 2 3 3 2 2|3 3 4 5 5 4 3 2 1 1 2 3 2 1 1|2 2 3 1 2 3 4 3 1|2 3 4 3 2 1 2 -2|3 3 4 5 5 4 3 2 1 1 2 3 2 1 1"),
("Greensleeves","6 8 9 10 11 10 9|7 5 6 7 8 6 6|5 6 7 5 3|6 8 9 10 11 10 9|7 5 6 7 8 7 6 5 4 5 6 6"),
("Old hundredth","1 1 0 -1 -2 1 2 3|3 3 3 2 1 4 3 2|1 2 3 2 1 -1 0 1|5 3 1 2 4 3 2 1"),
("Au clair de la lune","1 1 1 2 3 2|1 3 2 2 1|1 1 1 2 3 2|1 3 2 2 1|2 2 2 2 -1 -1|2 1 0 -1 -2|1 1 1 2 3 2|1 3 2 2 1"),
("Vom Himmel hoch","8 7 6 7 5 6 7 8|8 8 5 5 3 5 4 3|3 6 6 5 6 4 3 2|8 7 6 5 6 4 2 1 1"),
("Sur le pont","1 1 1 2 2 2|3 4 5 1 0 1 2 -2|1 1 1 2 2 2|3 4 5 1 2 0 1"),
("Branle","5 5 6 5 4 3 2 1|2 3 4 3 2 1 2|5 5 6 5 4 3 2 1|2 3 4 2 3 2 1 1")]
T=[(n,[[int(x) for x in f.split()] for f in s.split("|")]) for n,s in T]
A="abcdefghijklmnopqrstuvwxyz"
def let(n): return A[n%26]
def pages(kind,nl,r,share=1.0,per=25):
    """pages of about nl lines in all; phrases return moved up or down (moved), or at one height (level); tunes real or made"""
    out=[]
    while sum(len(p["lines"]) for p in out)<nl:
        s=[]
        def made():
            x=[r.randrange(1,9)]
            for _ in range(r.randrange(6,13)-1): x.append(max(-2,min(12,x[-1]+r.choice([-3,-2,-1,-1,-1,0,1,1,1,2,4]))))
            return x
        ph=[made() for _ in range(6)]
        while len(s)<1100:
            if kind.startswith("real"):
                n,F=r.choice(T);t=r.randrange(-2,6) if "moved" in kind else 0
                for f in F: s+=[let(x+t+4) for x in f]
            else:
                f=r.choice(ph) if r.random()<share else made();t=r.randrange(-3,4) if "moved" in kind else 0
                g=list(f)
                if r.random()<.3: g[r.randrange(len(g))]+=r.choice([-1,1])
                s+=[let(x+t+6) for x in g]
        L=[];q=0
        for _ in range(per):
            l=[]
            for _ in range(8): k=r.choice([3,4,4,5,5,5,6,6,7]);l.append("".join(s[q:q+k]));q+=k
            L.append([w for w in l if w])
        out+=load_mk([l for l in L if len(l)>1],len(out))
    return out
def load_mk(L,i): return [dict(name=str(i),sheet=str(i//4),lines=L,top=[k%8==0 for k in range(len(L))],cut=[len(l) for l in L])]
def mixed(P,share,r,sig="oedyalknrtCiqS"):
    """tunes hidden in a Voynich-like fake: one of 3 phrases of 10 signs per page, moved along a fixed secret ladder of the common signs, overwrites the text at random places (word lengths stay)"""
    lad=list(sig);r.shuffle(lad);out=[]
    for p in P:
        W=[w for l in p["lines"] for w in l];s=list("".join(W));ph=[]
        for _ in range(3):
            x=[r.randrange(3,9)]
            for _ in range(9): x.append(max(0,min(len(lad)-1,x[-1]+r.choice([-2,-1,-1,0,1,1,2]))))
            ph.append(x)
        q=0
        while q+10<len(s):
            if r.random()<share/(10-9*share):
                x=r.choice(ph);t=r.randrange(-min(x),len(lad)-max(x));s[q:q+10]=[lad[a+t] for a in x];q+=10
            else: q+=1
        L=[];q=0
        for l in p["lines"]:
            o=[]
            for w in l: o.append("".join(s[q:q+len(w)]));q+=len(w)
            L.append(o)
        out.append({**p,"lines":L})
    return out
