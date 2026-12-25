"""Shorteners. A text is a list of lines (lists of words); a word is a string, one character = one sign. Frozen with PROTOCOL.md."""
import re,random
from collections import Counter
V="aeiouy"; ST="~"
MARK=[(r"^con|^com","9"),(r"^cum$","9"),(r"^per|^par","P"),(r"^pro","R"),(r"^pre","E"),(r"^qui","Q"),(r"^que$|^quod$","J"),(r"orum$|arum$|rum$","4"),(r"ibus$|bus$","3"),(r"us$|os$","9"),(r"que$|quam$","3"),(r"tur$","2"),(r"ter$|ur$","2"),(r"er(?=.)","7"),(r"is$|es$","8"),(r"am$|em$|um$|an$|en$|on$",ST),(r"[mn](?=[^aeiouy])",ST)]
def M(w,r,p):
    for a,b in MARK:
        if len(w)>1 and r.random()<p: w=re.sub(a,b,w)
    return w
def S(w,r,k,p=1,mark=1): return w[:k]+ST*mark if len(w)>k+mark and r.random()<p else w
def C(w,r,a,b,p=1): return w[:a]+ST+w[-b:] if len(w)>a+b+1 and r.random()<p else w
def Vd(w,r,p): return w[:1]+"".join(c for c in w[1:-1] if c not in V or r.random()>=p)+w[-1:] if len(w)>2 else w
def Vall(w): return w[:1]+"".join(c for c in w[1:] if c not in V)
def Wsign(w,top,n):
    i=top.get(w); return chr(0x4E00+i) if i is not None and i<n else w
def syl(w,tab): return re.sub(r"[^aeiouy\W\d_][aeiouy]",lambda m:tab.get(m[0],m[0]),w)
def place(w): # known letter shapes by place
    if len(w)<2: return w
    b=w[1:-1].replace("s","ſ").replace("or","oꝛ"); a={"s":"ſ","u":"v"}.get(w[0],w[0]); z={"m":"ʒ","i":"j","n":"ŋ","r":"ʀ","t":"ƭ","e":"ę","a":"ɑ"}.get(w[-1],w[-1]); return a+b+z
def free(w,r,n,com): return "".join(chr(0x3400+com.index(c)*8+k) if c in com and (k:=r.randrange(n)) else c for c in w)
FEW={"P":"9","R":"9","E":"9","Q":"9","J":"3","4":"3","2":"3","7":ST,"8":"3"}
def few(w): return "".join(FEW.get(c,c) for c in w)
def merge16(W): # rare signs share the shape of a commoner one
    c=[x for x,_ in Counter("".join(W)).most_common()]; t={x:c[i] if i<16 else c[(i*7)%16] for i,x in enumerate(c)}; return ["".join(t[x] for x in w) for w in W]
def shorten(W,steps,seed=0):
    r=random.Random(seed); top={w:i for i,(w,_) in enumerate(Counter(W).most_common(100))}; tab=None; src=W
    sy=Counter(m for w in W for m in re.findall(r"[^aeiouy][aeiouy]",w)).most_common(60)
    com=[c for c,_ in Counter("".join(W)).most_common(5)]; O=[]
    d=dict(steps)
    for w in W:
        x=w
        if "W" in d: x=Wsign(x,top,d["W"])
        if ord(x[0])<0x4E00:
            if "S" in d: x=S(x,r,*d["S"])
            if ST not in x and "C" in d: x=C(x,r,*d["C"])
            if ST not in x and "M" in d: x=M(x,r,d["M"])
            if "V" in d: x=Vd(x,r,d["V"])
            if "VA" in d: x=Vall(x)
            if "Y" in d: x=syl(x,{m:chr(0x5F00+i) for i,(m,_) in enumerate(sy[:d["Y"]])})
            if "O" in d: x=few(x)
            if "P" in d: x=place(x)
            if "F" in d: x=free(x,r,d["F"],com)
        O.append(x)
    return merge16(O) if "O16" in d else O
