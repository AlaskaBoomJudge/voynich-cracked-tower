import sys; sys.path.insert(0,"squeeze/attack")
from my_scores import S as MY
from groups import *
from scipy import stats
A,P=load(); q=json.load(open("squeeze/attack/keys.json")); rng=np.random.default_rng(5); EXTRA={186}
def boot(f,V,n=2000):
    by=defaultdict(list); [by[d["p"]].append(d) for d in V]; pp=list(by.values()); o=[]
    for _ in range(n):
        try: o.append(f([d for i in rng.integers(0,len(pp),len(pp)) for d in pp[i]]))
        except Exception: pass
    return np.nanpercentile(o,[2.5,97.5]).round(2).tolist()
mean=lambda V:np.mean([d["g"] for d in V])
R=[dict(P[i],G=g,e=MY[k],k=k+1,i0=i) for k,(i,g) in enumerate(q)]
print("1. MY BLIND SCORES: tight / in between / clear; cannot judge")
for g in("a","d","d2","f_last","c_short","c","b"):
    v=[r for r in R if r["G"]==g]; u=[r for r in v if r["e"]!="X" and r["k"] not in EXTRA]; print(f"  {g:8s} judged {len(u)} of {len(v)}",[round(np.mean([r['e']==t for r in u]),2) for t in "012"],"code gap mean %.2f median %.2f"%(mean(u),np.median([r['g'] for r in u])))
U0=[r for r in R if r["e"]!="X" and r["k"] not in EXTRA]; print("  my score vs code gap, rank link",round(stats.spearmanr([int(r['e']) for r in U0],[r['g'] for r in U0])[0],2),{t:round(np.mean([r['g'] for r in U0 if r['e']==t]),2) for t in "012"})
f=lambda V:np.mean([r["e"]!="0" for r in V if r["G"]=="a"])-np.mean([r["e"]!="0" for r in V if r["G"]=="d"]); print("  not tight, a minus d",round(f(U0),2),boot(f,U0))
K=json.load(open("squeeze/eye_keys.json")); from eye_scores import BLIND
old={tuple(k):e for k,e in zip(K["blind"],BLIND)}; t=[(old[(r["p"],r["loc"],r["j"])],r["e"]) for r in R if (r["p"],r["loc"],r["j"]) in old]; t2=[x for x in t if "X" not in x]; print("  same crop scored by both:",len(t2),"same score",np.mean([a==b for a,b in t2]).round(2),Counter(t))
print("  a, d scored 1-2 by both looks:",)
C,E=pickle.load(open("squeeze/checked.pkl","rb")); ck={(d["p"],d["loc"],d["j"]) for d in C}
print("2. FAIR GROUPS (checked places; b, c from the full set by same two signs)")
ln=lambda d:len(A[d["li"]]["W"][d["q"]+1][0]) if d["cut"] else len(d["tail"])
def strat(V,g1,g2):
    s=w=0; m=defaultdict(lambda:defaultdict(list)); [m[d["c"],d["nx"]][d["grp"]].append(d["g"]) for d in V]
    for k in m.values():
        a,b=k[g1],k[g2]
        if a and b: n=len(a)*len(b)/(len(a)+len(b)); s+=n*(np.mean(a)-np.mean(b)); w+=n
    return s/w
for g in("d","d2","c"): print("  same two signs exactly: a minus",g,round(strat(C,"a",g),3),boot(lambda V:strat(V,"a",g),C))
print("  same two signs: d minus d2",round(strat(C,"d","d2"),3),boot(lambda V:strat(V,"d","d2"),C))
a=[d for d in C if d["grp"]=="a"]
for lab,h in(("tail 1 sign",lambda k:k==1),("2 signs",lambda k:k==2),("3+",lambda k:k>2)): 
    x=[d for d in a if h(ln(d))]; y=[d for d in P if d["grp"]=="c" and h(ln(d))]; z=[d for d in P if d["grp"]=="f" and d["c"] in "yn" and d["q"]==d["n"]-2 and h(ln(d))]; dd=[d for d in C if d["grp"]=="d" and h(ln(d))]
    print("  ",lab,"| joined end %.2f (%d)"%(mean(x),len(x)),"| joined middle %.2f (%d)"%(mean(dd),len(dd)),"| last space, clear %.2f median %.2f (%d)"%(mean(y),np.median([d['g'] for d in y]),len(y)),"| last space, doubtful %.2f (%d)"%(mean(z),len(z)))
