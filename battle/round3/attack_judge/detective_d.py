"""(d) a second-opinion detective of another make. Pieces of about 100 words. It looks at WHOLE WORDS and word shapes, not at sign chains:
 A: how often the 80 commonest words occur; the 60 commonest word shapes (k,t,p,f -> T; ch,sh -> C; cth.. -> B; runs of e -> E; runs of i -> I); the 40 commonest neighbors of shapes
 B: 20 plain numbers: share of words new on the page, words seen once, repeats at 1, 2, 5 words, same word in the line above, packing size (zlib), length of first / last / middle words, length of neighbors, ...
Learner: shrunken linear discriminant (half diagonal). Exam as in the battle: learn on all judged sheets but one, then one real and one fake piece of the sheet left out side by side.
 S (apart): one number, share of a piece's words that one single LEARNED page can pay for."""
import sys,zlib,re; from judge3 import *; from detective import hide,auc
H=Path(__file__).resolve().parent; NT=20; I=["REAL","kestrel","skribe","drift","line","line3","grille","shuffled"]
sh_=lambda w:re.sub("i+","I",re.sub("e+","E",re.sub("[ktpf]","T",re.sub("[cs]h","C",re.sub("c[ktpf]h","B","".join(w))))))
def pieces(t,size=100):
    o=[]
    for s,b in enumerate(t):
        for p in b["pages"]:
            L=[(ps,["".join(w) for w in hide(l)]) for ps,l in p["lines"]]; L=[x for x in L if x[1]]; n=sum(len(l) for _,l in L); k=max(1,round(n/size)); G=[[] for _ in range(k)]; c=0
            for x in L: G[min(k-1,int(k*(c+len(x[1])/2)/max(n,1)))].append(x); c+=len(x[1])
            o+=[(s,g) for g in G if sum(len(l) for _,l in g)>=35]
    return o
def plain_(g):
    W=[w for _,l in g for w in l]; n=len(W); c=Counter(W); ln=[len(w) for w in W]; m=lambda x:float(np.mean(x)) if len(x) else 0.; rep=lambda d:m([W[i]==W[i+d] for i in range(n-d)])
    up=[w in b for (_,b),(_,a) in zip(g,g[1:]) for w in a]; F=[len(l[0]) for ps,l in g]; E=[len(l[-1]) for ps,l in g if len(l)>1]; Mi=[len(w) for _,l in g for w in l[1:-1]]; s=" ".join(W).encode()
    return [len(c)/n,m([c[w]==1 for w in W]),max(c.values())/n,rep(1),rep(2),m([W[i] in W[max(0,i-5):i] for i in range(1,n)]),m([W[i] in W[max(0,i-20):i] for i in range(1,n)]),m(up),len(zlib.compress(s,9))/len(s),len(zlib.compress("".join(sorted(W)).encode(),9))/len(s),m(ln),float(np.std(ln)),m(F)-m(Mi),m(E)-m(Mi),m([abs(a-b) for a,b in zip(ln,ln[1:])]),m([w[0]=="q" for w in W]),m([w[-1]=="m" for w in E and [l[-1] for _,l in g]]),m([l[0][0] in "ktpf" for ps,l in g if not ps]),m([sum(x in "pf" for x in w) for ps,l in g if ps for w in l]),m([len(w)>=8 for w in W])]
def table_(Gr,Gf):
    A=Gr+Gf; C1=Counter(w for g in A for _,l in g for w in l); C2=Counter(sh_(w) for g in A for _,l in g for w in l); C3=Counter((sh_(a),sh_(b)) for g in A for _,l in g for a,b in zip(l,l[1:])); k1,k2,k3=([k for k,_ in sorted(c.items(),key=lambda x:(-x[1],repr(x[0])))[:n]] for c,n in ((C1,80),(C2,60),(C3,40)))
    def v(g):
        W=[w for _,l in g for w in l]; n=len(W); a=Counter(W); b=Counter(map(sh_,W)); d=Counter((sh_(x),sh_(y)) for _,l in g for x,y in zip(l,l[1:])); return [math.sqrt(a[k]/n) for k in k1]+[math.sqrt(b[k]/n) for k in k2]+[math.sqrt(d[k]/n) for k in k3]+plain_(g)
    return np.array([v(g) for g in Gr]),np.array([v(g) for g in Gf])
