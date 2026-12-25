from jbase import *
sys.path.insert(0,os.path.join(os.path.dirname(OUTD),"att_power"))
from hcap import sj,spellm,CH,EG,SP
for n,f in(("Chirino",CH),("Egerton",EG),("Spanish",SP)):
    s=sj(spellm(f()),.1); c=collections.Counter(w for _,x in s for w in x); print(n,"tokens that are only tag debris:",sum(v for w,v in c.items() if w in("~0","~1","~2","0","1","2")),"of",sum(c.values()),[(w,c[w],sorted(c.values(),reverse=True).index(c[w])+1) for w in("~0","0")])
