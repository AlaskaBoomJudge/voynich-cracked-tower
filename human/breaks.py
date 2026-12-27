"""Do pauses break the thread? Added at the owner's request, exploratory.
A. Drawing gaps (ZL): likeness of the words on both sides of a drawing, minus that word's likeness to the after-drawing words of other lines on the page; the same for ordinary neighbors inside a line.
B. Ink (15 aligned pages): a sudden darkening from one word to the next = a likely re-dip. Is the next word less like the one before it? Odds by shuffling which words are dips within the page."""
from measure import *; import common
u=lambda w:T.to_units(tuple(w)); r=np.random.default_rng(1)
def excess(P):
    """P: pairs of one kind on one page"""
    if len(P)<3: return []
    return [cos(a,b)-np.mean([cos(a,c) for j,(_,c) in enumerate(P) if j!=i]) for i,(a,b) in enumerate(P)]
D=defaultdict(lambda:defaultdict(list)); up=None
for l in common.read("ZL"):
    if l["first"]: continue
    s=[[w if common.ok(w) and len(w)>1 else None for w in x] for x in l["segs"]]; p=l["page"]
    for a,b in zip(s,s[1:]):
        if a[-1] and b[0]: D["across a drawing"][p].append((u(a[-1]),u(b[0])))
        if len(a)>2 and len(b)>2 and a[-2] and b[1]: D["one word back on each side of the drawing"][p].append((u(a[-2]),u(b[1])))
    for x in s:
        y=x[1:-1]; [D["ordinary neighbors"][p].append((u(a),u(b))) for a,b in zip(y,y[1:]) if a and b]; [D["ordinary words, three apart"][p].append((u(a),u(b))) for a,b in zip(y,y[3:]) if a and b]
gap={p for p,v in D["across a drawing"].items() if len(v)>=3}
print("A. likeness over chance, same pages"); 
for k in D:
    E=[excess(v) for p,v in D[k].items() if p in gap]; E=[e for e in E if e]; m=lambda X:100*np.mean([v for e in X for v in e]); b=[m([E[i] for i in r.integers(0,len(E),len(E))]) for _ in range(2000)]; print(f"  {k:44s}{m(E):+.2f} [{np.percentile(b,2.5):+.2f},{np.percentile(b,97.5):+.2f}]  {sum(map(len,E))} pairs, {len(E)} pages")
A=json.load(open("results/ink/aligned.json")); Q=defaultdict(list)
for l in A:
    if l["para_start"]: continue
    w=l["words"]
    for a,b in zip(w,w[1:]):
        if b["index"]==a["index"]+1 and a["fit"]<=.25 and b["fit"]<=.25 and common.ok(a["text"]) and common.ok(b["text"]) and b["index"]<l["n_text_words"]-1: Q[l["folio"]].append((b["density"]-a["density"],cos(u(a["text"]),u(b["text"])),len(b["text"]),b["text"][0]))
al=[x[0] for v in Q.values() for x in v]; print("B. ink:",len(al),"neighbor pairs on",len(Q),"pages; spread of change %.3f"%np.std(al))
for cut in (1,1.5,2):
    t=cut*np.std(al); dip=lambda x:x[0]>t; f=lambda S:np.mean([x[1] for v in S for x in v if x[-1]])-np.mean([x[1] for v in S for x in v if not x[-1]]); S=[[x+(dip(x),) for x in v] for v in Q.values()]; o=f(S); n=sum(x[-1] for v in S for x in v); z=[]
    for _ in range(3000):
        S2=[]
        for v in S: k=r.permutation([x[-1] for x in v]); S2.append([x[:-1]+(bool(q),) for x,q in zip(v,k)])
        z.append(f(S2))
    L=lambda i:(np.mean([x[i] for v in S for x in v if x[-1]]),np.mean([x[i] for v in S for x in v if not x[-1]])); print(f"  jump over {cut} spreads: {n} likely dips, likeness after a dip {100*o:+.1f} points against other words, chance range [{100*np.percentile(z,2.5):+.1f},{100*np.percentile(z,97.5):+.1f}]; word length {L(2)[0]:.2f} after a dip, {L(2)[1]:.2f} otherwise")
