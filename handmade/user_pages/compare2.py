"""Small-word habits: how much of a page its commonest words fill, how short they are, repeated word pairs."""
import sys; from compare import *
def g(L):
    W=[w for l in L for w in l]; c=collections.Counter(W); r=[w for w,k in c.items() if k>1]; o=[w for w,k in c.items() if k==1]; rng=random.Random(4); n=len(W)
    p=lambda V:sum(k-1 for k in collections.Counter(zip(V,V[1:])).values())
    return dict(top5=sum(k for _,k in c.most_common(5))/n,short=st.mean(map(len,o))-st.mean(map(len,r)) if r and o else 0,pairs=p(W),pairs_exp=st.mean(p(rng.sample(W,n)) for _ in range(300)))
def show2(n,U):
    F=[g(L) for L in U]; print(f"{n:28s} ({len(F):3d}) "+"  ".join(f"{k} {st.median(x[k] for x in F):.2f}"+(f" [{sorted(x[k] for x in F)[len(F)//10]:.2f},{sorted(x[k] for x in F)[-1-len(F)//10]:.2f}]" if len(F)>1 else "") for k in F[0]))
S=sys.argv[1]; X=[("OTHER page, capitals",rd("other_page_capitals.txt")),("user page 1",rd("page1_symbols.txt")),("user page 2",rd("page2_latin.txt"))]
print("\n--- added pages"); show(*[X[0][0],[X[0][1]]])
for n,L in X: show2(n,[L])
for f in sorted(os.listdir(S)):
    L=[[c for c in map(hm.cl,l.split()) if c] for l in open(os.path.join(S,f),encoding="utf-8") if not l.startswith("#")]; show2(f[:-4],[L])
show2("study volunteers",[p for L in hm.hand().values() for p in cut([[w for w,_ in r if w] for _,r in L],108)][::3])
for h in "123": show2(f"Voynich scribe {h}",cut([l for l in vlines("data/raw/zl/ZL3b-n.txt",h) if l],108)[::3])
for n,p in (("Pliny","data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess"),("Italian","data__voynich-units__italian__26166.txt"),("German","lm_german.txt")):
    w=controls.words(p)[:9000]; show2(n,cut([w[i:i+6] for i in range(0,len(w),6)],108)[::3])
o=[hm.cl(w) for l in open(os.path.join(S,"anonymous_05_handwritten.txt"),encoding="utf-8") if not l.startswith("#") for w in l.split()]; m=[w for l in X[0][1] for w in l]; import difflib
print("reading differs from his file:",[(m[a:b],o[c:d]) for t,a,b,c,d in difflib.SequenceMatcher(None,m,[x for x in o if x]).get_opcodes() if t!="equal"])
