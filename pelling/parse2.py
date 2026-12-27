"""Fair yardsticks: if odd words were slips of ordinary ones, mended words should be common as often as ordinary words of that kind are."""
src=open("pelling/parse.py",encoding="utf8").read().split("# slip test 1")[0]; import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(src)
from scipy.stats import fisher_exact
sh=lambda L:(lambda L:f"{100*np.mean([w in known for w in L]):.0f}% of {len(L)}")(list(L))
q=[w for *_,w in W if re.match("q[^o]",w)]
print("ordinary qo- words that are common:",sh(w for *_,w in W if w.startswith("qo")),"| odd q- words, mended:",sh("qo"+w[1:] for w in q))
o=[w for *_,w in W if re.search("oi+[nr]",w)]; fix=lambda w:re.sub("oi(?=i*[nr])","ai",w)
print("ordinary ai(i)n/r words that are common:",sh(w for *_,w in W if re.search("ai+[nr]",w)),"| oi(i)n/r mended:",sh(map(fix,o)),"| mended, only those used 1-2 times:",sh(fix(w) for w in o if C[w]<=2))
for s in "AB":
    n={k:sum(bool(re.search(r"(?<!i)"+k+"$",w)) for p,_,w in W if st(p)==s) for k in("aiin","oiin","ain","oin")}; print("style",s,n,f"o for a: before iin {100*n['oiin']/(n['oiin']+n['aiin']):.1f}%, before in {100*n['oin']/(n['oin']+n['ain']):.1f}%, p {fisher_exact([[n['oiin'],n['aiin']],[n['oin'],n['ain']]])[1]:.2g}")
x=Counter(w for *_,w in W if w.endswith("oiin")); print("commonest:",x.most_common(8)); pre=lambda k:Counter((w[:-4][-1:] or "start") for *_,w in W if w.endswith(k)); a,b=pre("oiin"),pre("aiin"); print("sign before it, oiin",a.most_common(6),"| aiin",b.most_common(6))
pg=Counter(p for p,_,w in W if w.endswith("oiin")); print("pages with most:",pg.most_common(8))
