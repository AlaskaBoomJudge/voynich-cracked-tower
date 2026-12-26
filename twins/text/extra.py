"""(1) whole-word merging; (2) background pairs in a cipher and in fakes; (3) leaning frames"""
import sys; sys.path.insert(0,"twins/text")
from practice import *
from voynich import job as vjob
TWs=[set(a+b) for a,b in PAIRS]
def merge(tx):
    T=text(tx); W=Counter(w for p in T for l in p[5] for w in l[0]); c=counts(T); L=[x for x in c if x.isalpha() and c[x]>=60]; lost={}
    for a,b in combinations(L,2):
        M=Counter()
        for w,n in W.items(): M[w.replace(b,a)]+=n
        ab=[w for w in W if a in w or b in w]; lost[a+"/"+b if c[a]>=c[b] else b+"/"+a]=(len(W)-len(M),len(ab))
    print("\n",tx,"different words",len(W)); rng=np.random.default_rng(3)
    for a,b in PAIRS:
        if a+"/"+b not in lost and b+"/"+a not in lost: continue
        k=a+"/"+b if a+"/"+b in lost else b+"/"+a; a,b=k.split("/")
        U=Uses(T,a,b); p=score(U,full=True)["p"]; e=[]
        for _ in range(30): # one letter: redraw all shapes from the base guess
            y=rng.random(U.n)<p; i=0; Z=set(); A={a,b}
            for pg in T:
                for l in pg[5]:
                    for w in l[0]:
                        if A&set(w):
                            s=[]
                            for ch in w:
                                if ch in A: s.append(b if y[i] else a); i+=1
                                else: s.append(ch)
                            Z.add("".join(s))
            e.append(len(Z)-len({z.replace(b,a) for z in Z}))
        near=[(q,v[0]) for q,v in lost.items() if q!=k and set(q)-{"/"} not in TWs and max(c[q[0]]/c[a],c[a]/c[q[0]])<=1.6 and max(c[q[2]]/c[b],c[b]/c[q[2]])<=1.6]
        print(f"{k}: words lost {lost[k][0]} ({100*lost[k][0]/lost[k][1]:.0f}% of words with either sign); if one letter {np.mean(e):.0f} [{np.percentile(e,2.5):.0f},{np.percentile(e,97.5):.0f}]; other pairs of like counts: n={len(near)} median {np.median([v for _,v in near]) if near else None} highest {sorted(near,key=lambda z:-z[1])[:3]}",flush=True)
if __name__=="__main__":
    for t in("ZL","IT","latin"):
        if t=="latin":
            T=text(t); W={w for p in T for l in p[5] for w in l[0]}; print("\nlatin different words",len(W),"lost:",{a+b:len(W)-len({w.replace(b,a) for w in W}) for a,b in("ei","uo","mn","bp","ao","st","ct","lr","dt")})
        else: merge(t)
    j=[]
    for t in("naibbe","selfcopy_1","seam_ZL_23_1"):
        c=counts(text(t)); L=[x for x in c if x.isalpha() and c[x]>=500]; j+=[("back",t,"all",a,b,None) for a,b in combinations(sorted(L),2)]
    with Pool(3) as p: R=p.map(vjob,j,chunksize=8)
    json.dump(R,open(D+"/fakes.json","w"))
    for t in("naibbe","selfcopy_1","seam_ZL_23_1"):
        q=sorted([r for r in R if r["text"]==t and r["open"]>=.15],key=lambda r:r["S"]); print("\n",t,len(q),np.percentile([r["S"] for r in q],[5,25,50,75,95]).round(1)," ".join(f"{r['pair']}:{r['S']:.1f}({r['open']:.2f},R{r['R']:.2f})" for r in q))
    for r in json.load(open(D+"/voynich.json")):
        if r["kind"]=="main" and r["text"]=="ZL" and r["sub"]=="all": print(r["pair"],[(f,n,k,round(e)) for f,n,k,e in r.get("frames",[])][:10])