FAMS={"all":slice(0,200),"words and shapes":slice(0,180),"plain numbers":slice(180,200)}
def exam(Xr,sr,Xf,sf):
    o=[]
    for s in sorted(set(sr)&set(sf)):
        a,b=Xr[sr!=s],Xf[sf!=s]; m0=(a.mean(0)+b.mean(0))/2; sd=np.sqrt((a.var(0)+b.var(0))/2)+1e-6; ok=sd>1e-5; a,b=(a-m0)/sd,(b-m0)/sd; a,b=a[:,ok],b[:,ok]; D=np.r_[a-a.mean(0),b-b.mean(0)]; S=D.T@D/len(D); S=.5*S+.5*np.eye(S.shape[0]); w=np.linalg.solve(S,a.mean(0)-b.mean(0)); f=lambda X:((X-m0)/sd)[:,ok]@w; p,q=Xr[sr==s],Xf[sf==s]; o.append((auc(f(p),f(q)),len(p)*len(q)))
    return o
def tot(o): return float(np.average([x for x,_ in o],weights=[n for _,n in o]))
def stock(g,PG): c=Counter(w for _,l in g for w in l); n=sum(c.values()); return max(sum(min(v,q.get(k,0)) for k,v in c.items()) for q in PG)/n
def jd(a):
    i,r=a; L,J=halves(*ROUNDS[r]); pr=pieces(J); sr=np.array([s for s,_ in pr]); Gr=[g for _,g in pr]; PG=[Counter("".join(w) for _,l in p["lines"] for w in hide(l)) for b in L for p in b["pages"]]; out=defaultdict(list)
    for t in get(i,r)[:NT]:
        pf=pieces(t); sf=np.array([s for s,_ in pf]); Gf=[g for _,g in pf]; A,B_=table_(Gr,Gf)
        for n,s in FAMS.items(): out[n].append(exam(A[:,s],sr,B_[:,s],sf))
        if i!="REAL":
            x,y=np.array([stock(g,PG) for g in Gr]),np.array([stock(g,PG) for g in Gf]); out["one learned page"].append([(auc(-x[sr==s],-y[sf==s]),(sr==s).sum()*(sf==s).sum()) for s in sorted(set(sr)&set(sf))])
    return i,r,dict(out)
def deals(a):
    grp,seed=a; s=sheets(grp); q=list(range(len(s))); random.Random(seed).shuffle(q); k=len(s)//2; A,C=[s[j] for j in q[:k]],[s[j] for j in q[k:]]; pa,pc=pieces(A),pieces(C); X,Y=table_([g for _,g in pa],[g for _,g in pc]); return grp,tot(exam(X,np.array([x for x,_ in pa]),Y,np.array([x for x,_ in pc])))
def drift_new(r): _,_,o=j2.job(("drift",r,False,None,True)); return r,float(np.mean([j2.total(x) for x in o["plain"]]))
if __name__=="__main__":
    O={}
    with PPE(4) as p:
        for i,r,o in p.map(jd,[(i,r) for i in I for r in ROUNDS]): O[i,r]=o
        d=defaultdict(list); [d[g].append(x) for g,x in p.map(deals,[(g,s) for g in ("home","stars") for s in range(40)],chunksize=5)]
        Dn=dict(p.map(drift_new,ROUNDS))
    print("real sheets dealt at random into two camps (should be 50):",{g:"%.1f, spread %.1f"%(100*np.mean(v),100*np.std(v)) for g,v in d.items()})
    g=np.random.default_rng(8); N=5000; BT={}
    for f in list(FAMS)+["one learned page"]:
        print("\n##",f); sh={r:g.integers(1<<30,size=(N,12)) for r in ROUNDS}
        for i in I:
            if f not in O[i,"A1"]: continue
            b=np.zeros(N); m=[]
            for r in ROUNDS:
                X=np.array([[x for x,_ in o] for o in O[i,r][f]]); w=np.array([n for _,n in O[i,r][f][0]],float); n=len(w); s=sh[r][:,:n-1]%n; t=X[g.integers(len(X),size=(N,len(X)))].mean(1); b+=25*(np.take_along_axis(t,s,1)*w[s]).sum(1)/w[s].sum(1); m.append(100*np.mean([tot(o) for o in O[i,r][f]]))
            BT[f,i]=b; print(f"{i:9s} right {np.mean(m):5.1f} {[round(x) for x in m]}  95% range {np.percentile(b,2.5):.0f} to {np.percentile(b,97.5):.0f}",("| Kestrel harder to catch in %.1f%%"%(100*(BT[f,'kestrel']<b).mean())) if i not in("REAL","kestrel") else "",flush=True)
    print("\ndrift wheel, battle's own detective, on the texts that are in the cache now:",{r:round(100*x,1) for r,x in Dn.items()},"average %.1f (table: 84.3, made with round two's drift texts)"%(100*np.mean(list(Dn.values()))))
    pickle.dump(O,open(H/"detective_d.pkl","wb"))
