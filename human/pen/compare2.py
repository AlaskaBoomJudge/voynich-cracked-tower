"""Added after compare.py showed impossible angles on pages whose strokes hardly vary in width. Angles as directions (they wrap at 180), pages weighted by how clear the thick-thin pattern is, and a check of what size of difference could be noticed."""
import json,re,numpy as np; from collections import defaultdict,Counter
R=json.load(open("human/pen/pages.json")); I={}
for r in open("data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace"):
    m=re.match(r"^<(f\d+[rv]\d?)>\s*<!(.*?)>",r)
    if m: I[m[1]]=dict(re.findall(r"\$([A-Z])=(\w)",m[2]))
g=np.random.default_rng(1); ok=lambda p:R[p] and p in I and R[p]["n"]>=4000 and I[p].get("H") in tuple("12345")
S=lambda p:I[p]["Q"]+I[p].get("B","?"); gap=lambda a,b:(a-b+90)%180-90
def mean(v): z=np.exp(2j*np.radians(v)).mean(); return np.degrees(np.angle(z))/2
for lim in (1.0,1.25,1.4):
    P=[p for p in R if ok(p) and R[p]["contrast"]>=lim]; A={p:R[p]["angle"] for p in P}; H={p:I[p]["H"] for p in P}
    h=np.array([R[p]["half"] for p in P if None not in R[p]["half"]]); d=gap(h[:,0],h[:,1]); off=gap(h[:,0],mean(h[:,0])),gap(h[:,1],mean(h[:,1]))
    print(f"\n=== thick/thin at least {lim}: {len(P)} pages. Halves: typical gap {np.median(abs(d)):.1f}, correlation {np.corrcoef(*off)[0,1]:.2f}, top minus bottom {mean(d):+.1f}")
    def boot(q,f):
        s=defaultdict(list); [s[S(p)].append(p) for p in q]; k=list(s.values()); return np.array([f(sum((k[i] for i in g.integers(0,len(k),len(k))),[])) for _ in range(2000)]),len(k)
    B={}
    for x,k in (("1","H"),("1",None),("2","H"),("2","B"),("2",None),("3","S"),("3",None),("5",None)):
        q=[p for p in P if H[p]==x and (k is None or I[p].get("I")==k)]
        if len(q)<3: continue
        f=lambda q:mean([A[p] for p in q]); v,n=boot(q,f); B[x,k]=(f(q),v); c=[R[p]["contrast"] for p in q]; print(f"  label {x} {dict(H='plants',B='bathing',S='stars').get(k,'all'):8s} {f(q):5.1f} [{np.percentile(v,2.5):.1f}, {np.percentile(v,97.5):.1f}]  spread {np.std(gap(np.array([A[p] for p in q]),f(q))):4.1f}  thick/thin {np.median(c):.2f}  {len(q)} pages {n} sheets")
    for a,b in ((("1","H"),("2","H")),(("2","H"),("2","B")),(("2","B"),("3","S")),(("1",None),("2",None)),(("2",None),("3",None)),(("1",None),("3",None))):
        if a in B and b in B: v=B[a][1]-B[b][1]; print(f"  {a} minus {b}: {B[a][0]-B[b][0]:+.1f} [{np.percentile(v,2.5):+.1f}, {np.percentile(v,97.5):+.1f}]")
    fr=[(p,p[:-1]+"v") for p in P if p.endswith("r") and p[:-1]+"v" in A]; d=gap(np.array([A[a] for a,_ in fr]),np.array([A[b] for _,b in fr])); r=[gap(A[a],A[b]) for a in P for b in P if a<b and H[a]==H[b] and S(a)!=S(b)]
    print(f"  two sides of one leaf differ by {np.median(abs(d)):.1f}; two pages of the same label, other sheets {np.median(np.abs(r)):.1f}")
print("\nleaning left, clear pattern:",[(p,round(R[p]['angle'])) for p in R if ok(p) and R[p]['angle']<0 and R[p]['contrast']>=1.25],"| unclear pages (<1.25):",Counter(I[p]['H'] for p in R if ok(p) and R[p]['contrast']<1.25))
