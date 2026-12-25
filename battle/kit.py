"""Loading, text files, measures. Markelov's program and measures are used unedited (MIT, github.com/amarcus/voynich)."""
import sys,re,random,math,json; from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parent.parent; B=ROOT/"battle"; sys.path[:0]=[str(ROOT/"copying"),str(ROOT/"src")]
import warnings; warnings.filterwarnings("ignore")
from score import *; import score
from groups import hand
ROUNDS={"A1":("home",0),"A2":("home",1),"B1":("stars",0),"B2":("stars",1)}
def halves(g,q):
    s=sheets(g) if isinstance(g,str) else g; return s[q::2],s[1-q::2]
# ---------- text files: one line of writing per line. "@text n", "@sheet x", "@page f1r" on their own lines; "P " starts a paragraph, "L " is any other line
def dump(texts,head=""):
    o=["# "+l for l in head.splitlines()]
    for i,t in enumerate(texts):
        o.append(f"@text {i}")
        for b in t:
            o.append("@sheet "+"".join(b["key"]) if isinstance(b["key"],tuple) else "@sheet "+str(b["key"]))
            for p in b["pages"]:
                o.append("@page "+p["name"]); o+=[("P " if ps else "L ")+" ".join("".join(w) for w in l) for ps,l in p["lines"]]
    return "\n".join(o)+"\n"
G=re.compile(r"\{[^}]*\}|@\d+;|[A-Za-z]")
def word(x): return T.to_units(tuple(G.findall(x)))
def parse(s):
    """-> list of texts. Without @sheet/@page everything lands on one page; see chunks()."""
    out=[];t=b=p=None
    for r in s.splitlines():
        if not r.strip() or r[0]=="#": continue
        k,_,v=r.partition(" ")
        if k=="@text": t=[];out.append(t);b=p=None;continue
        if t is None: t=[];out.append(t)
        if k=="@sheet": b=dict(key=v,pages=[]);t.append(b);p=None;continue
        if b is None: b=dict(key="x",pages=[]);t.append(b)
        if k=="@page": p=dict(name=v,lines=[]);b["pages"].append(p);continue
        if p is None: p=dict(name="f1r",lines=[]);b["pages"].append(p)
        ps=k=="P"; ws=[w for w in map(word,(v if k in "PL" else r).replace("."," ").split()) if w]
        if ws: p["lines"].append((ps,ws))
    return out
def normal(t): return parse(dump([t]))[0]
# ---------- measures
KIND={1:["h2","word length","length spread","glyph order","pairs_js","loop_l"],
2:["hapax share","growth","cover_half","valid_once","drop_in","new_words"],
3:["near2_5","near6_20","two_apart","next_line","open_changes","near repeat ×","immediate repeat ×","repeated pairs ×","same word above ×","similar word above / displaced","shared glyphs left ×","shared glyphs above ×","gallows edit share"],
4:["junction, bits","junction across line, bits","join_kind","middles"],
5:["line edges, bits","second_sign","bare_bench","drop_first","above","order","first_js","last_js"],
6:["p,f at paragraph start","top_pf","par_js"],
7:["page_turn","rare_page","bifolio island","island stability","page_taste","sheet_taste"]}
KN={1:"Sign chains",2:"Stock of words",3:"Look-alike neighbors",4:"Joins across spaces",5:"Line starts, ends",6:"Paragraph tops",7:"Page to page"}
ONE={"join_kind":-1,"pairs_js":1,"first_js":1,"last_js":1,"par_js":1} # sign = direction that is bad
def tabs(t):
    pr=Counter();fi=Counter();la=Counter();pa=Counter()
    for b in t:
        for p in b["pages"]:
            for ps,l in p["lines"]:
                for w in l: q=("#",)+w+("#",); pr.update(zip(q,q[1:]))
                (pa if ps else fi)[l[0][0]]+=1
                if len(l)>1: la[l[-1][-1]]+=1
    return dict(pairs_js=pr,first_js=fi,last_js=la,par_js=pa)
def js0(a,b): return js(a,b) if a and b else float("nan")
def taste(t,by,rng):
    """bits per 100 words: how far pages (or sheets) have favorite words, luck taken off"""
    U=[[w for _,l in p["lines"] for w in l] for b in t for p in b["pages"]] if by=="page" else [[w for p in b["pages"] for _,l in p["lines"] for w in l] for b in t]
    W=[w for u in U for w in u]; I=[i for i,u in enumerate(U) for _ in u]; c=Counter(W); X=[w if c[w]>=5 else "~" for w in W]
    f=lambda i:MI(list(zip(X,i))); r=0.
    for _ in range(4): j=I[:]; rng.shuffle(j); r+=f(j)/4
    return 100*(f(I)-r)
def measure(t,judged,learn,seed=0,sh=6):
    """judged: for table tests (what to compare with). learn: whose words count as known"""
    r=random.Random(seed); o={}
    try: o.update(vs.Metrics.whole_text_metrics(t,r,shuffles=sh))
    except ZeroDivisionError: pass
    try: o.update(outside(t,judged["joins"],seed))
    except (ValueError,ZeroDivisionError,IndexError): pass
    a=tabs(t); o.update({k:js0(a[k],judged[k]) for k in a})
    W=T.words_of(t); o["new_words"]=100*sum(w not in learn for w in W)/len(W)
    o["page_taste"]=taste(t,"page",r); o["sheet_taste"]=taste(t,"sheet",r); return o
def ref(t): return {**tabs(t),"joins":reference(t)}
def mm(a): return measure(*a)
def ruler(pool,learn,judged,unit):
    """zero points, error widths and the real other half's own values"""
    U=(lambda x:x) if unit=="sheet" else leaves; L,Q=U(learn),U(judged); vl,vq=set(T.words_of(learn)),set(T.words_of(judged)); rl,rq=ref(learn),ref(judged); dr=lambda X,i:X[:i]+X[i+1:]
    J=[(Q,rl,vl,0,12),(L,rq,vq,0,12)]+[(dr(Q,i),rl,vl,i+1,6) for i in range(len(Q))]+[(dr(L,i),rq,vq,i+1,6) for i in range(len(L))]+[(L,ref(dr(Q,i)),vq,0,6) for i in range(len(Q))]
    R=list(pool.map(mm,J)); q,l=R[0],R[1]; a=R[2:2+len(Q)]; b=R[2+len(Q):2+len(Q)+len(L)]; c=R[2+len(Q)+len(L):]; out={}
    for k in sum(KIND.values(),[]):
        z,e=(l[k],math.hypot(se(b,k),se(c,k))) if k in ONE else (q[k],math.hypot(se(a,k),se(b,k)))
        out[k]=(z,max(e,.02*abs(z),1e-6),l[k])
    return out
def zed(R,m,k):
    z0,e,_=R[k]; v=m.get(k,float("nan")); z=(v-z0)/e
    if k in ONE and not math.isnan(z): z=z if z*ONE[k]>0 else 0.
    return z
def pts(z): return 0. if math.isnan(z) else min(1.,max(0.,(4-abs(z))/3))
