"""b.py: (i) is the small first-word link special to the first word? same check with other words of the line as 'key'; which letters; (ii) i strokes of the whole first line against page width; (iii) the near miss: do the two halves learn the same table, and how many near misses does chance give."""
import sys,json; sys.path.insert(0,"lettersum/attack"); from a import *
def part1(ver):
    L=load(ver); rng=np.random.default_rng(2); g=lambda x,j:x["w"][j] if len(x["w"])>=5 and "U" not in x["why"][j] else None
    print(f"\n{ver}: letters of ONE word against number of words in the line (lines of 5 words and more), mean of 3 sheet splits")
    for nm,j in(("word 1",0),("word 2",1),("word 3",2),("3rd last",-3),("2nd last",-2),("last",-1)):
        key=[g(x,j) for x in L]; q=[Link(L,key,0,sd).test(150,rng) for sd in range(3)]; print(f"  {nm:9s} r {np.mean([x[0] for x in q]):+.3f} z {np.mean([x[1] for x in q]):+.2f} p {np.mean([x[2] for x in q]):.3f}")
    key=firstkey(L); K=Link(L,key); W=K.W; r=[]; sd=1/np.sqrt(len(W))
    for nm,v in [(f"first {a}",[w[0]==a for w in W]) for a in set(w[0] for w in W)]+[(f"last {a}",[w[-1]==a for w in W]) for a in set(w[-1] for w in W)]+[(f"count {a}",[w.count(a) for w in W]) for a in set("".join(W))]:
        if sum(map(bool,v))>=30: r.append((K.partial(v)/sd,nm))
    r.sort(key=lambda x:-abs(x[0])); print("  first word, strongest single letters (z):",", ".join(f"{b} {a:+.1f}" for a,b in r[:9]),f"| {len(r)} looked at")
    # one-letter reading: do lines whose first word has a sum-like letter really avoid short lines? low tail against high tail
    F=K.res(K.F); 
def part2(ver):
    L=load(ver); par=[];cur=None
    for i,x in enumerate(L):
        if x["top"] or i==0 or L[i-1]["p"]!=x["p"]: cur=dict(q=i,below=[]); par.append(cur)
        elif not x["end"] and len(x["w"])>1: cur["below"].append(len(x["w"]))
    par=[p for p in par if p["below"] and not any("U" in y for y in L[p["q"]]["why"])]; q=[L[p["q"]] for p in par]; w=["".join(x["w"]) for x in q]; S=np.array([a.count("i") for a in w]); sg=np.array([len(a) for a in w]); nw=np.array([len(x["w"]) for x in q]); b=ids([x["b"] for x in q]); pg=ids([x["p"] for x in q]); N=[np.array(p["below"]) for p in par]; mean=np.array([a.mean() for a in N])
    # width of the rest of the page: mean words per line in other paragraphs
    oth=np.array([np.mean(np.concatenate([N[k] for k in np.where(pg==pg[i])[0] if k!=i])) if (pg==pg[i]).sum()>1 else np.nan for i in range(len(N))])
    rng=np.random.default_rng(4); M=np.array([[(a<v).sum() for v in range(80)] for a in N]); ln=np.arange(len(N))
    def z(S,g,n=3000):
        o=M[ln,S].sum(); a=np.array([M[ln,S[X.permg(g,rng)]].sum() for _ in range(n)]); return f"overshoots {o}, chance {a.mean():.1f}, z {(a.mean()-o)/a.std():+.2f}, p {((a<=o).sum()+1)/(n+1):.4f}"
    cut=lambda v,k:np.digitize(v,np.quantile(v,np.arange(1,k)/k)); pc=lambda C:(lambda r:f"{np.corrcoef(r(S),r(mean))[0,1]:+.3f}")(lambda y:y-C@np.linalg.lstsq(C,y.astype(float),rcond=None)[0])
    print(f"\n{ver}: i strokes in the whole first line against lines below, {len(N)} paragraphs, {sum(map(len,N))} lines")
    for nm,g in(("section (as before)",b),("section + first line's words (6 classes)",ids(zip(b,cut(nw,6)))),("section + first line's letters (6 classes)",ids(zip(b,cut(sg,6)))),("inside the page",pg)): print("  swap in",nm,":",z(S,g))
    print("  link of i strokes with mean words below: section only",pc(dum(b)),"| + first line's words",pc(np.c_[dum(b),nw]),"| + words and letters",pc(np.c_[dum(b),nw,sg]),"| page and words",pc(np.c_[dum(pg),nw,sg]))
    m=~np.isnan(oth); C=dum(b); C=C[m]; R=lambda y:y[m]-C@np.linalg.lstsq(C,y[m].astype(float),rcond=None)[0]; print("  i strokes against words per line in OTHER paragraphs of the page (cannot be this line's key): r",round(np.corrcoef(R(S),R(oth))[0,1],3),"| own paragraph, same set",round(np.corrcoef(R(S),R(mean))[0,1],3))
    print("  other letters, count scaled to the same average as i (z, section swap):",end=" ")
    for c,k in Counter("".join(w)).most_common(14):
        v=np.array([a.count(c) for a in w]); v=np.minimum(np.round(v*S.mean()/v.mean()).astype(int),79); o=M[ln,v].sum(); a=np.array([M[ln,v[X.permg(b,rng)]].sum() for _ in range(400)]); print(f"{c} {(a.mean()-o)/a.std():+.1f}",end="; ")
    v=np.round(sg*S.mean()/sg.mean()).astype(int); print("ALL letters",z(v,b,1000)); v=np.round(nw*S.mean()/nw.mean()).astype(int); print("  number of WORDS in the first line instead of i strokes:",z(v,b,1000))
