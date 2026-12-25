"""their bracket test on brackets planted in Voynich words (they practised in Latin only), and ordinary books at the size of scribe 1 (they used 2+3 only)"""
import sys;sys.path.insert(0,"../program")
import importlib.util as u
from run import *
sp=u.spec_from_file_location("pp","../program/practice.py");pp=u.module_from_spec(sp);sp.loader.exec_module(pp)
f1=pp.f1;w=pp.flat(f1);np.random.default_rng(1).shuffle(w)
test("Voynich words, brackets 5%, frame 1",pp.nest(f1,w),39,top=1)
test("Voynich words, brackets 5%, 10% lost",pp.nest(f1,w,lost=.1),39,top=1)
for n in("german_clean","italian_clean","spanish_clean"): test(n+" frame 1",pp.pour(f1,pp.flat(plain(f"recut/texts/{n}.txt"))),39,top=1)
for n in("F065_book","F137_magic","Paris_fr.","Vienna_2875","latin_torrella"): test(n+" frame 1",pp.pour(f1,pp.flat(plain(f"recut/texts3/{n}.txt"))),39,top=1)
