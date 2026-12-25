"""do whole common words avoid the last place, compared only with the 3 places before it? Voynich v German recipe books"""
import collections
from base import *
def run(nm,rows,top=30):
    rows=[l for l in rows if len(l)>=6]; C=collections.Counter(w for l in rows for w in l[-4:] if w); out=[]
    for w,c in C.most_common(top):
        o=sum(l[-1]==w for l in rows); e=c/4; out.append((w,o,e,(o-e)/(c*3/16)**.5))
    lo=[x for x in out if x[3]<-3]; hi=[x for x in out if x[3]>3]
    print(f"{nm:18s} lines {len(rows)} mean z2 {sum(x[3]**2 for x in out)/len(out):.1f} avoid {len(lo)} seek {len(hi)}; tokens of avoiders at end {sum(x[1] for x in lo)}/{sum(x[2] for x in lo):.0f}: "+", ".join(f"{w} {o}/{e:.0f}" for w,o,e,z in sorted(lo,key=lambda x:x[3])[:7]))
for n in VF:
    for h in "123": run(f"{n} hand {h}",[flat(l) for l in paras(n,H=h)])
for m,v in corema(True).items():
    if len(v)>600: run("recipes "+m,[l for _,l in v])
for k,v in gens().items(): run(k,v[:1300])
for n in VF:
    r=[flat(l) for l in paras(n,L="B")]; e=[l[-1] for l in r if len(l)>2 and l[-1]]; m=[w for l in r for w in l[1:-1] if w]
    f=lambda W:round(100*sum(bool(re.search(r"ai+n$",w)) for w in W)/len(W),1); print(n,"B -ai(i)n inner, end",f(m),f(e))
