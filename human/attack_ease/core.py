"""Shared by the attack scripts: real sheets, rules with the paragraph-end flag kept, resampling by sheet."""
import sys; sys.path[:0]=["human/ease","interruptions","human","drawings"]
import rules as Q; from rules import *
META={}
for r in open("data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace"):
    m=re.match(r"^<(f\d+[rv]\d?)>\s*<!(.*?)>",r)
    if m: META[m[1]]=dict(re.findall(r"\$([A-Z])=(\w)",m[2]))
def sheet(p):
    m=META.get(p,{}); return (m["Q"],m["B"]) if "Q" in m and "B" in m else ("leaf",fold(p))
def boot(ps,f,n=1000,seed=1):
    """f(list of pages, repeats kept) -> number(s); redraws whole sheets"""
    G=defaultdict(list); [G[sheet(p)].append(p) for p in ps]; K=list(G); g=np.random.default_rng(seed)
    return np.array([f([p for k in g.integers(0,len(K),len(K)) for p in G[K[k]]]) for _ in range(n)])
ci=lambda v:np.nanpercentile(v,[2.5,97.5],axis=0)
