"""other wheels the study did not try. Unfitted U1: three wheels with separate signs for each wheel, places of 0 to 3 signs. U2: same, popular tiles cut more often (1/rank). U3: U2 with tiles exchanged little by little from page to page.
F1: the study's best fitted wheels but all parts kept (no cut to top 15). F2: F1 + tiles exchanged little by little. F3: F2 + plain line-end rule."""
from facts import *
h=sys.argv[1]
def tiles(R,al,n,lens,first=None):
    s=set()
    while len(s)<n: s.add("".join(sorted(R.sample(al,R.choice(lens)),key=al.index)))
    s=list(s); R.shuffle(s); return s
def U(seed,mode,zipf=False,drift=0):
    R=random.Random(seed); al=list(CO+VO); R.shuffle(al); A=[al[:7],al[7:14],al[14:]]; T=[tiles(R,A[0],15,(0,1,2)),tiles(R,A[1],15,(0,1,2,3)),tiles(R,A[2],15,(0,1,2))]
    wt=[[1/(i+1) if zipf else 1 for i in range(15)] for _ in T]; lay=LAY[h][0]; out=[]; cnt=itertools.count()
    if mode=="table":   # counter: every combination in order
        while len(out)<N:
            for a in T[0]:
                for b in T[1]:
                    for c in T[2]:
                        if a+b+c: out.append(a+b+c)
        return out
    for _,l in lay:
        for j in range(3):
            if drift:
                for _ in range(drift): i,k=R.randrange(15),R.randrange(15); wt[j][i],wt[j][k]=wt[j][k],wt[j][i]
        for _ in range(sum(l)):
            w=""
            while not w: w="".join(R.choices(T[j],wt[j])[0] for j in range(3))
            out.append(w)
    return out
def F(seed,drift=0,end=False,top=0):
    lay,W=LAY[h]; R=random.Random(seed); P=[parts(w) if len(w)>1 else (w,"","") for w in W]; wh=[[p[j] for p in P] for j in range(3)]
    if top: wh=[[x for x in v if x in {y for y,_ in Counter(v).most_common(top)}] for v in [list(q) for q in wh]] if 0 else [(lambda k:[x for x in v if x in k])({y for y,_ in Counter(v).most_common(top)}) for v in wh]
    LL=[k for _,l in lay for k in l]; n=len(W)
    J=defaultdict(Counter); S0=Counter(); E=Counter(); i=0; u0=Counter(w[0] for w in W); u1=Counter(w[-1] for w in W)
    for k in LL:
        S0[W[i][0]]+=1; E[W[i+k-1][-1]]+=1
        for a,b in zip(W[i:i+k-1],W[i+1:i+k]): J[a[-1]][b[0]]+=1
        i+=k
    bag=[R.choices(v,k=60) for v in wh] if drift else wh; out=[]
    for _,l in lay:
        if drift:
            for j in range(3):
                for _ in range(drift): bag[j][R.randrange(60)]=R.choice(wh[j])
        for k in l:
            for c in range(k):
                for _ in range(60):
                    w="".join(R.choice(b) for b in bag); 
                    if not w: continue
                    r=(J[out[-1][-1]][w[0]]/max(sum(J[out[-1][-1]].values()),1) if c else S0[w[0]]/len(LL))/(u0[w[0]]/n)
                    if end and c==k-1: r*=E[w[-1]]/len(LL)/(max(u1[w[-1]],1)/n)
                    if R.random()<min(1,(r+.05)/3): break
                out.append(w)
    return out
V={k:facts(LAY[k][1],k) for k in "123"}; lo={f:min(V[k][f] for k in V) for f in FACT}; hi={f:max(V[k][f] for k in V) for f in FACT}
span={f:(lo[f]-.25*abs(lo[f]),hi[f]+.25*abs(hi[f])) for f in FACT}; span["strict order %"]=(lo["strict order %"]-5,100)
G={"F3 all parts, slow change, line-end rule":lambda s:F(s,6,True),"F4 same, top 15 parts, slower change":lambda s:F(s,2,True,15)}
print("scribe",h); print("Voynich",{f:round(float(V[h][f]),3) for f in FACT})
for n,g in G.items():
    M=[]
    for s in(1,2,3): Q=facts(g(s),h); M.append((Q,{f for f in FACT if span[f][0]<=Q[f]<=span[f][1]}))
    print(f"{n:28s} matched {[len(m) for _,m in M]}; missed in 2+ of 3 seeds: {[f for f in FACT if sum(f in m for _,m in M)<2]}\n     ",{f:round(float(np.mean([q[f] for q,_ in M])),3) for f in FACT},flush=True)