def part3():
    for v in("ZL","IT"):
        o=json.load(open(f"lettersum/out_{v}.json")); s,_=X.glob(v); c=[k for k in o["real"] if k.startswith("fit") and k.split("|")[1] in "012"]; A=np.array([[x[k] for k in c] for x in [o["real"]]+o["null"]]); z=(A-A[1:].mean(0))/A[1:].std(0); all_=list(o["real"]); B=np.array([[x[k] for k in all_ if not k.startswith("sec")] for x in [o["real"]]+o["null"]]); zb=(B-B[1:].mean(0))/B[1:].std(0)
        print(f"\n{v}: shuffled books with at least one of the 12 learned fit checks at z 2.2 or more: {(z[1:].max(1)>=2.2).mean():.2f}; with 3 or more at 2.0: {((z[1:]>=2.0).sum(1)>=3).mean():.3f}; the book has {(z[0]>=2).sum()} | any of {zb.shape[1]} odd and fit columns at 2.2 or more: {(zb[1:].max(1)>=2.2).mean():.2f}")
        for f in(1,2,3):
            T=o["more"][f"fit|2|{f}"]["T"]; R=s.rows(f,"fit"); S=[X.sums(s.F[f],R["r"],2,np.array(t[1])) for t in T]; print("  full sum",X.FORMS[f],": key words given the same place by the two halves' tables",round((S[0]==S[1]).mean(),2),"r",round(np.corrcoef(*S)[0,1],2))
    s,Z=X.glob("ZL"); 
    for w in(0,1):
        q=[]
        for sd in range(8):
            rng=np.random.default_rng(300+sd); r=X.plant(s,Z,2,2,w,0.,rng)
            if r is None: continue
            R=s.rows(2,"fit"); z,h,p,T=X.one(s,2,2,"fit",R,r[1][R["r"]],X.tables(s,2,2,"fit",R),rng); S=[X.sums(s.F[2],r[1][R["r"]],2,np.array(t[1])) for t in T]; q.append(((S[0]==S[1]).mean(),z))
        print("  planted full sum, page's first line,",("small","wide")[w],"sums: same place",[round(a,2) for a,_ in q],"raw score",[round(b,1) for _,b in q])
if __name__=="__main__":
    for v in("ZL","IT"): part1(v); part2(v)
    part3()
