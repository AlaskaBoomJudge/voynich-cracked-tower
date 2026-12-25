"""Tables from results.json -> report.txt"""
from kit import *
D=json.load(open(B/"results.json",encoding="utf8")); TS={int(k):v for k,v in json.load(open(B/"tests.json",encoding="utf8")).items()}
RS=[r for r in ROUNDS if r in D["rounds"]]; Q=D["rounds"]
def pt(n,rs,k): return float(np.mean([Q[r][n]["points"][k] for r in rs]))
def tot(n,rs,kinds): return 100*float(np.mean([np.mean([pt(n,rs,k) for k in TS[i]]) for i in kinds]))
def ahead(a,b,rs,kinds,N=2000):
    """tests redrawn inside each kind: share of draws in which a beats b, and the 95% range of the gap"""
    g=np.random.default_rng(1); d=[np.array([pt(a,rs,k)-pt(b,rs,k) for k in TS[i]]) for i in kinds]; v=np.array([np.mean([x[g.integers(len(x),size=len(x))].mean() for x in d]) for _ in range(N)])*100
    return float((v>0).mean()),float(np.percentile(v,2.5)),float(np.percentile(v,97.5))
def rank(names,rs,kinds): return sorted(names,key=lambda n:-tot(n,rs,kinds))
if __name__=="__main__":
    from ring import C1,SIDE,CT,C2
    K7=range(1,8);K5=range(1,6); nt=sum(map(len,TS.values())); n5=sum(len(TS[i]) for i in K5); print(nt,"tests in 7 kinds;",n5,"in the first five")
    for lab,rs in [("ALL ROUNDS",RS),("STYLE A",[r for r in RS if r[0]=="A"]),("STYLE B",[r for r in RS if r[0]=="B"])]+[(r,[r]) for r in RS]:
        if not rs: continue
        print(f"\n## {lab}\n{'':46s}{'score':>6s}{'pass':>6s} |"+"".join(f"{KN[i][:11]:>12s}" for i in K7))
        R=rank(C1,rs,K7)
        for n in ["REAL other half"]+R+["-"]+SIDE+CT:
            if n=="-": print("   -- not ranked"); continue
            print(f"{n:46s}{tot(n,rs,K7):6.1f}{np.mean([Q[r][n]['npass'] for r in rs]):6.1f} |"+"".join(f"{np.mean([Q[r][n]['kinds'][str(i)] for r in rs]):12.0f}" for i in K7))
        if len(rs)>1:
            for a,b in zip(R,R[1:]): p,lo,hi=ahead(a,b,rs,K7); print(f"   {a} ahead of {b}: {100*p:.0f}% of redraws, gap {lo:+.1f} to {hi:+.1f}")
            for b in R[2:]: p,lo,hi=ahead(R[0],b,rs,K7); print(f"   leader ahead of {b}: {100*p:.0f}%, gap {lo:+.1f} to {hi:+.1f}")
        print("   five kinds only, finished texts and the rest:"); [print(f"   {n:43s}{tot(n,rs,K5):6.1f}"+" |"+"".join(f"{np.mean([Q[r][n]['kinds'][str(i)] for r in rs]):12.0f}" for i in K5)) for n in ["REAL other half"]+rank(C1+C2,rs,K5)]
    print("\n## COPYING (known words %, % of words in copied runs of 4+, longest run; the same two with one sign of slack)")
    for n in ["REAL judged pages"]+C1+SIDE+C2+CT:
        print(f"{n:46s}"+" | ".join(r+" %.0f %.1f %.0f  %.0f %.0f"%tuple(Q[r][n]["copied"])+("" if Q[r][n]["copied"][1]<=Q[r]["REAL judged pages"]["copied"][1]+2 else " OUT") for r in RS))
    print("\n## EVERY TEST, mean z (all texts of a round), by round; * = 2 or more off")
    for r in RS:
        print("\n#",r,"| Markelov settings:",D["settings"][r]["markelov"][2],"| echo, drift",D["settings"][r]["tune"]); N=["REAL other half"]+C1+CT+C2; print(f"{'':31s}{'book':>9s}{'error':>8s}"+"".join(f"{n[:10]:>11s}" for n in N))
        for i in K7:
            for k in TS[i]: print(f"{KN[i][:3]} {k:27s}{D['ruler'][r][k][0]:9.3f}{D['ruler'][r][k][1]:8.3f}"+"".join(f"{Q[r][n]['z'][k]:10.1f}{'*' if not abs(Q[r][n]['z'][k])<2 else ' '}" for n in N))
    w={k:np.mean([Q[r][n]["passed"][k] for r in RS for n in C1]) for i in K7 for k in TS[i]}; print("\nshare of class 1 texts that pass each test:",{k:round(float(v),2) for k,v in sorted(w.items(),key=lambda x:x[1])}); print("texts changed by the trip through the file:",D["not_same_after_file"])
    # ---------- added AFTER the A1 and B1 scores were seen
    print("\n## CHECKS ADDED LATER (after scores were seen; not part of the ranking)")
    def alt(lab,ts,rs=RS):
        f=lambda n:100*np.mean([np.mean([pt(n,rs,k) for k in v]) for v in ts.values() if v]); o=sorted(C1,key=lambda n:-f(n)); print(f"{lab:52s}"+"  ".join(f"{n.replace(' (our change)','')[:18]} {f(n):.0f}" for n in o))
    alt("as ranked",TS); [alt("without "+KN[i],{j:v for j,v in TS.items() if j!=i}) for i in K7]
    alt("without the tests that compare tables",{i:[k for k in v if k not in ONE] for i,v in TS.items()}); alt("every test counts the same, kinds ignored",{0:sum(TS.values(),[])})
    his={"h2","word length","length spread","glyph order","hapax share","near repeat ×","repeated pairs ×","same word above ×","junction, bits","line edges, bits","p,f at paragraph start","island stability"}
    alt("Markelov's own measures only (12), by kind",{i:[k for k in v if k in his] for i,v in TS.items()}); alt("the other measures only",{i:[k for k in v if k not in his] for i,v in TS.items()})
