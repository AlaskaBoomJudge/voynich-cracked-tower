"""true model word -> written word in Markelov's program: how often is the copy the rarer one, and is it one sign away?"""
from practice import *
import json
P=json.load(open(ROOT/"direction/practice_copy.json"));L=[o for n,o in P if n=="skribe"]
e=np.mean([o["MAIN"]["ex"] for o in L]);se=np.mean([o["MAIN"]["se"] for o in L]);print(f"skribe: mean excess {100*e:.2f}, error per 18,410-word book {100*se:.2f}; words for z>2.6 in 80%: {18410*((2.6+.84)*se/e)**2:,.0f}")
sys.path[:0]=[str(R/"battle"),str(R/"copying"),str(R/"src")];markelov(1)
from ring import vs
REC=[];old=vs.Scribe.modify_chosen_word
def new(s,src,prev):
    w=old(s,src,prev);REC.append((enc("".join(src)),enc("".join(w))));return w
vs.Scribe.modify_chosen_word=new
tot=Counter()
for sd in range(5):
    REC.clear();b=markelov(9000+sd);C=Counter((st,w) for st,*_,L in b for l,_ in L for w in l);n=sum(len(l) for *_,L in b for l,_ in L)
    # REC runs in writing order: style A rounds first
    a=sum(len(l) for st,*_,L in b if st=="A" for l,_ in L);f=a/n
    for i,(x,y) in enumerate(REC):
        st="A" if i<f*len(REC) else "B";tot["all"]+=1
        if x==y:tot["same"]+=1;continue
        near=y in {V for V in [y] if len(x)==len(y) and sum(p!=q for p,q in zip(x,y))==1} or (abs(len(x)-len(y))==1 and any(max(x,y,key=len)[:j]+max(x,y,key=len)[j+1:]==min(x,y,key=len) for j in range(max(len(x),len(y)))))
        if near:
            tot["one sign"]+=1;p,q=C[st,x],C[st,y]-1;tot["rarer copy" if q<p else "commoner copy" if q>p else "tie"]+=1
print(dict(tot),"copy rarer share of non-ties",tot["rarer copy"]/(tot["rarer copy"]+tot["commoner copy"]))
