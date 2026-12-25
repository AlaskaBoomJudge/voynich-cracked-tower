"""Run-together words at line ends: plain counts, no model. A word 'has an inner y' if y stands inside it (not first, not last): y nearly always ends words."""
import pickle
from base import *
names,S=pickle.load(open("tinyai/dig/signs.pkl","rb")); sheets=np.unique([str(d["sh"]) for d in D],return_inverse=True)[1]; rng=np.random.default_rng(3)
print("model spots: share of near-certain spaces left out, by length of what follows (up to the next space)")
nxt={}
for r,d in enumerate(D):
    if r+1<len(D) and D[r+1]["n"]==d["n"] and D[r+1]["i"]==d["i"]: nxt[r]=r+1
G=defaultdict(lambda:[0,0])
for s in S:
    if s[4]<.95 or names[s[3]]!=" ": continue
    r=s[0]; w=D[r]["w"]
    if s[2]==s[3]:
        if r not in nxt: continue
        e=nxt[r]; t=len(D[e]["w"]); k=0
    else: e=r; t=len(w)-s[1]; k=1
    pl="line end" if D[e]["last"] else "before drawing" if D[e]["gapa"] else "middle"
    G[pl,min(t,6)][0]+=k; G[pl,min(t,6)][1]+=1
for t in range(1,7): print("  followed by",t,{p:(G[p,t][0],G[p,t][1],f"{100*G[p,t][0]/max(1,G[p,t][1]):.1f}%") for p in("middle","line end","before drawing")})
def tests(Dx,lab):
    inner=lambda w:any(c=="y" for c in w[1:-1]); innern=lambda w:"n" in w[:-1]; 
    print("==",lab)
    pls=[("first",lambda d:d["q"]==0),("middle",lambda d:0<d["q"]<d["nl"]-2 and not d["gapa"]),("last but one",lambda d:0<d["q"]==d["nl"]-2),("last",lambda d:d["last"] and d["q"]>0),("before drawing gap",lambda d:d["gapa"])]
    for k,f in pls:
        Y=[d for d in Dx if f(d) and "?" not in d["w"]]; a=sum(inner(d["w"]) for d in Y); b=sum(innern(d["w"]) for d in Y); m=np.mean([len(d["w"]) for d in Y])
        print(f"  {k:18s} words {len(Y)} mean length {m:.2f}; inner y {a} = {1000*a/len(Y):.1f} per 1000; n not at the end {b} = {1000*b/len(Y):.1f} per 1000; by scribe",{h:f"{1000*np.mean([inner(d['w']) or innern(d['w']) for d in Y if d['H']==h]):.0f}" for h in"123"})
if __name__=="__main__": tests(D,"ZL, every doubtful space (comma) counted as a space")
# same with commas joined
J=[]
for d in D:
    z=d["raw"]; 
    if J and J[-1]["n"]==d["n"] and J[-1]["i"]==d["i"] and d["cb"] if "cb" in d else False: pass
def lines(src,commasep):
    out=[]
    for n,_ in PG:
        for loc,t in src.get(n,[]):
            t2=t if commasep else t.replace(",","")
            W=words(t2)
            for q,(w,raw,a,b) in enumerate(W): out.append(dict(n=n,i=loc,q=q,w=w,nl=len(W),last=q==len(W)-1,gapa=b=="|" and q<len(W)-1,H=meta[n].get("H"),sh=sheet(n)))
    return out
tests(lines(ZL,False),"ZL, doubtful spaces joined"); IL=lines(IT,True); tests(IL,"IT2a")
# doubtful spaces by place
c=Counter();t=Counter()
for n,_ in PG:
    for loc,tx in ZL[n]:
        s=[x for x in re.sub(r"\[[^\]]*\]|<[^>]*>","",tx.replace("<->",".")) if x in ".,"]
        for k,x in enumerate(s): p=min(len(s)-1-k,4); t[p]+=1; c[p]+=x==","
print("share of spaces ZL marks doubtful, by spaces left to line end:",{p:f"{100*c[p]/t[p]:.1f}%" for p in sorted(t)})
# sheet bootstrap for last vs middle, both signs, length-matched
bad=lambda w:"y" in w[1:-1] or "n" in w[:-1]
for lab,X in(("ZL",D),("IT2a",IL)):
    sh=np.unique([str(d["sh"]) for d in X],return_inverse=True)[1]; ns=sh.max()+1; A=np.zeros((ns,2,14,2))
    for d,s in zip(X,sh):
        if d["q"]==0 or d["gapa"] or "?" in d["w"] or (d["q"]==d["nl"]-2): continue
        A[s,int(d["last"]),min(len(d["w"]),13)]+= (bad(d["w"]),1)
    def rr(a): 
        a=a.sum(0); L=[k for k in range(14) if a[0,k,1]>0 and a[1,k,1]>0]; e=sum(a[1,k,1]*a[0,k,0]/a[0,k,1] for k in L); return a[1,:,0].sum(),e,a[1,:,0].sum()/e
    v=[rr(A[rng.integers(ns,size=ns)])[2] for _ in range(1000)]; print(lab,"last words with inner y or n, against middle words of the same length: seen, expected, ratio",[round(float(x),2) for x in rr(A)],"sheet range",np.percentile(v,[2.5,97.5]).round(2))
# what follows the inner y / n
c={k:Counter() for k in("middle","last")}
for d in D:
    for k,x in enumerate(d["w"][:-1]):
        if k and x in "yn": c["last" if d["last"] else "middle"][un(d["w"][k+1:])]+=1
for k in c: print(k,sum(c[k].values()),c[k].most_common(16))
# how much of the 'nobody else uses it' excess at line ends is this?
cl=[d for d in D if not d["odd"] and not d["alt"] and not d["comma"] and 4<=len(d["w"])<=8]
for lab,f in(("last",lambda d:d["last"]),("middle",lambda d:0<d["q"]<d["nl"]-2)):
    Y=[d for d in cl if f(d)]; U=[d for d in Y if d["els"]==0]; print(lab,len(Y),"unknown",round(len(U)/len(Y),3),"of all: unknown with inner y/n",round(np.mean([d["els"]==0 and bad(d["w"]) for d in Y]),3),"unknown ending m",round(np.mean([d["els"]==0 and d["w"][-1]=="m" for d in Y]),3),"unknown other",round(np.mean([d["els"]==0 and d["w"][-1]!="m" and not bad(d["w"]) for d in Y]),3)); print("   others e.g.",[un(d["w"]) for d in U if d["w"][-1]!="m" and not bad(d["w"])][::9][:30])
