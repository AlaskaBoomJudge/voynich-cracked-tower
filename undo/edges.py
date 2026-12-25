"""Are odd line edges changes to the START of the first word and to the END of the last word? And can they be undone? (owner's idea; quick) ZL, scribes 1-3."""
import sys; sys.path[:0]=["path","pixels"]
exec(open("path/path.py",encoding="utf8").read().split('if __name__')[0])
ok=lambda w:"?" not in w and len(w)>1
def js(a,b):
    A,B=sum(a.values()),sum(b.values()); r=0
    for k in set(a)|set(b): p,q=a[k]/A,b[k]/B; m=(p+q)/2; r+=(p*np.log2(p/m) if p else 0)/2+(q*np.log2(q/m) if q else 0)/2
    return 100*r
R=[]
for n,L in PG:
    H=(meta.get(n) or {}).get("H")
    if H not in ("1","2","3"): continue
    s=(meta[n].get("Q"),meta[n].get("B"))
    for l,t,e_ in L:
        if len(l)<5: continue
        for j,w in enumerate(l):
            if ok(w): R.append((H,s,"T1" if t and j==0 else "T" if t else "F" if j==0 else "S" if j==1 else "E" if j==len(l)-1 else "B" if j==len(l)-2 else "I",w))
N_={"F":"first word of a line","S":"second word","B":"last but one","E":"last word of a line","T1":"first word of a paragraph","T":"rest of a paragraph's top line"}
PT={"first sign":lambda w:w[0],"second sign":lambda w:w[1],"last but one":lambda w:w[-2],"last sign":lambda w:w[-1],"length":lambda w:min(len(w),9)}
print("1 WHICH PART OF THE WORD IS ODD? difference from inside words (0 = none; same-size luck taken off), mean of scribes 1-3")
for z in N_:
    o=[]
    for H in "123":
        I=[w for h,_,p,w in R if h==H and p=="I"]; X=[w for h,_,p,w in R if h==H and p==z]; o.append([js(Counter(map(f,X)),Counter(map(f,I)))-np.mean([js(Counter(f(I[i]) for i in rng.integers(len(I),size=len(X))),Counter(map(f,I))) for _ in range(20)]) for f in PT.values()])
    print(f"  {N_[z]:32s}"," | ".join(f"{k} {v:4.1f}" for k,v in zip(PT,np.mean(o,0))))
print("2 WHICH SIGNS? times as common as inside, all scribes")
for z,f in (("F",0),("T1",0),("E",-1)):
    X=Counter(w[f] for _,_,p,w in R if p==z); I=Counter(w[f] for _,_,p,w in R if p=="I"); a,b=sum(X.values()),sum(I.values()); q=sorted([((X[k]/a)/((I[k]+1)/b),k,100*X[k]/a) for k in X if X[k]>=15 or I[k]>200],reverse=True); print(f"  {N_[z]:28s}"," ".join(f"{k} x{r:.1f} ({s:.0f}%)" for r,k,s in q[:7]),"... rarer:"," ".join(f"{k} x{r:.1f}" for r,k,s in q[-5:]))
print("3 CAN IT BE UNDONE? For each odd edge sign the best single fix (drop it, or swap it for another sign) is learned on half the sheets, then judged on the other half.")
print("   Share of words that are real inside words (seen inside lines on OTHER sheets): as written -> fixed. Control: the same fixes on inside words that carry the same edge sign.")
sheets=sorted({s for _,s,_,_ in R},key=str)
for z,side in (("F",0),("T1",0),("E",1),("S",0)):
    flip=(lambda w:w[::-1]) if side else (lambda w:w); res=[];fx=Counter();ctl=[]
    for rep in range(6):
        p=rng.permutation(len(sheets)); a={sheets[i] for i in p[:len(sheets)//2]}
        I=Counter(flip(w) for _,s,q,w in R if q=="I" and s in a); tot=sum(I.values()); X=[flip(w) for _,s,q,w in R if q==z and s in a]; Y=[flip(w) for _,s,q,w in R if q==z and s not in a]; IY=[flip(w) for _,s,q,w in R if q=="I" and s not in a]
        ABC=[k for k,v in Counter(x[0] for x in I.elements()).items() if v>20]; Xc=Counter(x[0] for x in X); Ic=Counter(x[0] for x in I.elements()); rule={}
        for k,v in Xc.items():
            if v<8 or (v/len(X))/((Ic[k]+1)/tot)<1.3: continue
            ws=[x for x in X if x[0]==k]; sc=lambda f:np.mean([np.log((I[f(x)]+.1)/tot) for x in ws]); base=sc(lambda x:x)
            opt=[(sc(lambda x:x[1:]) ,"drop")]+[(sc(lambda x,c=c:c+x[1:]),c) for c in ABC if c!=k]; b=max(opt); rule[k]=b[1] if b[0]>base else None; fx[(k,rule[k])]+=1
        fix=lambda x:x if rule.get(x[0]) is None else x[1:] if rule[x[0]]=="drop" else rule[x[0]]+x[1:]
        t=[x for x in Y if rule.get(x[0])]; c=[x for x in IY if rule.get(x[0])]
        if not t: continue
        # weight control to the same mix of edge signs
        mt=Counter(x[0] for x in t); mc=Counter(x[0] for x in c); wt=lambda g:sum(mt[k]/len(t)*np.mean([g(x) for x in c if x[0]==k]) for k in mt if mc[k])
        res.append((len(t)/len(Y),np.mean([x in I for x in t]),np.mean([fix(x) in I for x in t]),wt(lambda x:x in I),wt(lambda x:fix(x) in I),np.mean([x in I for x in Y]),np.mean([fix(x) in I for x in Y]),np.mean([x in I for x in IY])))
    v=100*np.mean(res,0); print(f"  {N_[z]:28s} touched {v[0]:.0f}% of them: {v[1]:.0f}% -> {v[2]:.0f}%  | control {v[3]:.0f}% -> {v[4]:.0f}%  | all words there {v[5]:.0f}% -> {v[6]:.0f}% (inside words {v[7]:.0f}%)  fixes:"," ".join(f"{k}>{r}({n})" for (k,r),n in fx.most_common(9)))
