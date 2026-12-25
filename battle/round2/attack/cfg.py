"""Set-up for the attack on round two. VAR picks the variant:
 new   = battle's matches, fresh seeds         it = same matches, IT2a reading
 deal1/deal2 = the same sheets dealt at random into two halves (both directions)
 s2    = scribe 2's bathing pages, both directions (as B1, B2)
Every program gets a layout filled with a dummy word, so no judged word can reach it. Files go to attack/w/<VAR>/."""
import os,sys; from pathlib import Path
VAR=os.environ.get("VAR","new"); HERE=Path(__file__).resolve().parent; R2=HERE.parent
if VAR=="it": os.environ["ATT_READ"]="IT2a"
sys.path[:0]=[str(R2.parent/"attack"),str(R2)]; sys.dont_write_bytecode=True
from lib import *
import lib
HERE=Path(__file__).resolve().parent; R2=HERE.parent   # the star import brings its own HERE
W=HERE/"w"/VAR; (W/"give").mkdir(parents=True,exist_ok=True); (W/"texts").mkdir(exist_ok=True)
STD=dict(A1=("home",0),A2=("home",1),B1=("stars",0),B2=("stars",1))
if VAR.startswith("deal"): d=VAR[4:]; STD=dict(A1=(f"home~{d}",0),A2=(f"home~{d}",1),B1=(f"stars~{d}",0),B2=(f"stars~{d}",1))
if VAR=="s2": STD=dict(B1=("bath",0),B2=("bath",1))
ROUNDS.update(STD); RS=list(STD); UNIT=lambda r:"sheet" if r[0]=="A" else "leaf"
def msettings(r):
    g,q=STD[r]; learn=halves(g,q)[0]
    if VAR in("new","it"): return lib._old(r)
    if VAR=="s2": c=[ROOT/f"copying/{x}" for x in ("fit_bath_11.json","fit_bath_12.json","attack/long_bath_21.json")]; d,p=min(((json.load(open(p,encoding="latin-1")),p) for p in c if p.exists()),key=lambda x:x[0]["loss"]); return d["params"],hand(learn)[0],p.name
    if r[0]=="A": return HIS,None,"published"
    d=json.load(open(ROOT/"copying/attack/long_stars_21.json",encoding="latin-1")); return d["params"],hand(learn)[0],"long refit"
def dummy(bs,w="o"): return [dict(key=b["key"],pages=[dict(name=p["name"],lines=[(ps,[(w,)]*len(l)) for ps,l in p["lines"]]) for p in b["pages"]]) for b in bs]
def give():
    for r in RS:
        L,J=halves(*STD[r]); (W/f"give/{r}.learn.txt").write_text(dump([L]),encoding="utf8"); (W/f"give/{r}.layout.txt").write_text(dump([dummy(J,"x")]),encoding="utf8")
FILE=lambda i,r:W/f"texts/{i}.{r}.txt"
def load(i,r): return parse(FILE(i,r).read_text(encoding="utf8"))
