"""Collects or rewrites all texts -> cache/<id>.<round>.pkl (can be deleted; this file makes them again). Usage: store.py"""
from kit import *; import ring,pickle
from ring import *
R2=B/"round2"; CA=R2/"cache"; CA.mkdir(exist_ok=True); sys.path.insert(0,str(B/"attack"))
OLD={"markelov":"Markelov","markelov_rep":"Markelov + repairs (our change)","big":"Big wheel","stream":"Stream + position","echo":"Echo wheel","drift":"Drift wheel","chain":"Letter chain","shuffled":"Shuffled words"}
OSIDE={"markelov_all":"Markelov, all sheets as memory (our change)","big_one":"Big wheel, one sheet","chain_one":"Letter chain, one sheet"}; OCT={"copier":"CONTROL photocopier","thief":"CONTROL line thief"}
NEW={"skribe":"skribe_as_published","e3":"e3_refitted","syll":"syllable_refitted"}; NSIDE={"skribe_refit":"skribe_refitted","skribe_noslot":"skribe_slots_off","e3_pub":"e3_published","syll_pub":"syllable_as_published"}
RANKED=list(OLD)+list(NEW); SIDES=list(NSIDE)+list(OSIDE); CHEAT=list(OCT)+["snip","smudge"]
AUTHOR={"markelov":"Markelov","markelov_rep":"Markelov","markelov_all":"Markelov","skribe":"Quadrada","skribe_refit":"Quadrada","skribe_noslot":"Quadrada","e3":"Beyer","e3_pub":"Beyer","syll":"SachekDenis","syll_pub":"SachekDenis"}
LABEL={**OLD,**OSIDE,**OCT,"skribe":"Skribe (Quadrada)","e3":"E3 (Beyer)","syll":"Syllables (SachekDenis)","skribe_refit":"Skribe, refitted","skribe_noslot":"Skribe, no slot check","e3_pub":"E3, as published","syll_pub":"Syllables, as published","snip":"CONTROL snippet paster","smudge":"CONTROL smudged photocopier","REAL":"REAL other half"}
def get(i,r):
    if i=="REAL": return [normal(halves(*ROUNDS[r])[0])]
    return pickle.load(open(CA/f"{i}.{r}.pkl","rb"))
def make(a):
    i,r=a
    if i in NEW or i in NSIDE: X=parse((R2/f"texts/{ {**NEW,**NSIDE}[i]}.{r}.txt").read_text(encoding="utf8"))
    elif i in("snip","smudge"):
        import cheats; L,J=halves(*ROUNDS[r]); X=[normal(getattr(cheats,i)(L,J,random.Random(s))) for s in range(20)]
    else: X=[normal(make1({**OLD,**OSIDE,**OCT}[i],r,9000+s)) for s in range(40)]
    J=halves(*ROUNDS[r])[1]; sh=lambda t:[(p["name"],ps,len(l)) for b in t for p in b["pages"] for ps,l in p["lines"]]
    ok=i in CHEAT or all(sh(x)==sh(J) for x in X); pickle.dump(X,open(CA/f"{i}.{r}.pkl","wb")); return i,r,len(X),len({repr(x) for x in X}),ok
if __name__=="__main__":
    S=json.load(open(B/"results.json",encoding="utf8"))["settings"]
    with ProcessPoolExecutor(3,initializer=init,initargs=(S,{})) as p:
        for o in p.map(make,[(i,r) for i in RANKED+SIDES+CHEAT for r in ROUNDS]): print(*o,flush=True)
