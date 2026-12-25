import sys; sys.path.insert(0,"undo/attack")
from lib import *
def W(R,z,H=None,D=None): return [r["w"] for r in R if r["z"]==z and (H is None or r["H"]==H) and (D is None or r["w"][0] in D)]
def reweight(X,I,f):
    a,b=Counter(map(f,X)),Counter(map(f,I)); return [a[f(w)]/len(X)/(b[f(w)]/len(I)) for w in I]
FE={"first":lambda w:w[0],"second":lambda w:w[1],"last but one":lambda w:w[-2],"last":lambda w:w[-1],"length":lambda w:min(len(w),9)}
def c1(R):
    print("CLAIM 1. Difference from inside words, luck off, mean of scribes. 'given first sign' = inside words reweighted to the edge's own first signs")
    for z in("F","S","T1"):
        for t,wf in(("plain",None),("given first sign",lambda w:w[0]),("given first two",lambda w:w[:2])):
            o=[]
            for H in"123":
                X,I=W(R,z,H),W(R,"I",H); w=None if wf is None else reweight(X,I,wf); o.append([exc(map(f,X),map(f,I),w) for f in FE.values()])
            print(f"  {z:3s}{t:18s}"," | ".join(f"{k} {v:5.1f}" for k,v in zip(FE,np.mean(o,0))),flush=True)
def prof(R,look):
    print("PROFILE of the words left after dropping d s y t p, against inside words that start with the same sign; control = inside words with the same drop (no selection on known/unknown)")
    fs={"first two signs":lambda w:w[:2],"first three":lambda w:w[:3],"last two":lambda w:w[-2:],"length":lambda w:min(len(w),9),"whole word (100 commonest, rest pooled)":None}
    for lab,sel in(("all flagged",lambda r:True),("unknown as written",lambda r:look(r["w"],r["s"])==0)):
        for z in("F","I"):
            o=[]
            for H in"123":
                X=[r["w"][1:] for r in R if r["z"]==z and r["H"]==H and r["w"][0] in DF and len(r["w"])>2 and sel(r)]; I=W(R,"I",H); top={w for w,_ in Counter(I).most_common(100)}
                X=[w for w in X if w[0] in {i[0] for i in I}]; w=reweight(X,I,lambda w:w[0])
                o.append([exc(map(f or (lambda w:w if w in top else "~"),X),map(f or (lambda w:w if w in top else "~"),I),w) for f in fs.values()])
            print(f"  {lab:20s} {'line-first' if z=='F' else 'control   '}"," | ".join(f"{k} {v:5.1f}" for k,v in zip(fs,np.mean(o,0))),flush=True)
def notflag(R,L):
    print("LINE-FIRST WORDS NOT FLAGGED, unknown as written, first sign dropped, by sign (matched on sign)")
    for x in "oqkCSTKlra": 
        X=[r for r in R if r["z"]=="F" and r["w"][0]==x]; Y=[r for r in R if r["z"]=="I" and r["w"][0]==x]
        try: show(x,gap(X,Y,L,drop,"sign"))
        except Exception as e: pass
def c5(R,L):
    print("CLAIM 5. Added sign against next sign")
    def mi(x,y): 
        n=len(x);a,b,c=Counter(x),Counter(y),Counter(zip(x,y)); return sum(v/n*np.log2(v*n/a[p]/b[q]) for (p,q),v in c.items())
    for t,z,un in(("line-first, unknown as written, known after","F",1),("inside, same","I",1),("line-first, all flagged","F",0),("inside, all flagged","I",0),("paragraph-first p t k f, unknown/known after","T1",1)):
        D=DT if z=="T1" else DF
        for H in"123":
            q=[r["w"] for r in R if r["z"]==z and r["H"]==H and r["w"][0] in D and (not un or (L(r["w"],r["s"])==0 and L(r["w"][1:],r["s"])>0))]; x=[w[0] for w in q]; y=[w[1] for w in q]; m=mi(x,y); s=[mi(list(rng.permutation(x)),y) for _ in range(300)]; print(f"  {t:46s} scribe {H} n {len(q):4d}  {m:.3f} bits, shuffled {np.mean(s):.3f}, z {(m-np.mean(s))/np.std(s):5.1f}")
    print("  table (line-first, unknown as written, known after; row = next sign)")
    q=Counter(r["w"][:2] for r in R if r["z"]=="F" and r["w"][0] in DF and L(r["w"],r["s"])==0 and L(r["w"][1:],r["s"])>0)
    q2=Counter(r["w"][:2] for r in R if r["z"]=="I" and r["w"][0] in DF)
    for c in "CSaoeklTKqdy": print("   ",c," ".join(f"{x} {q[x+c]:3d}" for x in "dsytp"),"   inside, all:"," ".join(f"{x} {q2[x+c]:3d}" for x in "dsytp"))
