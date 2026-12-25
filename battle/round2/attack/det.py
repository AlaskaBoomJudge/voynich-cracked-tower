"""det.py [ids...] : three detectives -> w/<VAR>/det.pkl
 A = the battle's own (its code, strength .3)
 B = the same, but the word places hidden in the real pages (rare signs) are hidden in the fake too, so both sides have exactly the same shape
 C = written anew: least-squares classifier on runs of 1 to 4 signs in the plain line text, spaces and line ends included; no layout features, no page sums"""
from cfg import *; import detective as D_
from check34 import OURS
rare=lambda w:any(u[0] in "{@" or u in ("x","v","z","?") for u in w)
def match(t,J):
    """fake text with the same places dropped as in the real one (and its own rare words)"""
    o=[]; 
    for b,c in zip(t,J):
        P=[]
        for p,q in zip(b["pages"],c["pages"]):
            L=[(ps,[w for w,x in zip(l,m) if not rare(x)]) for (ps,l),(_,m) in zip(p["lines"],q["lines"])]; P.append(dict(name=p["name"],lines=[(a,l) for a,l in L if l]))
        o.append(dict(key=b["key"],pages=P))
    return o
def F_(t): c=D_.chunks_(t,150,False,True); return np.array([x for x,_ in c]),c
def grams(L):
    c=Counter(); n=0
    for ps,l in L:
        s=["^"]+[u for w in l for u in list(w)+["."]][:-1]+["$"]; n+=len(s)
        for k in (1,2,3,4): c.update(tuple(s[i:i+k]) for i in range(len(s)-k+1))
    return {k:math.sqrt(v/n) for k,v in c.items()}
def lsq(Xr,gr,Xf,gf):
    o=[]
    for s in sorted(set(gr)&set(gf)):
        i,j=gr!=s,gf!=s; X=np.r_[Xr[i],Xf[j]]; y=np.r_[np.full(i.sum(),1/i.sum()),np.full(j.sum(),-1/j.sum())]; m=(Xr[i].mean(0)+Xf[j].mean(0))/2; sd=X.std(0); k=np.where(sd>1e-6,1/np.maximum(sd,1e-6),0); Z=(X-m)*k/math.sqrt(X.shape[1]); w=np.where(y>0,.5/i.sum(),.5/j.sum())*len(y); t=np.sign(y); a=np.linalg.solve(Z@Z.T+np.diag(.3/w),t); B_=Z.T@a; f=lambda V:((V-m)*k/math.sqrt(X.shape[1]))@B_
        o.append((s,D_.auc(f(Xr[~i]),f(Xf[~j])),(~i).sum()*(~j).sum()))
    return o
_m={}
def run(a):
    i,r,k=a; J=halves(*STD[r])[1]
    if r not in _m: g,c=F_(J); _m[r]=(g,[D_.feats(l) for _,l in c],[grams(l) for _,l in c],match(J,J))
    gr,Fr,Gr,_=_m[r]; t=load(i,r)[k] if i!="REAL" else halves(*STD[r])[0]; g,c=F_(t); Ff=[D_.feats(l) for _,l in c]; S=D_.Space(Fr+Ff); A=D_.loso(S(Fr),gr,S(Ff),g,S.fam,.3)
    if i=="REAL": B_=None
    else: gm,cm=F_(match(t,J)); Fm=[D_.feats(l) for _,l in cm]; S=D_.Space(Fr+Fm); B_=D_.loso(S(Fr),gr,S(Fm),gm,S.fam,.3)
    S=D_.Space([{(0,x):v for x,v in q.items()} for q in Gr+[grams(l) for _,l in c]]); q=lambda G:S([{(0,x):v for x,v in z.items()} for z in G]); C=lsq(q(Gr),gr,q([grams(l) for _,l in c]),g); return a,(A,B_,C)
if __name__=="__main__":
    ids=sys.argv[1:] or ["REAL"]+OURS; f=W/"det.pkl"; D=pickle.load(open(f,"rb")) if f.exists() else {}; t0=time.time()
    J=[(i,r,k) for i in ids for r in RS if i=="REAL" or FILE(i,r).exists() for k in range(1 if i=="REAL" else min(int(os.environ.get("DN",6)),FILE(i,r).read_text(encoding="utf8").count("@text")))]; M=defaultdict(list)
    with ProcessPoolExecutor(int(os.environ.get("PR",3))) as p: [M[a[0],a[1]].append(v) for a,v in p.map(run,J,chunksize=4)]
    D.update(M); pickle.dump(D,open(f,"wb")); print("## detectives,",VAR,round(time.time()-t0),"s   A battle's | B same places hidden | C written anew")
    for i in dict.fromkeys(["REAL"]+OURS+ids):
        if (i,RS[0]) in D: print(f"{i:14s}"+" | ".join((lambda q:f"{100*np.mean(q):5.1f} {[round(100*x) for x in q]}")([np.mean([D_.total(x[z]) for x in D[i,r]]) for r in RS]) if D[i,RS[0]][0][z] else "  -  " for z in range(3)))
