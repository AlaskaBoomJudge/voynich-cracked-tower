"""Round three = round two's judges, unedited, with five more ranked programs and two more outside lists. judge3.py cache | lists | redraw | copy | det | report"""
import sys,os; from pathlib import Path
sys.dont_write_bytecode=True; os.environ["OMP_NUM_THREADS"]=os.environ["OPENBLAS_NUM_THREADS"]="1"
R3=Path(__file__).resolve().parent; B3=R3.parent; ROOT3=B3.parent; sys.path[:0]=[str(B3/"round2"),str(B3)]
import store,authors as Au,judge1 as j1,judge2 as j2; from store import *
import importlib,types; from concurrent.futures import ProcessPoolExecutor as PPE
CORES=6
SRC={"kestrel":ROOT3/"astra_llm/entries/kestrel.{}.txt","pen":R2/"texts/pen.{}.txt","jackdaw":R2/"texts/jackdaw.{}.txt","line":R3/"texts/line2.{}.txt","grille":R3/"texts/grille.{}.txt"}
SSRC={k:R3/("texts/"+k+".{}.txt") for k in ("line1","line3","line4","line2_pub","grille_pub")}
RANKED[:]=RANKED+[k for k in SRC if k not in RANKED]; SIDES[:]=list(SSRC); CHEAT[:]=[]
AUTHOR.update(line="adourish",line1="adourish",line3="adourish",line4="adourish",line2_pub="adourish",grille="lingengyuan",grille_pub="lingengyuan")
LABEL.update(kestrel="Kestrel (Astra)",pen="Pen-and-paper rules (ours)",jackdaw="Jackdaw (ours)",line="Line maker v2 (adourish)",grille="Chained grille, refitted by us (lingengyuan)",line1="Line maker v1",line3="Line maker v3",line4="Line maker v4",line2_pub="Line maker v2, published setting",grille_pub="Chained grille, published numbers")
# ---------- two more lists
def _mod(name,p): s=importlib.util.spec_from_file_location(name,p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
ME=_mod("ado_measures",Au.RIV/"linemaker/src/measures.py"); GL=re.compile(r"cth|ckh|cph|cfh|ch|sh|.")
_p=types.ModuleType("vbench"); _p.__path__=[str(Au.RIV/"grille/src/voynich_bench")]; sys.modules["vbench"]=_p; GM=importlib.import_module("vbench.metrics")
def _res():
    """only extract_multiscale_residuals from residuals.py; the rest of that file loads corpora we do not have"""
    import ast; f=Au.RIV/"grille/src/voynich_bench/residuals.py"; T_=ast.parse(f.read_text(encoding="utf8")); n=[x for x in T_.body if isinstance(x,ast.FunctionDef) and x.name=="extract_multiscale_residuals"]; e=dict(np=np,Counter=Counter,defaultdict=defaultdict,Sequence=list,_mi_from_int_pairs=GM._mi_from_int_pairs,_edit_dist_is_1=GM._edit_dist_is_1); exec(compile(ast.Module(n,[]),str(f),"exec"),e); return e["extract_multiscale_residuals"]
RES=_res()
def ado(t,seed):
    P=[[[Au.plain(w) for w in l] for _,l in p["lines"]] for b in t for p in b["pages"]]; x=ME.from_words(P,GL.findall); o=ME.measure_all(x,n=30,seed=seed); W=[w for p in P for l in p for w in l]; o["signs per word"]=float(np.mean([len(GL.findall(w)) for w in W])); return {k:float(v) for k,v in o.items()}
def ling(t,seed):
    L=[[Au.plain(w) for w in l] for b in t for p in b["pages"] for _,l in p["lines"]]; W=[w for l in L for w in l]; o=GM.compute_all_metrics(W,L,seed=seed); r=RES(W,L,seed=seed); r.pop("wpl_CV"); return {k:float(v) for k,v in {**o,**r}.items()}
_old=Au.measures
def measures(t,r,learn,seed=0):
    import contextlib,io
    with np.errstate(all="ignore"): return {**_old(t,r,learn,seed),"adourish":ado(t,seed),"lingengyuan":ling(t,seed)}
Au.measures=measures; j1.R2=R3; j1.ProcessPoolExecutor=lambda *a,**k:PPE(CORES)
def cj(a):
    i,r=a; X=parse(Path(str({**SRC,**SSRC}[i]).format(r)).read_text(encoding="utf8")); J=halves(*ROUNDS[r])[1]; sh=lambda t:[(p["name"],ps,len(l)) for b in t for p in b["pages"] for ps,l in p["lines"]]; ok=all(sh(x)==sh(J) for x in X); pickle.dump(X,open(CA/f"{i}.{r}.pkl","wb")); return i,r,len(X),len({repr(x) for x in X}),ok
def det():
    import time; t0=time.time(); O=pickle.load(open(B3/"round2/judge2_main.pkl","rb")); O={k:v for k,v in O.items() if k[0] in RANKED+["REAL"]}
    with PPE(CORES) as p:
        for i,r,o in p.map(j2.job,[(i,r,False,None,True) for i in ["REAL"]+list(SRC)+SIDES for r in ROUNDS]):
            if i=="REAL": assert abs(np.mean([total_(x) for x in o["plain"]])-np.mean([total_(x) for x in O[i,r]["plain"]]))<1e-6,"judge changed"
            O[i,r]=o; print(i,r,"plain %.3f"%np.mean([total_(x) for x in o["plain"]]),round(time.time()-t0),flush=True)
    pickle.dump(O,open(R3/"judge2_main.pkl","wb"))
total_=j2.total
def report():
    s=(R2/"report2.py").read_text(encoding="utf8"); f=lambda a,b:(s.count(a)>0 or sys.exit("missing "+a)) and s.replace(a,b)
    s=f("from store import *; from detective","from judge3 import *; from detective"); s=f('"SachekDenis"); RS','"SachekDenis","adourish","lingengyuan"); RS')
    s=f('DR=pickle.load(open(R2/"judge2_rare.pkl","rb"))','DR={}'); s=f('open(R2/','open(R3/'); s=f("**L"[:0] or "# JUDGE 1a","# ROUND THREE. JUDGE 1a"); exec(compile(s,"report2 (round three)","exec"),{"__name__":"__main__"})
if __name__=="__main__":
    c=sys.argv[1]
    if c=="cache":
        with PPE(CORES) as p: [print(*o,flush=True) for o in p.map(cj,[(i,r) for i in list(SRC)+SIDES for r in ROUNDS])]
    else: dict(lists=j1.main,redraw=j1.redraw,copy=j1.copy,det=det,report=report)[c]()
