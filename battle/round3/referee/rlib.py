"""Referee: rivals.py with ONE line put right (the author's 'at least 3' rules stay 'at least 3'), changed in memory only."""
import sys; from pathlib import Path
sys.dont_write_bytecode=True; A=Path(__file__).resolve().parent; sys.path.insert(0,str(A.parent))
import rivals as RV
s=(A.parent/"rivals.py").read_text(encoding="utf8"); f=s[s.index("def fit_g("):s.index("def fj(")]
def rep(a,b):
    global f; assert f.count(a)==1,a; f=f.replace(a,b)
rep('tol={k:(v if v[0]=="abs" else ("abs",1.0)) for k,v in GM.V2_TOLERANCES.items()}','tol=dict(GM.V2_TOLERANCES)')
rep('return m,"grille",dict(','return m,"grille",dict(top=[{**base,**x[1]} for x in sorted(T,key=lambda x:x[0])[:10]],')
exec(compile(f.replace("def fit_g(","def fit_fixed("),"fixed","exec"),RV.__dict__)
def fit(m): return RV.fit_fixed(m)
def words(m):
    pg=RV.read(RV.B/f"give/{m}.learn.txt"); L=[[RV.re.sub("[^a-z]","",RV.dec(w)) or "o" for w in l.words] for p in pg for l in p.lines]; return pg,L
def dist(m,P,seeds,tol):
    """author's distance to the learning pages, one value and its parts per seed"""
    pg,L=words(m); me=lambda X:RV.GM.compute_all_metrics([w for l in X for w in l],X); tg=me(L)
    return [RV.GM.score_against_voynich(me([l for p in RV.run_g(P,pg,s) for l in p]),tg,tol) for s in seeds],tg
