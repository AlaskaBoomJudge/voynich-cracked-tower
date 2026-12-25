from run import *
import time
LOG=os.path.join(os.path.dirname(os.path.abspath(__file__)),"practice.txt");
Z="data/raw/zl/ZL3b-n.txt"; f1=voy(Z,"1");f23=voy(Z,"23")
flat=lambda L:[x for l in L for s in l[2] for x in s if x]
s1,s23=flat(f1),flat(f23)
half=set(np.random.default_rng(3).permutation(sorted(set(s23)))[:len(set(s23))//2]); hA=[x for x in s23 if x in half];hB=[x for x in s23 if x not in half]
kw=dict(log=LOG)
def head(t): print(t);open(LOG,"a").write(t+"\n")
kw['K']=199
for i in(2,3,4): test(f"join-only fake 2+3 no {i}",plain(f"recut/texts/seam_ZL_23_{i}.txt"),**kw)
for i in(1,2,3,4): test(f"join-only fake 1 no {i}",plain(f"recut/texts/seam_ZL_1_{i}.txt"),**kw)
for i in(1,2): test(f"self-copying {i}",plain(f"recut/texts/selfcopy_{i}.txt"),**kw)
test("Naibbe cipher",plain("recut/texts/naibbe.txt"),**kw)
for n in("latin","german","italian","spanish"): test(n,plain(f"recut/texts/{n}_clean.txt"),**kw)
for n in("Brussels_3093-95","F065_book","F137_magic","Paris_fr.","Salamanca_2709","Vienna_2875","Vienna_4135","latin_egerton","latin_torrella"): test(n,plain(f"recut/texts3/{n}.txt"),**kw)
for n in("vergil_georgics","hymns"): test("verse "+n,plain(f"data/raw/latin_verse/{n}.txt"),**kw)
test("verse Macer",plain("data/raw/medieval_books/latin_macer_floridus.txt"),**kw)