def broken(R,A,L):
    print("BROKEN WORDS? last word of the line before + first word (same paragraph), known inside other sheets; chance = previous line's last word taken from other lines of the same scribe")
    for t,sel in(("all line-first",lambda r:True),("flagged, unknown as written",lambda r:r["w"][0] in DF and L(r["w"],r["s"])==0)):
        X=[r for r in R if r["z"]=="F" and r["pv"] and "?" not in r["pv"] and sel(r)]
        for u,f in(("whole word joined",lambda p,w:p+w),("first sign only moved back",lambda p,w:p+w[0])):
            k=lambda P:100*np.mean([L(f(p,r["w"]),r["s"])>0 for p,r in zip(P,X)]); a=k([r["pv"] for r in X]); s=[]
            for _ in range(100):
                P=[None]*len(X)
                for H in"123": ix=[i for i,r in enumerate(X) if r["H"]==H]; q=rng.permutation(ix); [P.__setitem__(i,X[j]["pv"]) for i,j in zip(ix,q)]
                s.append(k(P))
            print(f"  {t:30s} {u:28s} n {len(X):4d}: {a:.1f}% vs {np.mean(s):.1f} +-{np.std(s):.1f}")
    X=[r for r in R if r["z"]=="F" and r["pv"] and "?" not in r["pv"]]
    def mi(x,y): 
        n=len(x);a,b,c=Counter(x),Counter(y),Counter(zip(x,y)); return sum(v/n*np.log2(v*n/a[p]/b[q]) for (p,q),v in c.items())
    for H in"123":
        x=[r["pv"][-1] for r in X if r["H"]==H]; y=[r["w"][0] for r in X if r["H"]==H]; s=[mi(list(rng.permutation(x)),y) for _ in range(300)]; J=[r for r in R if r["z"]=="I" and r["H"]==H and "?" not in r["pv"]]; J=[J[i] for i in rng.choice(len(J),len(x),replace=False)]; x2=[r["pv"][-1] for r in J]; y2=[r["w"][0] for r in J]; s2=[mi(list(rng.permutation(x2)),y2) for _ in range(100)]
        print(f"  link last sign -> first sign, scribe {H}: over the line break {mi(x,y)-np.mean(s):+.3f} bits (z {(mi(x,y)-np.mean(s))/np.std(s):.1f}), inside a line, same size {mi(x2,y2)-np.mean(s2):+.3f}")
def joinrule(R):
    print("JOIN RULE. Can any mix of inside contexts (last sign of the word before) give the line-first signs? best mix by EM; difference left (0 = explained)")
    for H in"123":
        I=[r for r in R if r["z"]=="I" and r["H"]==H and "?" not in r["pv"]]; F=Counter(W(R,"F",H)[i][0] for i in range(len(W(R,"F",H)))); S=sorted({r["w"][0] for r in I}|set(F)); P=[a for a,n in Counter(r["pv"][-1] for r in I).items() if n>=30]; M=np.zeros((len(P),len(S)))
        for r in I:
            if r["pv"][-1] in P: M[P.index(r["pv"][-1]),S.index(r["w"][0])]+=1
        n=M.sum(1); M=(M+.02)/(M+.02).sum(1,keepdims=True); f=np.array([F[s] for s in S],float); f/=f.sum(); m=np.ones(len(P))/len(P)
        for _ in range(2000): m*=(M/(m@M)*f).sum(1); 
        b=m@M; D=lambda v:js(Counter(dict(zip(S,f))),Counter(dict(zip(S,v)))); pi=n@M/n.sum()
        g=lambda v:sum(v[S.index(x)] for x in "dsytp" if x in S)
        print(f"  scribe {H}: as is {D(pi):.1f}, best mix {D(b):.1f}; share of d s y t p: line-first {100*g(f):.0f}%, inside {100*g(pi):.0f}%, best mix {100*g(b):.0f}%, highest after any one sign {100*max(g(M[i]) for i in range(len(P))):.0f}%")