G1=[("Unshortened",{}),
("Marks 35%",dict(M=.35)),("Marks 70%",dict(M=.7)),("Marks 100%",dict(M=1)),
("Cut to 4 letters",dict(S=(4,))),("Cut to 3 letters",dict(S=(3,))),("Cut to 2 letters",dict(S=(2,))),("Cut to 3, half the time",dict(S=(3,.5))),("Cut to 3, no mark",dict(S=(3,1,0))),
("First 2 + last 2",dict(C=(2,2))),("First 2 + last",dict(C=(2,1))),("First + last",dict(C=(1,1))),("First 2 + last, half",dict(C=(2,1,.5))),
("Half the vowels",dict(V=.5)),("No inner vowels",dict(V=1)),("No vowels",dict(VA=1)),
("10 word signs",dict(W=10)),("30 word signs",dict(W=30)),("100 word signs",dict(W=100)),
("20 syllable signs",dict(Y=20)),("60 syllable signs",dict(Y=60)),
("Marks, 3 shapes only",dict(M=1,O=1)),("Marks, 16 signs in all",dict(M=1,O=1,O16=1)),
("Letter shapes by place",dict(P=1)),("Marks + shapes by place",dict(M=.7,P=1)),
("Marks + 2 free shapes",dict(M=.7,F=2)),("Marks + 4 free shapes",dict(M=.7,F=4)),
("Marks + some cut to 3",dict(M=.7,S=(3,.3))),("Marks + some first/last",dict(M=.7,C=(2,1,.3))),
("Marks + half vowels",dict(M=.7,V=.5)),("Marks + no vowels",dict(M=1,V=1)),
("Marks + 30 words",dict(M=.7,W=30)),("Marks + 30 words + cuts",dict(M=.7,W=30,S=(3,.3))),
("Note-taker (all, half)",dict(M=.7,W=30,C=(2,1,.4),V=.5)),("Note-taker, 3 shapes",dict(M=1,W=30,C=(2,1,.4),V=.5,O=1)),
("Notary (100 words, cut 4)",dict(M=1,W=100,S=(4,))),
("Marks + 20 syllables",dict(M=.7,Y=20)),("Marks + 60 syllables",dict(M=.7,Y=60)),
("Marks, vowels, 16 signs",dict(M=1,V=.5,O=1,O16=1)),("Marks, words, place",dict(M=.7,W=30,P=1)),
("Marks, vowels, place",dict(M=.7,V=.5,P=1)),("Marks 3 shapes, place",dict(M=1,O=1,P=1)),
("Cut to 3 + place",dict(S=(3,),P=1)),("First/last + place",dict(C=(2,1),P=1)),
("Everything at once",dict(M=1,W=30,C=(2,1,.4),V=.5,O=1,P=1,F=2))]
# ---- extra steps, on lines
BASES="oaedyklrtsn"
def codes(W): # two strokes per sign: 6 first strokes x 6 second strokes, commonest signs first; rarer signs beyond 36 reuse codes
    c=[x for x,_ in Counter("".join(W)).most_common()]; P=[a+b for s in range(11) for i,a in enumerate("αβγδεζ") for j,b in enumerate("ηθικλμ") if i+j==s]; return {x:P[i%36] for i,x in enumerate(c)}
def extra(L,x,seed=0):
    """L: list of (words, top, end). x: dict of steps"""
    r=random.Random(seed); A=[w for l in L for w in l[0]]; al=[c for c,_ in Counter("".join(A)).most_common(12)]; L=[(list(l[0]),)+tuple(l[1:]) for l in L]
    if "hard" in x: L=[([w if j<len(l[0])-1 else S(w,r,2) for j,w in enumerate(l[0])],)+l[1:] for l in L]
    if "mix" in x:
        for l in L: r.shuffle(l[0])
    if "copy" in x:
        past=[]
        for l in L:
            for j,w in enumerate(l[0]):
                if past and r.random()<x["copy"]:
                    w=past[-min(len(past),1+int(r.expovariate(1/8)))]
                    if r.random()<.75 and w: i=r.randrange(len(w)); w=w[:i]+r.choice(al)+w[i+1:]
                    l[0][j]=w
                past.append(w)
    if "build" in x:
        t=codes([w for l in L for w in l[0]]); L=[(["".join(t[c] for c in w) for w in l[0]],)+l[1:] for l in L]
    if "join" in x:
        last=[c for c,_ in Counter(w[-1] for l in L for w in l[0]).most_common()]; cl=set(last[::2]); L=[([w if j==0 or l[0][j-1][-1] not in cl or r.random()>.6 else "λ"+w for j,w in enumerate(l[0])],)+l[1:] for l in L]
    if "start" in x: L=[([r.choice("λμν")+w if j==0 and r.random()<.4 else w for j,w in enumerate(l[0])],)+l[1:] for l in L]
    if "end" in x: L=[([w[:-1]+"ω" if j==len(l[0])-1 and len(w)>1 and r.random()<.25 else w for j,w in enumerate(l[0])],)+l[1:] for l in L]
    return L
G2=[("+ line-start sign",dict(start=1)),("+ line-end flourish",dict(end=1)),("+ last word cut to fit",dict(hard=1)),("+ 15% copied words",dict(copy=.15)),("+ 30% copied words",dict(copy=.3)),("+ join rule",dict(join=1)),("+ build-up spelling",dict(build=1)),("+ order shuffled",dict(mix=1)),
("+ copy, join, both edges",dict(copy=.3,join=1,start=1,end=1)),("+ build-up, copy, join, edges",dict(build=1,copy=.3,join=1,start=1,end=1)),("+ all of these, shuffled",dict(build=1,copy=.3,join=1,start=1,end=1,mix=1))]
