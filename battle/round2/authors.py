"""Tests written by OTHER people, run unedited from data/raw/rivals and data/raw/markelov on any battle text.
Lists: Markelov (19 statistics), Quadrada (measures.py), Beyer (battery.py + mechanism/tests.py), SachekDenis (tier2_metrics.py).
Our part: file shapes, an empty pandas stand-in, and which numbers of a returned table are read off (listed below)."""
import sys,types,json,math,random,os,importlib.util,warnings; from pathlib import Path; from collections import defaultdict
sys.dont_write_bytecode=True; warnings.filterwarnings("ignore")
import numpy as np
from kit import B,ROOT,vs,T
RIV=ROOT/"data/raw/rivals"
if "pandas" not in sys.modules: sys.modules["pandas"]=types.ModuleType("pandas")
def _div(a,b):
    try: return a/b
    except ZeroDivisionError: return float("nan")
def load_safe(name,path):
    """the file as it is, except that a division by zero gives "no value" instead of stopping (a fake may have no single case of a habit). Done in memory."""
    import ast
    class F(ast.NodeTransformer):
        def visit_BinOp(s,n):
            s.generic_visit(n); return ast.copy_location(ast.Call(ast.Name("_div",ast.Load()),[n.left,n.right],[]),n) if isinstance(n.op,ast.Div) else n
    m=types.ModuleType(name); m.__file__=str(path); m._div=_div; sys.modules[name]=m; exec(compile(ast.fix_missing_locations(F().visit(ast.parse(Path(path).read_text(encoding="utf8")))),str(path),"exec"),m.__dict__); return m
def load(name,path,extra=None):
    if extra and str(extra) not in sys.path: sys.path.insert(0,str(extra))
    s=importlib.util.spec_from_file_location(name,path); m=importlib.util.module_from_spec(s); sys.modules[name]=m; s.loader.exec_module(m); return m
Q=load_safe("q_measures",RIV/"skribe/scribe/measures.py"); S2=load("s_tier2",RIV/"syllable/analysis/tier2_metrics.py",RIV/"syllable/analysis")
_old={k:sys.modules.pop(k) for k in ("voynich","mechanism") if k in sys.modules} # src/ has a module of the same name
sys.path.insert(0,str(RIV/"e3")); from mechanism import tests as BT; from mechanism.corpus import Corpus,Ln,Pg; from voynich import battery as BB
sys.path.remove(str(RIV/"e3")); [sys.modules.__setitem__(k,v) for k,v in _old.items()]
plain=lambda w:"".join("" if u[0]=="@" else u.strip("{}") for u in w) or "o" # rare signs: codes dropped, joined signs written out, as the outside loaders do
def rowsof(t):
    """-> sheet, page, start of paragraph, end of paragraph, words"""
    o=[]
    for b in t:
        for p in b["pages"]:
            L=p["lines"]
            for i,(ps,l) in enumerate(L): o.append((b["key"] if isinstance(b["key"],str) else "".join(b["key"]),p["name"],bool(ps),i+1==len(L) or bool(L[i+1][0]),[plain(w) for w in l]))
    return o
def quad_lines(t,style): return [dict(page=p,quire=s[0],locus="",sheet=s,lang=style,hand="1" if style=="A" else "3",section="herbal" if style=="A" else "stars",ps=int(a),pe=int(z),ws=w,gb=[False]*len(w)) for s,p,a,z,w in rowsof(t)]
def quadrada(t,r,learn,seed):
    Q.SLOTS=[set(s) for s in json.load(open(B/f"round2/adapters/skribe/work_{r}/night_generator/slots.json"))]   # his own slot list is not in the download
    Q.set_reference(quad_lines(learn,r[0])); return {k:float(v) for k,v in Q.evaluate(quad_lines(t,r[0]),seed).items()}
