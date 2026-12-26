"""(a) the author's unmodified grille at its own length, own parser, own metrics, own tolerances; and the check of our text replacement"""
import sys; from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parent)); import rivals as RVL, numpy as np, json, re
from concurrent.futures import ProcessPoolExecutor as PPE; from collections import Counter
import importlib; GEN=importlib.import_module("voynich_bench.generators"); PA=importlib.import_module("voynich_bench.parser"); GM=RVL.GM
ZL=RVL.ROOT/"data/raw/zl/ZL3b-n.txt"
def one(s):
    w,l=GEN.gen_chained_markov_grille(seed=s); return s,GM.compute_all_metrics(w,l)
def same():
    """our edited program against the original, word for word"""
    pub=[RVL.published(x) for x in "AB"]; f=RVL.grille()[1]
    f2=f.replace("n_sections = 1","n_sections = 2")
    for k in("pw","cw","sw"): f2=f2.replace(f'[P["{k}"], P["{k}"]]',f'[np.array(x) for x in P["{k}2"]]')
    env=dict(RVL.G); exec(compile("from __future__ import annotations\n"+f2,"g2","exec"),env); r={}
    for n in (38982,3000):
        P=dict(pub[0],**{k+"2":[pub[0][k],pub[1][k]] for k in("pw","cw","sw")}); r[n]=[env["gen_chained_markov_grille"](n,s,P,[t%8 for t in range(n)],[8]*n)==GEN.gen_chained_markov_grille(n,s)[0] for s in (42,1,2,5000,5001)]
    # one section: original with only the section count changed, against ours
    src=(RVL.GR/"voynich_bench/generators.py").read_text(encoding="utf8"); a=src.index("def gen_chained_markov_grille("); z=src.index("ALL_GENERATORS",a); e3=dict(RVL.G,_chunk_lines=GEN._chunk_lines); exec(compile("from __future__ import annotations\n"+src[a:z].replace("n_sections = 2","n_sections = 1"),"g3","exec"),e3)
    P={k:np.array(v)/np.sum(v) if k in("pw","cw","sw") else v for k,v in pub[0].items()}; n=2000
    o=[np.mean([x==y for x,y in zip(RVL.G["gen_chained_markov_grille"](n,s,P,[t%8 for t in range(n)],[8]*n),e3["gen_chained_markov_grille"](n,s)[0])]) for s in range(5)]
    return r,o,{k:[round(float(sum(p[k])),4) for p in pub] for k in("pw","cw","sw","lex_lp","nov_lp")}
if __name__=="__main__":
    v=PA.parse_voynich_ivtff(ZL); print("ZL words",len(v["words"]),"lines",len(v["lines"])); tg=GM.compute_all_metrics(v["words"],v["lines"]); print({k:round(x,3) for k,x in tg.items()})
    print("same words as the original (two sections, 8-word lines):",same())
    with PPE(4) as p: X=list(p.map(one,[42]+list(range(1000,1200))))
    S=[GM.score_against_voynich(m,tg,GM.V2_TOLERANCES) for _,m in X]; print("seed 42:",S[0]["passed_count"],"z",round(S[0]["z_distance"],3)); c=[x["passed_count"] for x in S[1:]]; print("200 seeds: mean",np.mean(c),"sd",np.std(c),"perfect",np.mean(np.array(c)==14),Counter(c)); print("fails",{k:round(np.mean([not x["tests"][k]["passed"] for x in S[1:]]),3) for k in GM.V2_TOLERANCES})
