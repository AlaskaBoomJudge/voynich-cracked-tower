import sys,re,os; sys.path[:0]=["pixels","numerals"]
import numpy as np
from collections import Counter,defaultdict
from slots import Chain
U="אבגדהוזחט"; T="יכלמנסעפצ"; H="קרשת"; FIN=str.maketrans("ךםןףץ","כמנפצ")
VAL={**{c:i+1 for i,c in enumerate(U)},**{c:10*(i+1) for i,c in enumerate(T)},**{c:100*(i+1) for i,c in enumerate(H)}}
def heb(n):
    o=U[n//1000-1] if n>=1000 else ""; n%=1000; h=n//100; n%=100
    while h>=4: o+="ת"; h-=4
    if h: o+=H[h-1]
    if n in(15,16): return o+"ט"+U[n-10]
    return o+(T[n//10-1] if n>9 else "")+(U[n%10-1] if n%10 else "")
GU="αβγδεϛζηθ"; GT="ικλμνξοπϟ"; GH="ρστυφχψωϡ"
def grk(n):
    o=GU[n//1000-1] if n>=1000 else ""; n%=1000
    return o+(GH[n//100-1] if n>99 else "")+(GT[n%100//10-1] if n%100>9 else "")+(GU[n%10-1] if n%10 else "")
def roman(n):
    o="m"*(n//1000); n%=1000
    for v,t in((900,"cm"),(500,"d"),(400,"cd"),(100,"c"),(90,"xc"),(50,"l"),(40,"xl"),(10,"x"),(9,"ix"),(5,"v"),(4,"iv"),(1,"i")):
        while n>=v: o+=t; n-=v
    return o
def bible(l,nt=True):
    t=open(f"guides/texts/bible/{l}.xml",encoding="utf8",errors="replace").read(); NT="MAT MAR LUK JOH ACT".split(); o=[]
    for m in re.finditer(r'<seg id=["\']b\.([A-Z0-9]+)\.\d+\.\d+["\'][^>]*>(.*?)</seg>',t,re.S):
        if (m[1] in NT)==nt: o.append(m[2])
    return " ".join(o)
def hebrew(nt=True):
    import unicodedata
    t="".join(c for c in unicodedata.normalize("NFD",bible("Hebrew",nt)) if not unicodedata.combining(c)); return re.findall("[א-ת]+",t.translate(FIN))
def german(): return re.findall(r"[a-zäöüß]+",bible("German").lower())
def korean():
    o=[]
    for c in re.findall("[가-힣]",bible("Korean")):
        i=ord(c)-0xAC00; a,b,d=i//588,i%588//28,i%28; o.append(chr(0x1100+a)+chr(0x1161+b)+(chr(0x11A7+d) if d else ""))
    return o
def book(f): return re.findall(r"[a-zçñ]+",open(f"data/raw/medieval_books/{f}.txt",encoding="utf8",errors="replace").read().lower().replace("v","u").replace("j","i").replace("w","uu"))
def rd(f):
    from dig import join
    return [join(w) for l in open(f,encoding="utf8") for w in l.split()]
SELF="data/raw/rt2026/data__controls__selfcitation__selfcite_seed1.txt"
LA="abcdefghiklmnopqrstuxyz"; LP={c:i+1 for i,c in enumerate(LA)}; LT={c:(i%9+1)*10**(i//9) for i,c in enumerate(LA)}
def voy():
    from dig import sel
    return {h:[(n,[[w for w in l[0] if "?" not in w] for l in L]) for n,L in sel(h)] for h in "123"}
def first(ws,n=9999): return list(dict.fromkeys(ws))[:n]
def chain(words,n,seed):
    rng=np.random.default_rng(seed); c=Chain(words); return [c.make(rng) for _ in range(n)]
def nat(n,seed,N=9999): return [int(x) for x in np.exp(np.random.default_rng(seed).uniform(0,np.log(N+1),n))]
