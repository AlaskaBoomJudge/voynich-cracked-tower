from lib import *
byn=sorted(P4,key=lambda n:NR[n])
NOTW=set("∕‸⟦⟧")
def isl(w): return bool(w) and all(U.combining(c) for c in U.normalize("NFD",w))
def cleaned(ns,level):
    """1: slashes and brackets out, loose superscripts joined to the word before. 2: also one shape for every nasal/tilde mark, one for hooks. 3: also the commonest abbreviations written out"""
    o=[]
    for n in ns:
        for a,w in pg[n]:
            w="".join(c for c in w if c not in NOTW)
            if not w: continue
            if isl(w) and o and o[-1][0][0]==n: o[-1]=(o[-1][0],o[-1][1]+w); continue
            o.append(((n,a),w))
    if level>=2:
        T="\u0303\u0304\u0342\u1dc9\u0302\u0305\u0306\u030c"; H="\u033e\u1dd1\u1dd2\u0309\u035b"
        def f(w):
            w=U.normalize("NFD",w); w="".join("\u0303" if c in T else "\u033e" if c in H else c for c in w); return re.sub("\u0303+","\u0303",w).replace("v","u").replace("j","i")
        o=[(a,f(w)) for a,w in o]
    if level>=3:
        t="\u0303"; X={"⁊":"et","÷":"est","e"+t:"est","i"+t:"in","no"+t:"non","ꝙ":"quod","ꝙ"+t:"quod","qd":"quod","q"+t+"d":"quod","cu"+t:"cum","q"+t:"que","ꝑ":"per","ꝓ":"pro","q\u0365":"qui","q\u0363":"qua","q\u0366":"quo","aut"+t:"autem","au"+t+"t":"autem","au"+t:"autem","eni"+t:"enim","su"+t+"t":"sunt","n"+t:"nam","tn"+t:"tamen","hc":"hoc","h"+"ᶜ":"hoc","sic"+t:"sicut","si"+t+"c":"sicut","s"+"\u033e":"ser"}
        def g(w):
            if w in X: return X[w]
            w=w.replace("ꝑ","per").replace("ꝓ","pro").replace("ꝯ","con").replace("ꝰ","us").replace("ꝝ","rum").replace("⁊","et").replace("\u0363","a").replace("\u0364","e").replace("\u0365","i").replace("\u0366","o").replace("\u0367","u").replace("\u036b","m").replace("\u036d","t").replace("ꝙ","quod")
            w=re.sub("([aeiou])"+t,r"\1m",w); w=re.sub("m([dtcgqsnfr])",r"n\1",w); return "".join(c for c in w if not U.combining(c)) or w
        o=[(a,g(w)) for a,w in o]
    return o