def once(R):
    print("ONCE-ONLY WORDS (paragraph text, scribes 1-3)")
    all_=Counter(r["w"] for r in R); N=sum(v==1 for v in all_.values()); fl=[r for r in R if r["z"]=="F" and r["w"][0] in DF]; I=[r for r in R if r["z"]=="I" and r["w"][0] in DF]
    def eff(Q): 
        c=Counter(all_)
        for r in Q: c[r["w"]]-=1; c[r["w"][1:]]+=1 if len(r["w"])>2 else 0
        return N-sum(v==1 for v in c.values())
    by=defaultdict(list); [by[(r["H"],r["w"][0])].append(r) for r in I]; need=Counter((r["H"],r["w"][0]) for r in fl)
    # same number of drops in both: thin the edge set where inside has too few
    e=[];c=[]
    for _ in range(200):
        a=[];b=[]
        for k,n in need.items():
            m=min(n,len(by[k])); X=[r for r in fl if (r["H"],r["w"][0])==k] if _==0 or k not in cache else cache[k]
            if _==0: cache=globals().setdefault("cache",{}); cache[k]=X
            a+=[X[i] for i in rng.permutation(len(X))[:m]]; b+=[by[k][i] for i in rng.permutation(len(by[k]))[:m]]
        e.append(eff(a)); c.append(eff(b))
    print(f"  once-only kinds {N}; of them line-first {sum(all_[r['w']]==1 for r in R if r['z']=='F')}, line-first starting d s y t p {sum(all_[r['w']]==1 for r in fl)}")
    print(f"  drop on all {len(fl)} flagged line-first words: once-only kinds fall by {eff(fl)} ({100*eff(fl)/N:.1f}%)")
    print(f"  same number of drops ({len(a)}), same scribe and sign: line-first {np.mean(e):.0f}, inside words {np.mean(c):.0f} (range {np.percentile(c,2.5):.0f}-{np.percentile(c,97.5):.0f})")
    h=lambda Q:[r for r in Q if all_[r["w"]]==1]
    for t,Q in(("line-first",h(fl)),("inside",h(I))): print(f"  once-only {t:10s} d s y t p words: {len(Q)}, left-over seen elsewhere {100*np.mean([all_[r['w'][1:]]>0 for r in Q]):.0f}%")
    f=lambda w:w[0]+w[1]; a,b=h(fl),h(I); m=Counter(f(r["w"]) for r in a); B_=defaultdict(list); [B_[f(r["w"])].append(all_[r["w"][1:]]>0) for r in b]; ks=[k for k in m if len(B_[k])>=3]; n=sum(m[k] for k in ks); print(f"  matched on sign and next sign: line-first {100*np.mean([all_[r['w'][1:]]>0 for r in a if f(r['w']) in ks]):.0f}%, inside {100*sum(m[k]*np.mean(B_[k]) for k in ks)/n:.0f}% (n {n})")
def slope(R):
    print("DOES THE FORM WITH THE SIGN FOLLOW THE COMMONNESS OF THE PLAIN FORM? rank link between count of x+word and count of plain word inside, over the 150 commonest plain ch/sh/a/o words, within the same first sign")
    I=Counter(W(R,"I"))
    from scipy.stats import spearmanr
    for c,x in(("C","dysT"[:3]),("S","dy"),("a","ds"),("o","sdy")):
        P=[w for w,_ in I.most_common() if w[0]==c][:60]; o=[]
        for z in("F","I"): q=Counter(W(R,z)); v=[sum(q[s+w] for s in x) for w in P]; o.append(f"{'line-first' if z=='F' else 'inside'} r {spearmanr(v,[I[w] for w in P])[0]:.2f} (n {sum(v)})")
        print("  ",c,"with",x,"; ".join(o))
def mix(R,name,D=DF,z="F"):
    o,S,a=compare(R,D,z); print(f"  {name:34s}"," | ".join(f"{k} {v:+.3f}" for k,v in o.items()),f"| share {100*a:.0f}%  ("," ".join(f"{h}:{100*s:.0f}" for h,s,_ in S),")",flush=True); return o,a
if __name__=="__main__":
    for src in("ZL","IT"):
        print("########",src); R=recs(load(src)); L=Look(R); c1(R); prof(R,L); notflag(R,L); c5(R,L); broken(R,None,L); joinrule(R); once(R); globals().pop("cache",None); slope(R)
        print("WHICH STORY PREDICTS UNSEEN PAGES? bits per word better than 'an ordinary inside word' (higher = better), and share of words with an added sign in the add story")
        mix(R,"line-first"); mix(R,"line-first, any of 9 signs",set("dsytpqokl")); mix(R,"second word",DF,"S"); mix(R,"last word",DF,"E"); mix(R,"paragraph-first, p t k f",DT,"T1")
