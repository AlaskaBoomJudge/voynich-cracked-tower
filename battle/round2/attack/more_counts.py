"""Plain p by number of words, and the habits on other pages of the book (own reader of the raw ZL file)."""
import re,sys; from recount import *
P=lambda w:"p" in cut(w); 
def lastp(t): Z=[l for p in t for s,l in p if not s and len(l)>1]; return sum(P(l[-1]) for l in Z),len(Z)
print("last words with a plain p (benched p not counted) below the top line: words / lines, %")
b={r:lastp(read(G/f"{SWAP[r]}.learn.txt")[0]) for r in RS}; print("  book        ",{r:f"{a}/{n} = {100*a/n:.1f}" for r,(a,n) in b.items()})
from math import comb
for i in R11+("skribe_noslot","skribe_refit","e3_pub","syll_pub"):
    o=[]
    for r in RS:
        X=[lastp(t) for t in read(file(i,r))]; v=[100*a/n for a,n in X]; o.append(f"{r} {np.mean(v):.1f} ({100*np.mean([a<=b[r][0] for a,n in X]):.0f}% of texts as low as the book)")
    print(f"  {i:13s}"," ".join(o))
raw=(R2.parents[1]/"data/raw/zl/ZL3b-n.txt").read_text(encoding="utf8").splitlines(); used={x.split()[1] for r in RS for x in (G/f"{r}.layout.txt").read_text(encoding="utf8").splitlines() if x.startswith("@page")}; pg=defaultdict(list); meta={}
for x in raw:
    q=re.match(r"<(f\w+)>\s+<!(.*)>",x)
    if q: meta[q[1]]=dict(re.findall(r"\$(\w)=(\w)",q[2])); continue
    q=re.match(r"<(f\w+)\.\w+,.P\w*>\s+(.*)",x)
    if not q: continue
    t=re.sub(r"<!.*?>","",q[2]); ps="<%>" in t; t=t.replace("<->",".").replace("<~>","."); t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); w=[y for y in re.split(r"[.,\s]+",t) if y and "?" not in y and cut(y)]
    if w: pg[q[1]].append((ps,w))
gr=defaultdict(list)
for p,l in pg.items():
    m=meta.get(p,{}); k="in the battle" if p in used else f"scribe {m.get('H','?')}, section {m.get('I','?')}"; gr[k+(", style "+m.get("L","?"))].append(l)
print("\nHabits on all other pages of running text (only groups with 25 or more paragraphs)\ngroup | paragraphs | first word ratio | after a leading p t k f is taken off | 2nd word sh %, inner % | 2nd word t %, inner % | last word plain p %, inner plain p %")
for k,t in sorted(gr.items()):
    n=sum(s for p in t for s,l in p)
    if n<25: continue
    c=count(t); a,m=lastp(t); mid=[w for p in t for s,l in p if not s for w in l[1:-1]]; print(f"{k:38s} {n:4d} | {c['first word of a paragraph / inner words, length in signs']:.2f} | {c['same, after taking off a leading p t k f']:.2f} | {c['second words starting sh, %']:.0f}, {c['inner words starting sh, %']:.0f} | {c['second words with t, %']:.0f}, {c['inner words with t, %']:.0f} | {100*a/m:.1f}, {100*np.mean([P(w) for w in mid]):.1f} | two apart {c['words two apart alike, % above same page']:.0f}%")
