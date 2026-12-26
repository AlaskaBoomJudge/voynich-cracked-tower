"""Exploring: p is almost never followed by e. Is p a dressed t/k if e after it was written ch? Same rewriting for every sign compared."""
import sys; sys.path.insert(0,"twins/text")
from costume import *
def rw(T,how):
    def f(w):
        if how=="none": return w
        if how=="e->ch": return re.sub(r"([12])e+",r"\1C",w)
        return re.sub(r"([12])(?:e+|[CS]e*)",r"\1C",w)
    return [p[:5]+([([f(w) for w in l[0]],l[1],l[2]) for l in p[5]],) for p in T]
def go(a):
    t,part,A,B,how=a; rng=np.random.default_rng(zlib.crc32(repr(a).encode())); M=mark(text(t),A,B,part)
    if how=="drop e": M=[p[:5]+([([w for w in l[0] if not re.search("[12]e",w)],l[1],l[2]) for l in p[5]],) for p in M]; M=[p[:5]+([l for l in p[5] if l[0]],) for p in M]
    else: M=rw(M,how)
    U=Uses(M,"2","1",(3000,1000),rng); return a,float(score(U,skip=range(11),page=False)["S"]),int(U.y.sum())
if __name__=="__main__":
    c=counts(text("ZL")); V=[x for x in c if x.isalpha() and c[x]>=850 and x not in "inp"]+["kt"]
    j=[(t,"rest",A,B,h) for t in("ZL","IT") for h in("none","drop e","e->ch","e,ch,sh,che->ch") for A,Bs in(("p",V),("t",["t","k"]),("k",["k","t"])) for B in Bs]
    with Pool(3) as p: R=p.map(go,j)
    for t in("ZL","IT"):
        for h in("none","drop e","e->ch","e,ch,sh,che->ch"): print(t,h,"p:",sorted([(round(s,1),a[3]) for a,s,n in R if a[0]==t and a[4]==h and a[2]=="p"])[:9],"| yard:",[(a[2]+" top v "+a[3],round(s,1)) for a,s,n in R if a[0]==t and a[4]==h and a[2]!="p"])
