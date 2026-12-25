"""Own shorteners: named ones, then 150 random mixes of known habits. -> a2.json"""
import sys,json,time,random,re
sys.path[:0]=["shorthand","pixels","edges/fit"]
import numpy as np
from collections import Counter
import texts
from texts import *
from facts import facts
texts.BK.update(Trotula="latin_trotula",Torrella="latin_torrella_imaginibus_astrologicis",Aegidius="latin_aegidius_corboliensis_medicaminum")
NEW=["Trotula","Torrella","Aegidius"]
TAB=[(r"^con|^com","9"),(r"^per|^par|^pro|^pre","p"),(r"^qui$|^que$|^quod$|^quam$","q"),(r"orum$|arum$|rum$","4"),(r"ibus$|bus$|que$","3"),(r"us$|os$","9"),(r"tur$|ter$|ur$","2"),(r"er(?=.)",""),(r"is$|es$","8"),(r"[mn]$",""),(r"[mn](?=[^aeiouy])","")]
def steady(w,W0,d,r,rank):
    """one word -> its written form; r is seeded by the word, so the clerk is steady"""
    if d.get("words") and rank.get(w,999)<d["words"]: x=w[:1]+(w[-1:] if len(w)>1 else "") if rank[w]>=d["words"]//3 else w[:1]
    else:
        x=w
        if r.random()<d.get("cut",0) and len(x)>d["k"]: x=x[:d["k"]]+d.get("sign","")
        elif r.random()<d.get("con",0) and len(x)>4: x=x[:2]+x[-1]
        else:
            for a,b in TAB:
                if len(x)>2 and r.random()<d.get("marks",0): x=re.sub(a,b,x) or x
        if len(x)>2: x=x[0]+"".join(c for c in x[1:-1] if c not in "aeiouy" or r.random()>=d.get("vow",0))+x[-1]
    if d.get("merge"): x=x.translate(str.maketrans({"t":"c","f":"s","y":"i","k":"c","z":"3","x":"r","g":"9"}))
    if d.get("few"): x=x.translate(str.maketrans({"4":"2","3":"9","8":"9","h":"b","d":"a","p":"q"}))
    if d.get("minim"): x=x.replace("m","iii").replace("n","ii").replace("u","ii")
    if d.get("place") and len(x)>1: x=x[:-1]+{"i":"j","s":"ʃ","r":"ʀ","a":"ɑ","e":"ę","c":"ƭ"}.get(x[-1],x[-1])
    return x
def make(words,d,seed=0):
    rank={w:i for i,(w,_) in enumerate(Counter(words).most_common(200))}; M={}; o=[]; g=random.Random(seed); hold=""
    for i,w in enumerate(words):
        key=w if not d.get("loose") else (w,i)
        if key not in M: M[key]=steady(w,words,d,random.Random(f"{seed}{key}"),rank)
        x=hold+M[key]; hold=""
        if d.get("glue") and len(w)<=3 and rank.get(w,999)<20 and g.random()<d["glue"]: hold=x; continue
        o.append(x)
    return o
def lineend(L,p,seed=0):
    r=random.Random(seed); return [([w if j<len(l[0])-1 or r.random()>p or len(w)<4 else w[:3] for j,w in enumerate(l[0])],l[1],l[2]) for l in L]
def score(b,d,extra=True):
    W=make(book(b),d); 
    if len(W)<2*N: W=make(book(b),{**d,"glue":0})
    S=[pour(q) for q in spots(W)]
    if d.get("lend"): S=[lineend(q,d["lend"]) for q in S]
    return np.nanmean([facts(q)[0] for q in S],0)
NAMED={"steady, light marks":dict(marks=.5),"steady, full marks":dict(marks=1),"steady, marks + 30 short words":dict(marks=.9,words=30),"steady, marks, joined small words":dict(marks=.7,glue=.7),
"harsh: marks, minims":dict(marks=1,minim=1),"harsh: marks, minims, cut 4":dict(marks=1,minim=1,cut=1,k=4),"harsh: marks, minims, cut 3":dict(marks=1,minim=1,cut=1,k=3),"harsh: marks, few shapes, minims, place":dict(marks=1,minim=1,merge=1,few=1,place=1),
"harsh: no vowels, few shapes, minims":dict(marks=1,vow=1,minim=1,merge=1,few=1),"harsh: all, some cut":dict(marks=1,words=30,cut=.4,k=4,minim=1,merge=1,few=1,place=1,lend=.3,glue=.3)}
g=random.Random(7)
def mix():
    d=dict(marks=g.choice([0,.5,.8,1]),words=g.choice([0,0,10,30,60]),cut=g.choice([0,0,.3,.6,1]),k=g.choice([2,3,4,5]),con=g.choice([0,0,.3,.7]),vow=g.choice([0,0,.3,.6,1]),merge=g.choice([0,1]),few=g.choice([0,1]),minim=g.choice([0,1]),place=g.choice([0,1]),lend=g.choice([0,.3,.6]),glue=g.choice([0,0,.4,.8]),loose=g.choice([0,0,1]),sign=g.choice(["","","~"])); return d
if __name__=="__main__":
    T=dict(NAMED); T.update({f"mix{i:03d}":mix() for i in range(150)}); R={}; t=time.time()
    for n,d in T.items():
        R[n]=dict(d=d,v={b:score(b,d).tolist() for b in CHOOSE+(NEW if n in NAMED else [])})
        if int(time.time()-t)%5==0: print(n,round(time.time()-t),flush=True)
        json.dump(R,open("shorthand/attack/a2.json","w"))
    # their 44 recipes on the three new Latin works
    from recipes import G1,shorten
    Z={}
    for n,d in G1:
        Z[n]={b:np.nanmean([facts(pour(q))[0] for q in spots(shorten(book(b),d))],0).tolist() for b in NEW}
        json.dump(Z,open("shorthand/attack/a2_new.json","w"))
    print("done",round(time.time()-t))
