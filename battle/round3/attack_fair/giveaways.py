"""(c) giveaways, counted: real judged pages, real other half, our texts (40), and the authors' own set-up (no adapter of ours)"""
from fair import *; import line_own as LW, loader as LO, importlib; GEN=importlib.import_module("voynich_bench.generators"); PA=importlib.import_module("voynich_bench.parser")
gl=lambda w:tuple(LO.glyphs(w))
def rows_judges(t): return [(ps,[gl(re.sub(r"[{}']|@\d+;","","".join(w)) or "o") for w in l]) for b in t for p in b["pages"] for ps,l in p["lines"]]
def pairs(R): return Counter(p for _,l in R for w in l for p in zip(w,w[1:]))
def cnt(R,known):
    W=[w for _,l in R for w in l]; n=len(W); top=[w for ps,l in R if ps for w in l[1:]]; st=[l[0] for ps,l in R if not ps]; bod=[l for ps,l in R if not ps]; c=Counter(W); K=("p","f","cph","cfh")
    nb=sum(any(j2.one(W[i],W[i-d]) for d in range(1,11) if i>=d) for i in range(n)); f=lambda x,y:100*x/max(1,y); s=["".join(w) for w in W]
    return {"top-line words (not first) that START with p or f %":f(sum(w[0] in("p","f") for w in top),len(top)),"top-line words with p or f anywhere %":f(sum(any(g in K for g in w) for w in top),len(top)),"line starts with y, d or s put before q, ch-words' own y/d/s or a tall sign %":f(sum(len(w)>1 and w[0] in "yds" and w[1] in("q","y","d","s") for w in st),len(st)),"words holding a sign pair never seen in the known text %":f(sum(any(p not in known for p in zip(w,w[1:])) for w in W),n),"words one sign off from one of the ten before %":f(nb,n),"ending aiin %":f(sum(x.endswith("aiin") for x in s),n),"other word ending in n, not after i %":f(sum(x[-1]=="n" and x[-2:-1]!="i" for x in s),n),"words starting with k or t %":f(sum(x[0] in "kt" for x in s),n),"vowel strings oo, aa, ao, ay, oy, oe, eeee, aiiii %":f(sum(bool(re.search("oo|aa|ao|ay|oy|oe|eeee|iiii|ae|ea",x)) for x in s),n),"words with lk or lch, lsh %":f(sum(bool(re.search("lk|lch|lsh",x)) for x in s),n)}
def show(name,L): print(f"{name:46s}"+" ".join(f"{np.mean([x[k] for x in L]):7.1f}" for k in L[0]))
if __name__=="__main__":
    first=1
    for r in ("A1","A2","B1","B2"):
        L,J,_,_=hv(r); kn=set(pairs(rows_judges(L))); 
        if first: [print(chr(97+i),k) for i,k in enumerate(cnt(rows_judges(J),kn))]; first=0
        print("\n",r); kj=set(pairs(rows_judges(J))); show("real judged pages",[cnt(rows_judges(J),kn)]); show("real other half (known = judged)",[cnt(rows_judges(L),kj)])
        for i in("line","line1","line3","line4","line2_pub","grille","grille_pub","kestrel"): show(i,[cnt(rows_judges(t),kn) for t in store.get(i,r)[:20]])
    # author's own set-up: line maker, his loader, his halves, his setting
    P=LW.allpages(); X=LW.side(P,LW.EXPLORE,"B"); C=LW.side(P,LW.CHECK,"B"); S=json.load(open(RV.LM/"results/line2_fit_B.json"))["best"]["setting"]; Lr=RV.line_make2.learn(X); f=lambda pg:[(l.starts_paragraph,[gl(w) for w in l.words]) for p in pg for l in p.lines if l.kind[0]=="P" and l.words]; kn=set(pairs(f(X))); sh=[[(s,len(ws)) for s,ws in pg] for pg in RV.line_make.page_rows(C)]
    print("\n line maker v2 as its author runs it, second half of style B"); show("real",[cnt(f(C),kn)])
    def mk(S_): return [cnt([(s,[gl(w) for w in l]) for pg,q in zip(sh,RV.line_make2.make(S_,Lr,sh,seed=95000+k)) for (s,_),l in zip(pg,q)],kn) for k in range(5)]
    show("made, his setting",mk(S)); show("made, no built words (p_chain 0)",mk({**S,"p_chain":0})); show("made, no changed copies (p_above, p_recent 0)",mk({**S,"p_above":0,"p_recent":0})); show("made, no split words",mk({**S,"p_split":0})); show("made, all three off",mk({**S,"p_split":0,"p_chain":0,"p_above":0,"p_recent":0}))
    v=PA.parse_voynich_ivtff(LW.ZL); g=lambda L_:[(False,[gl(w) for w in l]) for l in L_]; h=len(v["lines"])//2; kn=set(pairs(g(v["lines"][::2])))
    print("\n grille as its author runs it, whole book"); show("real (known = every other line)",[cnt(g(v["lines"][1::2]),kn)]); kn=set(pairs(g(v["lines"]))); show("made, unedited program",[cnt(g(GEN.gen_chained_markov_grille(seed=s)[1]),kn) for s in range(5)])
    V=set(v["words"]); D=[GEN.gen_chained_markov_grille(seed=s)[0] for s in range(5)]; print("running words of the unedited grille that are words anywhere in the book: %.0f%%; its ten commonest:"%(100*np.mean([w in V for d in D for w in d])),[Counter(d).most_common(10) for d in D[:2]],"book:",Counter(v["words"]).most_common(10))
