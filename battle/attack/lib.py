"""Shared set-up for the attack. ATT_READ=IT2a switches the reading before anything else loads. Nothing in battle/ is changed."""
import os,sys; from pathlib import Path
sys.dont_write_bytecode=True; A=Path(__file__).resolve().parent; B0=A.parent; ROOT0=B0.parent; sys.path[:0]=[str(B0),str(ROOT0/"copying"),str(ROOT0/"src")]
import base
if os.environ.get("ATT_READ")=="IT2a": base.LINES=base.T.format(base.T.load(ROOT0/"replication/IT2a-n.txt"))
import ring; from ring import *; import kit, pickle, time
import report
# further matches: groups that were not in the battle (scribe 2). Learn on odd sheets, for which refits of Markelov exist on disk, then swap
XR={"C1":("bath",0),"D1":("s2plants",0)}
kit.ROUNDS.update(XR); ROUNDS.update(XR)
_old=ring.settings
def settings(r):
    if r not in XR: return _old(r)
    g,q=XR[r]; lsw,_=hand(sheets(g)[q::2]); c=[ROOT/f"copying/{x}" for x in (f"fit_{g}_11.json",f"fit_{g}_12.json",f"attack/long_{g}_21.json")]
    d=min(((json.load(open(p,encoding="latin-1")),p) for p in c if p.exists()),key=lambda x:x[0]["loss"]); return d[0]["params"],lsw,f"{d[1].name}, loss {d[0]['loss']:.0f}"
ring.settings=settings
ring.RARE=sorted({u for g in ("home","stars","bath","s2plants") for b in sheets(g) for p in b["pages"] for _,l in p["lines"] for w in l for u in w if u[0] in "{@"}); ring.ENC.clear(); ring.ENC.update({g:chr(0xE000+i) for i,g in enumerate(ring.RARE)}); ring.DEC.clear(); ring.DEC.update({v:k for k,v in ring.ENC.items()})
def totals(M,R,ts=None,f=pts):
    """texts x tests points, tests in order of ALL"""
    return np.array([[f(zed(R,m,k)) for k in ALL] for m in M])
KI=[[ALL.index(k) for k in TESTS[i]] for i in range(1,8)]
def total(P,w=None): # P: tests -> kind means -> total
    k=np.array([np.nanmean(P[...,i],axis=-1) for i in KI]); return 100*np.average(k,axis=0,weights=w)
# other ways to cut the sheets in two: "home~3" = the same sheets, dealt at random (seed 3) into two halves, page order kept inside a half
_sh=base.sheets
def sheets2(g):
    if "~" not in g: return _sh(g)
    n,s=g.split("~"); x=_sh(n); i=list(range(len(x))); random.Random(int(s)).shuffle(i); k=(len(x)+1)//2; a,b=sorted(i[:k]),sorted(i[k:]); o=[None]*len(x); o[0::2]=[x[j] for j in a]; o[1::2]=[x[j] for j in b]; return o
for m_ in (kit,ring): m_.sheets=sheets2
sheets=sheets2
XS={f"H{s}":(f"home~{s}",0) for s in (1,2,3)}|{f"S{s}":(f"stars~{s}",0) for s in (1,2)}; kit.ROUNDS.update(XS); ROUNDS.update(XS)
_s1=ring.settings
def settings2(r):
    if r not in XS: return _s1(r)
    if r[0]=="H": return HIS,None,"published (tuned on the odd sheets, so partly on judged ones: a gift to him)"
    d=json.load(open(ROOT/"copying/attack/long_stars_21.json",encoding="latin-1")); return d["params"],hand(sheets("stars")[0::2])[0],"long refit (tuned on the odd sheets: a gift to him)"
ring.settings=settings2
def tune_(learn):
    try: return tune(learn)
    except ZeroDivisionError: return ((.06,.2,4),.5) # too few lines for the yardstick (it needs lines 150 apart): strengths found on scribe 2's bathing pages
def prepare(pool,rs):
    S={};R={};F={}
    for r in rs:
        g,q=ROUNDS[r]; learn,judged=ring.halves(g,q); S[r]=dict(markelov=ring.settings(r),tune=tune_(learn)); R[r]=ruler(pool,learn,judged,"sheet" if g.startswith("home") else "leaf"); F[r]=(ref(judged),set(T.words_of(learn))); print(r,"learn",len(T.words_of(learn)),"judged",len(T.words_of(judged)),"|",S[r]["markelov"][2],"|",S[r]["tune"],flush=True)
    return S,R,F
