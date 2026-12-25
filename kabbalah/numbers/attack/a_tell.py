"""Attack on part 3: does the test know numbers up to 9999 at all, above all in Voynich-like digits? And does the verdict lean on Voynich imitations in the training set?"""
import sys,re; sys.path[:0]=["kabbalah/numbers","pixels","numerals"]
from tell import *; from gem import notation; from a_shape import homo
if __name__=="__main__":
    R=[]
    for l in open("kabbalah/numbers/tell.txt",encoding="utf8"):
        m=re.match(r"(.{28})(num|not|\?  ) *(\d) +(.*?)  parsed",l)
        if m: R.append((m[1].strip(),m[2].strip(),[float(x) for x in m[4].split()]))
    ix=[1,4,5,6]; T=[r for r in R if r[1]!="?"]; W=[r for r in R if r[1]=="?"]; C={}
    for lab,S in(("all",T),("no Voynich imitations",[r for r in T if not re.search("Voynich|Self|Naibbe",r[0])])):
        y=np.array([r[1]=="num" for r in S]); C[lab]=[cut(np.array([r[2][i] for r in S]),y) for i in ix]; print(lab,"cuts",[(M[i],round(c,2),s) for i,(c,s) in zip(ix,C[lab])],{r[0]:sum(s*r[2][i]>=s*c for i,(c,s) in zip(ix,C[lab])) for r in W})
    v={h:[w for _,L in P for l in L for w in l] for h,P in voy().items()}; J=[]; u=lambda n,s:[int(x) for x in np.random.default_rng(s).integers(1,10000,n)]
    for s in(1,2,3):
        for k,f in(("Hebrew",heb),("Greek",grk),("Roman",roman),("Voynich digits",notation(v[str(s)])[1])): J+=[(f"natural to 9999, {k} {s}","num",0,[f(x) for x in nat(10500,20+s)]),(f"uniform to 9999, {k} {s}","num",0,[f(x) for x in u(10500,s)])]
        J.append((f"3 spellings, Voynich digits {s}","num",0,homo(v[str(s)],3,10500,s)))
    with Pool(2) as p:
        for r in p.imap(meas,J,chunksize=1): c=C["all"]; print(f"{r[0]:<36}"+" ".join(f"{r[3][i]:7.2f}" for i in ix)+f"  votes for numbers {sum(s*r[3][i]>=s*t for i,(t,s) in zip(ix,c))} of 4, parsed {r[4]:.2f} {r[5]}",flush=True)
