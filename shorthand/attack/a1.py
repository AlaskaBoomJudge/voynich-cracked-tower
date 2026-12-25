"""Recount from run1.json, known-answer test, fair yardstick; own fact code."""
import sys,json
sys.path[:0]=["shorthand","pixels","edges/fit"]
import numpy as np
from collections import Counter
from texts import *
from recipes import *
R=json.load(open("shorthand/run1.json")); s=np.array(json.load(open("shorthand/noise.json"))["noise"])
v=lambda k:np.array(R[k]["v"],float); Vh=lambda k:np.array(R[k]["half"],float)
names=[n for n,_ in G1]; ALL=CHOOSE+KEEP
VO=np.array([[v(f"V|main|{t}|{h}") for t in("ZL","IT")] for h in "123"])
def ins(x,lo,hi): d=np.maximum(np.maximum(lo-x,x-hi),0); return d<=s
def cnt(x,Q,drop=()):
    m=ins(x,np.nanmin(Q,0),np.nanmax(Q,0)); m[list(drop)]=False; return int(m.sum())
med=lambda n,W=CHOOSE:np.nanmedian([v(f"R|{n}|{b}") for b in W],0)
A=VO.reshape(-1,21)
c={n:cnt(med(n),A) for n in names}; print("recount best",sorted(c.items(),key=lambda a:-a[1])[:4],"plain",c["Unshortened"])
print("without line facts (of 19):",sorted([(cnt(med(n),A,(17,18)),n) for n in names])[-4:]); 
print("scribes without line facts:",[cnt(np.nanmean(VO[i],0),VO[[j for j in range(3) if j!=i]].reshape(-1,21),(17,18)) for i in range(3)])
print("single works, all recipes, own count (max per work):",{b:max((cnt(v(f'R|{n}|{b}'),A),n) for n in names) for b in ALL})
print("FAIR YARDSTICK two-scribe ranges:")
for i in range(3):
    Q=VO[[j for j in range(3) if j!=i]].reshape(-1,21); z=sorted([(cnt(med(n),Q),n) for n in names])[::-1]; print("  leave scribe",i+1,"scribe",cnt(np.nanmean(VO[i],0),Q),"best recipes",z[:3])
# also one scribe at a time: does any recipe fit one scribe well
for i in range(3): print("  against scribe",i+1,"alone: best",max((cnt(med(n),VO[i]),n) for n in names),"other scribes",[cnt(np.nanmean(VO[j],0),VO[i]) for j in range(3) if j!=i])
print("KNOWN ANSWER: range from works A,B,C under recipe r (two samples each); held-out work")
import itertools
def test(W,label):
    same=[];oth=[];rank=[];frag=[]
    for h in W:
        tr=[b for b in W if b!=h]
        for combo in itertools.combinations(tr,3):
            for r in names[1:]:
                Q=np.array([v(f"R|{r}|{b}") for b in combo]); a=cnt(v(f"R|{r}|{h}"),Q); o=np.array([cnt(v(f"R|{q}|{h}"),Q) for q in names if q!=r]); same.append(a); oth+=list(o); rank.append((o>=a).mean()); frag.append(cnt(v(f"R|Unshortened|{h}"),Q))
    same=np.array(same);oth=np.array(oth); print(" ",label,"same recipe: 5/50/95%",np.percentile(same,[5,50,95]),"| other recipes",np.percentile(oth,[5,50,95]),"| plain text",np.percentile(frag,[5,50,95]),"| share same >=13",(same>=13).mean().round(2),"| share same <=8",(same<=8).mean().round(2),"| other >=13",(oth>=13).mean().round(3),"| truth in top 5% of recipes",(np.array(rank)<=.05).mean().round(2))
test(CHOOSE,"their four choosing works"); test(["Egerton","Platearius","Scot","Bacon"],"four Latin prose"); test(ALL,"all seven")
# own facts
print("OWN CODE v theirs")
def ent(x): p=np.array(list(Counter(x).values()),float); p/=p.sum(); return -(p*np.log2(p)).sum()
def own(L,seed=5):
    r=np.random.default_rng(seed); W=[w for l in L for w in l[0]]; C=Counter(W); o={}
    t=" ".join(W)[:12000]; o[1]=ent(zip(t,t[1:]))-ent(t[:-1])
    P=[("F" if i==0 else "L" if i==len(w)-1 else "M",ch) for w in W if len(w)>1 for i,ch in enumerate(w)]; o[2]=ent([a for a,_ in P])+ent([b for _,b in P])-ent(P)
    l=np.array([len(w) for w in W]); o[3]=l.mean(); o[4]=l.std(); o[5]=len(C); o[6]=np.mean([x==1 for x in C.values()]); o[7]=sum(sorted(C.values())[-10:])/len(W)
    big={w for w in C if C[w]>=5}; al=set("".join(W)); 
    def nb(w):
        for i in range(len(w)):
            if w[:i]+w[i+1:] in big: return True
            if any(w[:i]+a+w[i+1:] in big for a in al if a!=w[i]): return True
        return any(w[:i]+a+w[i:] in big for i in range(len(w)+1) for a in al)
    o[12]=np.mean([nb(w) for w in C if C[w]==1])
    bl=[(l[0]) for l in L]; f=lambda q:sum(a==b for l in q for a,b in zip(l,l[1:]))
    ob=f(bl); ch=[]
    for _ in range(40): # shuffle words inside 250-word stretches (no edge strata: simpler than theirs)
        w2=[]; 
        for i in range(0,len(W),250): z=W[i:i+250]; w2+=[z[j] for j in r.permutation(len(z))]
        q=[];i=0
        for l_ in bl: q.append(w2[i:i+len(l_)]); i+=len(l_)
        ch.append(f(q))
    o[9]=np.log2((ob+1)/(np.mean(ch)+1))
    for k,pos,idx in((18,0,0),(19,-1,-1)):
        E=[l[0][pos][idx] for l in L if len(l[0])>2 and not l[1]]; M=[w[idx] for l in L if len(l[0])>2 and not l[1] for w in l[0][1:-1]]; pool=E+M
        d=lambda a,b:.5*sum(abs(a.count(c)/len(a)-b.count(c)/len(b)) for c in set(pool))
        nul=[]
        for _ in range(20): z=[pool[j] for j in r.permutation(len(pool))]; nul.append(d(z[:len(E)],z[len(E):]))
        o[k]=d(E,M)-np.mean(nul)
    return o
T={"V|main|ZL|1":vsample("ZL","1"),"V|main|ZL|2":vsample("ZL","2"),"V|main|IT|3":vsample("IT","3"),"S|Vienna 4135 (Latin, real marks)":scr("Vienna 4135 (Latin, real marks)")}
D=dict(G1)
for n in("Marks + 30 words + cuts","Cut to 2 letters"): T[f"R|{n}|Platearius"]=[pour(q) for q in spots(shorten(book("Platearius"),D[n]))]
for k,S in T.items():
    a=[own(q) for q in S]; m={i:np.mean([x[i] for x in a]) for i in a[0]}; print(" ",k," ".join(f"{i}:{m[i]:.3f}/{v(k)[i-1]:.3f}{'' if abs(m[i]-v(k)[i-1])<=2*s[i-1] else '*'}" for i in m))