print("3. EDGE AND GUTTER: right edge is the outer edge on r pages, the gutter on v pages")
for s in "rv":
    side=lambda d:re.sub(r"\d+$","",d["p"])[-1]==s; X=[d for d in C if side(d)]; m={g:(len([1 for d in X if d["grp"]==g]),round(mean([d for d in X if d["grp"]==g]),2)) for g in "adcb"}
    lw=[];mw=[]
    for o in A:
        if re.sub(r"\d+$","",o["p"])[-1]!=s or len(o["W"])<5: continue
        k=np.cumsum([0]+[len(x[0]) for x in o["W"]]); w=o["en"]-o["st"]
        for ch in "ody":
            i=np.array([x==ch for x in o["w"]]); l=np.arange(len(w))>=k[-2]; md=(np.arange(len(w))>=k[1])&(np.arange(len(w))<k[-3]); lw+=list(w[i&l]-NSm[ch]) if 0 else [(ch,z) for z in w[i&l]]; mw+=[(ch,z) for z in w[i&md]]
    r=np.average([np.mean([z for c,z in lw if c==ch])/np.mean([z for c,z in mw if c==ch]) for ch in "ody"])
    Q=[d for d in P if d["cut"] and d["grp"] in("b","c","sp","sp_last") and d["n"]>=6 and d["q"]>0 and side(d)]; l=mean([d for d in Q if d["q"]==d["n"]-2]); mm=mean([d for d in Q if d["q"]<d["n"]-3]); print(" ",s,m,"| sign widths (o,d,y) in the last word / middle %.3f"%r,"| last space / middle space %.2f/%.2f = %.2f"%(l,mm,l/mm))
print("4. WHICH PLACES ARE USED"); al=[d for d in P if d["grp"]=="a"]; print("  a: placed",len(al),"kept",len(a),"by scribe placed",Counter(meta[d["p"]].get("H") for d in al),"kept",Counter(meta[d["p"]].get("H") for d in a),"tail lengths dropped",Counter(min(ln(d),3) for d in al if (d["p"],d["loc"],d["j"]) not in ck),"kept",Counter(min(ln(d),3) for d in a))
print("5. ROOM: is the excess gone where the line was not under pressure? (whole ZL text)")
L=[];cur=None
for x in open("data/raw/zl/ZL3b-n.txt",encoding="latin-1"):
    m=re.match(r"<(f\w+)\.(\w+),(.)(\w)(\w?)>\s*(.*)",x)
    if m and m[4]=="P": L.append((m[1],"<$>" in m[6],words(m[6])))
nl=defaultdict(list); [nl[p].append(sum(len(w[0]) for w in W)) for p,e,W in L]
def rows(L):
    o=[]
    for p,e,W in L:
        n=len(W)
        for i,(w,_,x,y) in enumerate(W):
            l=i==n-1
            if i==0 or (not l and (x=="|" or y=="|")) or l and x=="|": continue
            k=inner(w); o.append(dict(p=p,l=l,j=k is not None,s=i and W[i-1][0][-1:] in("y","n") and k is None,len=len(w),t=len(w)-k-1 if k is not None else len(w)))
    return o
def rate(o,l):
    a=sum(r["j"] for r in o if r["l"]==l); b=sum(bool(r["s"]) for r in o if r["l"]==l); return a,a+b
def ratio(o): a,n=rate(o,True); b,m=rate(o,False); return (a/n)/(b/m)
part={"line is not the paragraph's last":[x for x in L if not x[1]],"paragraph's last line":[x for x in L if x[1]],"last line, under 60% of page's usual length":[x for x in L if x[1] and sum(len(w[0]) for w in x[2])<.6*np.median(nl[x[0]])],"last line, 60% or more":[x for x in L if x[1] and sum(len(w[0]) for w in x[2])>=.6*np.median(nl[x[0]])]}
T={}
for k,v in part.items(): o=rows(v); T[k]=o; a1,n1=rate(o,True); b1,m1=rate(o,False); print(f"  {k:46s} lines {len(v):4d} end joined {a1}/{n1} = {100*a1/n1:.1f}%  middle {b1}/{m1} = {100*b1/m1:.1f}%  ratio {ratio(o):.1f}",boot(ratio,o,800))
k=list(part); al=T[k[0]]; mid=[r for o in T.values() for r in o if not r["l"]]
g=lambda o:(lambda x:x[0]/x[1])(rate(o,True)); print("  Fisher: end joined, short last lines against ordinary lines",stats.fisher_exact([[rate(T[k[2]],True)[0],rate(T[k[2]],True)[1]-rate(T[k[2]],True)[0]],[rate(T[k[0]],True)[0],rate(T[k[0]],True)[1]-rate(T[k[0]],True)[0]]])[1].round(3))
print("6. SHORT PIECES: joined share given the piece's length, end against middle"); O=[r for v in(T[k[0]],T[k[1]]) for r in v]
E1=0;tot=0
for t in range(1,6):
    c=lambda l:[r for r in O if r["l"]==l and min(r["t"],5)==t and (r["j"] or r["s"])]; m,e=c(False),c(True); pm=np.mean([r["j"] for r in m]); pe=np.mean([r["j"] for r in e]); E1+=pm*len(e); tot+=len(e); print(f"  length {t}{'+' if t==5 else ''}: middle {100*pm:.1f}% of {len(m)}, end {100*pe:.1f}% of {len(e)}")
print("  joined at the end expected if only the length mix differed: %.1f%%, seen %.1f%%, middle %.1f%%"%(100*E1/tot,100*rate(O,True)[0]/rate(O,True)[1],100*rate(O,False)[0]/rate(O,False)[1]))
