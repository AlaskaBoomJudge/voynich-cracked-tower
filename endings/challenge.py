import sys,re,html,unicodedata; sys.path[:0]=["endings","lists"]
from run import *; import texts as LT
def tok(t): t=unicodedata.normalize("NFD",t.lower()); return [list(w) for w in re.findall(r"[^\W\d_]+","".join(c for c in t if not unicodedata.combining(c)))]
h=open("data/raw/ars_notoria/notoria.htm",encoding="latin-1").read(); h=html.unescape(re.sub(r"<[^>]+>"," ",re.sub(r"(?is)<(script|style).*?</\1>|</?(p|br|h\d|tr|td|div)[^>]*>","\n",h))); S=set("the of and to in thou thy this that is shall be which for it with or as by then these are his".split()); en=[]
for p in re.split(r"\n\s*\n",h):
    w=tok(p)
    if len(w)>25 and sum("".join(x) in S for x in w)/len(w)>.25: en+=w
tur=[]
for f in("dede_korkut_dresden","yunus_emre_ilahiler"): tur+=tok(open(f"data/raw/old_turkish/turkish_{f}.txt",encoding="utf8",errors="ignore").read())
lin=[list(w) for U in(LT.linnaeus(),) for k in U for _,r in U[k] for w,_ in r if len(w)>0]; api=[list(w) for k,v in LT.apicius().items() for _,r in v for w,_ in r]
raw="".join(LT.gut(f) for f in("pg20771.txt","pg27049.txt")); 
names=[]   # GENUS epithet: "1. SALVIA foliis" keeps the margin name of the species where printed; else caps words only
for l in raw.splitlines():
    m=re.match(r"^\s*([A-Z][A-Za-z]+)\s+([a-z]+)\.",l)
    if m: names+=[list(m[1].lower()),list(m[2])]
import glob,os
fr=[]
for f in glob.glob("data/raw/scribal/bnf_fr412/**/*",recursive=True):
    if f.endswith((".xml",".txt")) and os.path.isfile(f): t=open(f,encoding="utf8",errors="ignore").read(); fr+=tok(" ".join(re.findall(r'CONTENT="([^"]*)"|<Unicode>([^<]*)',t) and [a or b for a,b in re.findall(r'CONTENT="([^"]*)"|<Unicode>([^<]*)',t)]))
heb=tok(open("data/raw/rt2026/lm_hebrew.txt",encoding="utf8",errors="ignore").read())
def drop(W,k=60): C=Counter("".join(w) for w in W); q={w for w,_ in C.most_common(k)}; return [w for w in W if "".join(w) not in q]
vw=[(n,l) for n,L in vo for l in L]
def cut(N):   # whole pages drawn at random until N words
    r=random.Random(4); P=vo[:]; r.shuffle(P); o=[];c=0
    for x in P:
        o.append(x); c+=sum(map(len,x[1]))
        if c>=N: break
    return o
def nod(T,k=60): C=Counter("".join(w) for _,L in T for l in L for w in l); q={w for w,_ in C.most_common(k)}; T=[(n,[[w for w in l if "".join(w) not in q] for l in L]) for n,L in T]; return [(n,[l for l in L if l]) for n,L in T if any(L)]
lat=words(M+"latin_herbarium_egerton747.txt")
if __name__=="__main__":
    for n,W in(("English 1657",en),("Old French",fr),("Turkish",tur),("Hebrew",heb),("Latin herbal",lat),("Plant list, Linnaeus",lin),("Plant names only",names),("Latin recipes, Apicius",api),("English, no common words",drop(en)),("Linnaeus, no common words",drop(lin)),("Latin herbal, no common words",drop(lat))):
        if len(W)<2500: print(n,"too short",len(W)," ".join("".join(w) for w in W[:12])); continue
        T=pour(W); N=min(len(W),nw); a=score(T); b=score(T,strict=True); V=cut(N); V=nod(V) if "no common" in n else V; v=score(V); vs=score(V,strict=True); s=score(shuf(T))
        print(f"{n:30s} words {N:6d} | score {a[1]:6.1f} (z {a[3]:.0f}) strict {b[1]:5.1f} | Voynich same size {v[1]:5.1f} strict {vs[1]:5.1f} | shuffled {s[1]:4.1f} | "+" ".join("".join(w) for w in W[2000:2009]),flush=True)