def beyer(t,r,seed):
    P={}
    for s,p,a,z,w in rowsof(t):
        if p not in P: P[p]=Pg(id=p,lines=[],hand="1" if r[0]=="A" else "3",quire=s,section="H" if r[0]=="A" else "S",lang=r[0])
        P[p].lines.append(Ln(toks=w,para_final=z,eligible=True))
    c=Corpus(r,list(P.values()),"eva","V"); o={}
    def g(f):
        try: f()
        except (ZeroDivisionError,ValueError,IndexError,TypeError,KeyError): pass
    def battery(): o.update({"battery "+k:v for k,v in BB.battery([[l.toks for l in p.lines] for p in c.pages],"x").items() if k not in ("label","tokens")})
    def t1(): x=BT.t1(c,reps=20); o.update({"T1 excess over the line break":x["excess_break"],"T1 excess in the line":x["excess_within"]})
    def t2():
        for k in ("margin","para"): x=BT.t2a(c,k,perms=20); o["T2a last sign, "+k]=x["excess"]; o["T2a length of last word, "+k]=x["mean_len_final"]
        o["T2b room left at line ends"]=BT.t2b(c,lambda p:True,sims=20)["T"]; o["T2c last word again next line"]=BT.t2c(c,perms=40)["ratio_tok"]
    def t3():
        x=BT.t3a(c); o["T3a forbidden sign pairs"]=x["rho"]; o.update({"T3c "+k:v for k,v in BT.t3c(c).items()})
    def t3b(): x=BT.t3b(c); o["T3b order of signs"]=x["consistency"]; o["T3b words in one order"]=x["monotone"]
    def t4():
        x=BT.t4a(c,reps=2); [o.__setitem__(f"T4a {k} sign, lags 2 to 4",float(np.mean(x[k]["ratio"][:3]))) for k in x]; x=BT.t4b(c,reps=2); [o.__setitem__(f"T4b same place, {d} below",x[d]["ratio"]) for d in x]
        x=BT.t4c(c,reps=2); o["T4c next line alike"]=x["ratio"][0]; o["T4c likeness falls with distance"]=x["slope_1_8"]
    def t5():
        x=BT._excess_matrix(c.pages,c.units,np.random.default_rng(seed),5); o["T5 step to next page"]=float(np.mean(np.diag(x,1))); o["T5 any two pages"]=float(x[np.triu_indices(len(x),1)].mean())
    def t6(): x=BT.t6a(c,reps=2); o["T6a recent words come back"]=x["DI_exact"]; o["T6a near-copies come back"]=x["DI_near"]
    def t7(): x=BT.t7b(c,perms=2); o["T7b odd words per 1000"]=x["rate_per_1000"]; o["T7b odd words that recur"]=x["recurrence_share"]; o["T7b odd words that are slips"]=x["slip_share"]
    for f in (battery,t1,t2,t3,t3b,t4,t5,t6,t7): g(f)
    return {k:float("nan") if v is None else float(v) for k,v in o.items()}
def sachek(t):
    P=[];cur=[]
    for s,p,a,z,w in rowsof(t):
        cur.append(w)
        if z: P.append(cur); cur=[]
    if cur: P.append(cur)
    return {k:float(v) for k,v in S2.measure_document(P)[0].items() if k not in ("words per line mean","lines","paras","para lines mean")}   # these four are given by the layout
def markelov(t,seed): return {k:float(v) for k,v in vs.Metrics.whole_text_metrics(t,random.Random(seed),shuffles=6).items()}
LISTS=("Markelov","Quadrada","Beyer","SachekDenis")
def measures(t,r,learn,seed=0):
    """-> {list: {test: value}}"""
    return {"Markelov":markelov(t,seed),"Quadrada":quadrada(t,r,learn,seed),"Beyer":beyer(t,r,seed),"SachekDenis":sachek(t)}
if __name__=="__main__":
    import time,cProfile; from kit import *
    for r in ("A1","B1"):
        L,J=halves(*ROUNDS[r]); 
        for n,f in (("Markelov",lambda t,l:markelov(t,0)),("Quadrada",lambda t,l:quadrada(t,r,l,0)),("Beyer",lambda t,l:beyer(t,r,0)),("SachekDenis",lambda t,l:sachek(t))):
            t0=time.time(); a=f(J,L); t1=time.time(); b=f(L,J); print("##",r,n,len(a),"tests, seconds %.1f"%(t1-t0)); print({k:(round(a[k],3),round(b.get(k,9e9),3)) for k in a})
