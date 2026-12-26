"""Question 3: what stands after the inner y/n? Whole paragraph text, ZL and IT2a; photo-checked subset too."""
from groups import *
rng=np.random.default_rng(4); sheet=lambda n:(meta.get(n,{}).get("Q"),meta.get(n,{}).get("B"))
def lines(f): return [(p,loc,words(t)) for p,v in loci(f).items() for loc,t in v]
for lab,f in(("ZL","data/raw/zl/ZL3b-n.txt"),("IT2a","replication/IT2a-n.txt")):
    L=lines(f); F=defaultdict(Counter); tot=Counter()
    for p,loc,W in L:
        for q,(w,_,a,b) in enumerate(W): F[sheet(p)][w]+=1; tot[w]+=1
    els=lambda w,p:tot[w]-F[sheet(p)][w]
    a=[];d=[];last=[];mid=[];af=[]
    for p,loc,W in L:
        n=len(W)
        for q,(w,_,x,y) in enumerate(W):
            k=inner(w); L1=q==n-1 and q>0; M1=0<q<n-1 and y!="|" and x!="|"
            if k is not None and (L1 or M1): (a if L1 else d).append((p,w[k+1:],w[:k+1]))
            if q and W[q-1][0][-1:] in("y","n") and k is None:
                if L1: last.append((p,w,W[q-1][0]))
                elif M1: mid.append((p,w,W[q-1][0]))
    print("==",lab,"line-end words with inner y/n",len(a),"mid-line",len(d),"; true last words after y/n",len(last))
    for nm,X in(("tail, line end",a),("tail, mid-line",d),("true last words",last),("true mid words",mid)):
        n=len(X); ln=Counter(min(len(t),5) for _,t,_ in X); kn=[els(t,p)>=2 for p,t,_ in X]; hd=[els(h,p)>=2 for p,_,h in X]; print(f"  {nm:16s} n {n}  length 1..5+: {[round(ln[k]/n,2) for k in range(1,6)]}  free-standing word on 2+ other sheets' places {np.mean(kn):.2f}; by length {[round(np.mean([k for k,(_,t,_) in zip(kn,X) if min(len(t),5)==l]),2) if ln[l] else None for l in range(1,6)]}; front part is a word {np.mean(hd):.2f}; median uses elsewhere {int(np.median([els(t,p) for p,t,_ in X]))}")
        print("       ",[(un(t),c) for t,c in Counter(t for _,t,_ in X).most_common(16)])
        print("        first sign",[(un(t),round(c/n,2)) for t,c in Counter(t[0] for _,t,_ in X).most_common(7)],"ends in m or g",round(np.mean([t[-1] in "mg" for _,t,_ in X]),3))
    # cut the same words at another place: are the pieces words as often?
    def other(X):
        o=[]
        for p,t,h in X:
            w=h+t
            for i in range(1,len(w)):
                if i!=len(h): o.append(els(w[:i],p)>=2 and els(w[i:],p)>=2)
        return np.mean(o)
    both=lambda X:np.mean([els(t,p)>=2 and els(h,p)>=2 for p,t,h in X]); print("  both pieces words: cut after the inner y/n, line end %.2f, mid-line %.2f; cut elsewhere in the same words %.2f and %.2f"%(both(a),both(d),other(a),other(d)))
    # likeness of tail list to true last words of the same length: do tails look like last words or like mid words?
    def ll(X,R):
        c=Counter(t for _,t,_ in R); s=len(R); V=len(c); return np.mean([np.log((c[t]+.5)/(s+.5*(V+50))) for _,t,_ in X])
    print("  mean log chance of the tails: under true last words %.2f, under true mid words %.2f, under mid-line tails %.2f"%(ll(a,last),ll(a,mid),ll(a,d)))
    one=[t for _,t,_ in a if len(t)==1]; lo=[t for _,t,_ in last if len(t)==1]; print("  one-sign: tails",Counter(one).most_common(),"; last words after y/n",Counter(lo).most_common(),"of",len(last))
    S=len(last)+len(a); print("  if all joined ends were missed spaces, one-sign last words would go from %.3f to %.3f of all; mid-line %.3f"%(len(lo)/len(last),(len(lo)+len(one))/S,np.mean([len(t)==1 for _,t,_ in mid])))
