import json,re,numpy as np; from collections import defaultdict,Counter
R=json.load(open("human/pen/pages.json")); I={}
for r in open("data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace"):
    m=re.match(r"^<(f\d+[rv]\d?)>\s*<!(.*?)>",r)
    if m: I[m[1]]=dict(re.findall(r"\$([A-Z])=(\w)",m[2]))
print("header example",I["f1r"]); g=np.random.default_rng(1)
P=[p for p in R if R[p] and p in I and R[p]["n"]>=4000 and I[p].get("H") in tuple("12345")]; A={p:R[p]["angle"] for p in P}; H={p:I[p]["H"] for p in P}; SH={p:I[p].get("Q","?")+I[p].get("B","?") for p in P}; K={p:I[p].get("I","?") for p in P}
print(len(P),"pages with enough strokes; range of angles %.0f to %.0f"%(min(A.values()),max(A.values())),"left-leaning (below 0):",[p for p in P if A[p]<0]); print("sheets",len(set(SH.values())))
h=[R[p]["half"] for p in P]; h=np.array([x for x in h if None not in x]); print("top half against bottom half: correlation %.2f, typical gap %.1f"%(np.corrcoef(h.T)[0,1],np.median(abs(h[:,0]-h[:,1]))))
def ci(q,f):
    s=defaultdict(list); [s[SH[p]].append(f(p)) for p in q]; k=list(s.values()); v=[np.mean(sum((k[i] for i in g.integers(0,len(k),len(k))),[])) for _ in range(2000)]; return "%.1f [%.1f, %.1f]"%(np.mean([f(p) for p in q]),*np.percentile(v,[2.5,97.5])),len(k)
print("\nby hand label: angle, thick against thin, pages, sheets")
for x in "12345":
    q=[p for p in P if H[p]==x]
    if q: a,n=ci(q,A.get); print(f"  label {x}: {a}   {ci(q,lambda p:R[p]['contrast'])[0]}   {len(q)} pages, {n} sheets, spread {np.std([A[p] for p in q]):.1f}")
for x,k in sorted(Counter((H[p],K[p]) for p in P)): q=[p for p in P if (H[p],K[p])==(x,k)]; print(f"     label {x} kind {k}: {ci(q,A.get)[0]}  contrast {ci(q,lambda p:R[p]['contrast'])[0]}  {len(q)} pages")
def F(lab,q):
    m=np.mean([A[p] for p in q]); G=defaultdict(list); [G[lab[p]].append(A[p]) for p in q]; b=sum(len(v)*(np.mean(v)-m)**2 for v in G.values()); w=sum(((np.array(v)-np.mean(v))**2).sum() for v in G.values()); return b/(b+w)
def test(q,tag):
    o=F(H,q); ss=sorted({(SH[p],H[p]) for p in q}); z=[]
    for _ in range(4000):
        l=[y for _,y in ss]; l=g.permutation(l); d={s:y for s,y in zip(ss,l)}; z.append(F({p:d[SH[p],H[p]] for p in q},q))
    print(f"{tag}: labels explain {100*o:.0f}% of the differences; by shuffled sheets {100*np.mean(z):.0f}%, chance to reach it {np.mean(np.array(z)>=o):.4f}")
test([p for p in P if H[p] in "123"],"\nlabels 1, 2, 3"); test([p for p in P if K[p]=="H" and H[p] in "12"],"plant pages, 1 against 2"); test([p for p in P if K[p]=="H"],"plant pages, all labels"); test([p for p in P if H[p] in "23"],"label 2 against 3")
print("\ninside label 1: sheets explain %.0f%% of page differences"%(100*F(SH,[p for p in P if H[p]=="1"])),"| shuffled %.0f%%"%(100*np.mean([(lambda q,s:F(dict(zip(q,s)),q))(q,g.permutation([SH[p] for p in q])) for q in [[p for p in P if H[p]=="1"]] for _ in range(500)])))
fr=[(p,p[:-1]+"v") for p in P if p.endswith("r") and p[:-1]+"v" in A]; d=np.array([A[a]-A[b] for a,b in fr]); print("front minus back of a leaf %.1f (spread %.1f), %d leaves"%(d.mean(),d.std(),len(d)))
print("\nangle by quire:"); Q=defaultdict(list); [Q[I[p]["Q"]].append((A[p],H[p])) for p in P]; [print("  quire",q,"mean %.0f"%np.mean([a for a,_ in v]),"labels",dict(Counter(x for _,x in v)),[round(a) for a,_ in v]) for q,v in sorted(Q.items())]
