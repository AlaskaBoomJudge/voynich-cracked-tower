"""(1) how strong a word habit would the test have seen? (2) how many reading errors turn two letters into 'twins'? (3) how often do three readings disagree?"""
from own import *
from lib import text
import difflib
def wh(u,E,sd,r):
    d=r.normal(0,sd,u.fr.max()+1)[u.fr]; return (r.random(u.n)<sg(E+d)).astype(float)
if __name__=="__main__":
    print("1. word habit of known strength put on the real places (log-odds spread per frame): S, R")
    for a,b in PAIRS[:5]:
        u=U(text("ZL"),a,b); q=S0(u,full=True); print(nm(a,b),"real",f"S {q['S']:.2f} R {q['R']:.2f}",end=" ")
        for sd in(0,.25,.5,1,2,4):
            v=[S0(u,wh(u,q["E"],sd,np.random.default_rng(i))) for i in range(4)]; print(f"| {sd}: {np.mean([x['S'] for x in v]):.1f} ({min(x['S'] for x in v):.1f}..{max(x['S'] for x in v):.1f}) R {np.mean([x['R'] for x in v]):.2f}",end=" ")
        print(flush=True)
    print("\n2. real different letters, part of the labels misread at random")
    for t,a,b in(("latin","e","i"),("latin","m","n"),("latin","r","s"),("bacon","e","i")):
        u=U(text(t),a,b); print(t,a+b,end=" ")
        for r in(0,.02,.05,.1,.2,.3,.4,.45,.5):
            g=np.random.default_rng(1); k=g.random(u.n)<2*r; y=np.where(k,g.random(u.n)<u.y.mean(),u.y).astype(float); q=S0(u,y); print(f"| {100*r:.0f}% wrong: S {q['S']:.0f} left {q['left']:.0f} R {q['R']:.2f}",end=" ")
        print(flush=True)
    # one-sided: the mark (b) is missed or added
    print("one-sided: b read as a")
    for t,a,b in(("latin","e","i"),("latin","r","s")):
        u=U(text(t),a,b); print(t,a+b,end=" ")
        for r in(0,.1,.3,.5,.7): g=np.random.default_rng(1); y=np.where(g.random(u.n)<r,0,u.y).astype(float); q=S0(u,y); print(f"| {100*r:.0f}%: S {q['S']:.0f} left {q['left']:.0f} R {q['R']:.2f}",end=" ")
        print(flush=True)
    print("\n3. readings against each other: lines with the same id, words lined up, only the pair's own shape differs")
    def rd(f):
        o={}
        for l in open(f,encoding="utf8",errors="replace"):
            m=re.match(r"<(f[^>,]*?),[@+*=&~/!]*(\w*)[^>]*>\s*(.*)",l)
            if m: x=re.sub(r"<->",".",m[3]); x=re.sub(r"<[^>]*>","",x); x=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",x); x=re.sub(r"@\d+;","?",x); o[m[1]]=[join(re.sub(r"[{}']","",w)) for w in re.split(r"[.,\s]+",x) if w]
        return o
    Z,I,F=rd("data/raw/zl/ZL3b-n.txt"),rd("replication/IT2a-n.txt"),rd("replication/RF1b-er.txt")
    for nA,A,nB,B in(("ZL",Z,"IT",I),("ZL",Z,"RF",F),("IT",I,"RF",F)):
        X=[Counter() for _ in PAIRS]; ex=0;tot=0
        for k in A.keys()&B.keys():
            s=difflib.SequenceMatcher(None,A[k],B[k],False)
            for op,i,j,h,l in s.get_opcodes():
                if j-i!=l-h: continue
                for x,y in zip(A[k][i:j],B[k][h:l]):
                    tot+=1; ex+=x==y
                    if len(x)!=len(y): continue
                    for c,(a,b) in zip(X,PAIRS):
                        for p,q in zip(x,y):
                            if p in(a,b) and q in(a,b): c[p+q]+=1
        print(nA,nB,"words",tot,f"same {100*ex/tot:.1f}%",{nm(a,b):f"{c[a+b]+c[b+a]} of {sum(c.values())} = {100*(c[a+b]+c[b+a])/max(1,sum(c.values())):.2f}%, {b} kept {100*c[b+b]/max(1,c[b+b]+c[b+a]):.0f}%" for c,(a,b) in zip(X,PAIRS)})
    # places in ZL where the writer of the file gave two readings
    raw=open("data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace").read(); alt=Counter()
    for m in re.finditer(r"\[([^\]\[]*)\]",raw):
        v=[join(z) for z in m[1].split(":")]
        for a,b in PAIRS:
            if any(x.replace(b,a)==y.replace(b,a) and x!=y for i,x in enumerate(v) for y in v[:i]): alt[nm(a,b)]+=1
    print("ZL gives both readings:",dict(alt))
