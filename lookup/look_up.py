"""Does the writer look up? Written before running, 2026-12-23.
Where drawings cut two text lines in a row, the pieces to the right of the drawing form a second small column.
Count how often a piece opens with the same sign as the piece above it, against the same page's pieces dealt again.
  Position 'margin'  : first sign of the line, same pairs of lines (positive control)
  Position 'after'   : first sign after the first drawing (the test)
  Position 'after2'  : second word after the drawing; 'before': last word before it (dummies)
AVOIDS if found/expected <= 0.75 with one-sided p < .05 in both ZL and IT.
DOES NOT if the test finds avoidance planted at the margin's own strength in >= 80% of tries, and the result is above 0.75.
Anything else: undecided. ch and sh count as one sign each. Lines that open a paragraph are left out."""
import re, os, random, collections
H=os.path.dirname(os.path.abspath(__file__)); R=random.Random(7); N=4000
def load(p):
    out=[]; hand={}
    for l in open(os.path.join(H,p),encoding="latin-1"):
        m=re.match(r"<(f\w+)>\s*<!(.*?)>",l)
        if m: hand[m[1]]=dict(re.findall(r"\$(\w)=(\w)",m[2])); continue
        m=re.match(r"<(f\w+)\.(\d+)\w*,(.)P\w>\s+(.*)",l)
        if not m: continue
        t=m[4]; new="<%>" in t; t=t.replace("<->","|"); t=re.sub(r"<.*?>","",t); t=re.sub(r"\[(.*?):.*?\]",r"\1",t); t=re.sub(r"@\d+;","*",t); t=re.sub(r"[{}']","",t)
        out.append((m[1],int(m[2]),new,[[w for w in re.split(r"[.,\s]+",s) if w] for s in t.split("|")],hand.get(m[1],{}).get("L","?")))
    return out
def first(w):
    if not w or w[0] in "*?": return None
    return w[:2] if w[:2] in("ch","sh") else w[0]
def pos(L,k):
    s=L[3]
    if k=="margin": return first(s[0][0]) if s[0] else None
    if len(s)<2: return None
    if k=="after": return first(s[1][0]) if s[1] else None
    if k=="after2": return first(s[1][1]) if len(s[1])>1 else None
    if k=="before": return first(s[0][-1]) if len(s[0])>1 else None
def pairs(D,k,need):
    """page -> (values, index pairs) ; pairs are neighbouring lines, both cut by a drawing if need"""
    P=collections.OrderedDict()
    for i,a in enumerate(D): P.setdefault(a[0],[]).append(a)
    out=[]
    for pg,Ls in P.items():
        ok=[(pos(a,k) if not a[2] and (not need or len(a[3])>1 and a[3][0]) else None) for a in Ls]
        idx={}; v=[]
        for i,x in enumerate(ok):
            if x: idx[i]=len(v); v.append(x)
        pr=[(idx[i],idx[i+1]) for i in range(len(Ls)-1) if i in idx and i+1 in idx and Ls[i+1][1]==Ls[i][1]+1]
        if pr: out.append((v,pr))
    return out
same=lambda B,V=None: sum(v[a]==v[b] for (v0,pr),v in zip(B,V or [b[0] for b in B]) for a,b in pr)
def deal(B):
    r=[]
    for v,_ in B: w=v[:]; R.shuffle(w); r.append(w)
    return r
def test(B,n=N):
    o=same(B); d=[same(B,deal(B)) for _ in range(n)]; e=sum(d)/n
    return o,e,(1+sum(x<=o for x in d))/(n+1),(1+sum(x>=o for x in d))/(n+1),d
def plant(B,keep):
    """dealt text in which a same-sign pair survives only with the given chance (swap sampler)"""
    V=deal(B)
    for (v0,pr),v in zip(B,V):
        nb=collections.defaultdict(list)
        for a,b in pr: nb[a].append(b); nb[b].append(a)
        c=lambda: sum(v[a]==v[b] for a,b in pr)
        cur=c()
        for _ in range(30*len(v)):
            i,j=R.randrange(len(v)),R.randrange(len(v)); v[i],v[j]=v[j],v[i]; new=c()
            if new>cur and R.random()>keep**(new-cur): v[i],v[j]=v[j],v[i]
            else: cur=new
    return V
if __name__=="__main__":
    for name,p in (("ZL","../data/raw/zl/ZL3b-n.txt"),("IT","../replication/IT2a-n.txt")):
        D=load(p); print("==",name)
        for lab,need,sel in (("all lines",False,None),("lines cut by a drawing",True,None),("  language A",True,"A"),("  language B",True,"B")):
            E=[a for a in D if sel in(None,a[4])]
            for k in (("margin",) if not need else ("margin","after","after2","before")):
                B=pairs(E,k,need); n=sum(len(p) for _,p in B)
                if n<30: continue
                o,e,lo,hi,d=test(B); print(f"{lab:24s}{k:8s} pairs {n:5d}  same {o:4d}  expected {e:6.1f}  ratio {o/e:.2f}  p(fewer) {lo:.4f}  p(more) {hi:.4f}",flush=True)
        B=pairs(D,"after",True); M=pairs(D,"margin",True); mo,me,*_=test(M,1000); o,e,_,_,d=test(B,2000); crit=sorted(d)[int(.05*len(d))-1]
        for keep in (.15,.3,.45,.6,.75):
            c=[same(B,plant(B,keep)) for _ in range(150)]; print(f"planted in 'after': ratio {sum(c)/len(c)/e:.2f}  found in {sum(x<=crit and x<=.75*e for x in c)/len(c):.0%} of tries",flush=True)
        print(f"margin's own ratio in these lines: {mo/me:.2f}")
