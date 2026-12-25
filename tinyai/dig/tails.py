from base import *
def lines(src):
    out=[]
    for n,_ in PG:
        for loc,t in src.get(n,[]):
            W=words(t)
            for q,(w,raw,a,b) in enumerate(W): out.append(dict(n=n,loc=loc,i=loc,q=q,w=w,nl=len(W),last=q==len(W)-1,gapa=b=="|" and q<len(W)-1,H=meta[n].get("H"),sh=str(sheet(n)),comma=a==","))
    return out
rng=np.random.default_rng(0)
for lab,X in(("ZL",lines(ZL)),("IT2a",lines(IT))):
    print("==",lab)
    for p,f in(("middle",lambda d:0<d["q"]<d["nl"]-2 and not d["gapa"]),("last",lambda d:d["last"] and d["q"]>0),("before drawing",lambda d:d["gapa"])):
        Y=[d for d in X if f(d)]; al=Counter(d["w"] for d in Y if len(d["w"])==1); jo=Counter(d["w"][-1] for d in Y if re.search(r"(y|n)[a-zA-Z]$",d["w"]) and len(d["w"])>2); N=len(Y)/1000
        print(f"  {p:15s} words {len(Y)}; one-sign words {sum(al.values())/N:.1f} per 1000 {[(un(a),round(b/N,1)) for a,b in al.most_common(7)]}; one sign stuck on after a final y or n {sum(jo.values())/N:.1f} per 1000 {[(un(a),round(b/N,1)) for a,b in jo.most_common(7)]}")
    Y=[d for d in X if d["last"] and d["q"]>0 and "n" in d["w"][:-1]]; M=[d for d in X if not d["last"] and "n" in d["w"][:-1]]; print("  words with n not at the end: last",len(Y),"on",len({d["n"] for d in Y}),"pages; elsewhere",len(M),"of",sum(not d["last"] for d in X),"words; scribes",Counter(d["H"] for d in Y)); print("   ",[(un(d["w"]),d["n"]+"."+d["loc"]) for d in Y][:44])
    # is the line fuller? words in lines whose last word is run-together
    bad=lambda w:"y" in w[1:-1] or "n" in w[:-1]; T=defaultdict(list)
    for d in X: T[d["n"],d["i"]].append(d)
    a=[];b=[]
    for n in {d["n"] for d in X}:
        L=[(sum(len(un(d["w"]))+1 for d in v)-1,bad(v[-1]["w"]),len(v[-1]["w"])) for (m,_),v in T.items() if m==n and len(v)>4]
        if len(L)<6: continue
        mu=np.mean([x[0] for x in L]); a+=[x[0]-mu for x in L if x[1]]; b+=[x[0]-mu for x in L if not x[1] and x[2]>=5]
    print("  letters in the line against the page's average: lines ending run-together",round(np.mean(a),2),"n",len(a),"+-",round(np.std(a)/len(a)**.5,2),"; lines ending in another long word",round(np.mean(b),2),"n",len(b))
# n-less pages
W=defaultdict(list)
for d in D: W[d["n"]].append(d["w"])
v=sorted((sum(w[-1]=="n" for w in x)/len(x),n,len(x),meta[n].get("L")) for n,x in W.items() if len(x)>=50); print("pages with fewest words in -n",[(n,k,L,round(a,3)) for a,n,k,L in v[:8]]); q=[a for a,n,k,L in v if L=="A"]; print("style A median",np.median(q))
def lp(p,k): return (1-p)**k
mA=np.mean([w[-1]=="n" for d in D if d["L"]=="A" for w in[d["w"]]]); print("f27v: chance of none in",len(W["f27v"]),"words at the style A rate",mA.round(3),lp(mA,len(W["f27v"])))
nb=["f26v","f27r","f27v","f28r","f28v","f30r","f30v","f25r","f25v"]; print([(n,sum(w[-1]=="n" for w in W[n]),len(W[n])) for n in nb if n in W])
