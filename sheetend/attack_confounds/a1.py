from base import *
print("== 1 rebuild"); T=toks(); show("three B groups",T)
for g in "PMS": show(g,toks(gs=g))
show("M+S only",toks(gs="MS"))
g2=lambda n:"M" if n=="f76r" else grp(n)
show("with f76r in bathing",toks(G=g2)); show(" M with f76r",toks(gs="M",G=g2))
print("== 2 who writes -aiin? rate by place, stars / bathing / plants")
def rt(lab,key):
    print(lab)
    for g in "SMP":
        c=defaultdict(list)
        for t in T:
            if t["g"]==g:c[key(t)].append(t["x"])
        print("  ",g," ".join(f"{k}:{np.mean(v):.2f}({len(v)})" for k,v in sorted(c.items(),key=lambda z:str(z[0])) if len(v)>7))
rt("place in line",lambda t:"0first" if t["pos"]==0 else "9last" if t["fromend"]==0 else "8next to last" if t["fromend"]==1 else "1second" if t["pos"]==1 else "5mid")
rt("line of paragraph",lambda t:"first" if t["ps"] else "last" if t["pe"] else "mid")
rt("words in line",lambda t:min(t["nw"]//3*3,15))
rt("line width / page's 90% width",lambda t:round(min(t["full"],1.3)*5)/5)
rt("last word: line width",lambda t:(round(min(t["full"],1.3)*5)/5) if t["fromend"]==0 else "other")
C={t:c for t,c in Counter(t["stem"] for t in T).items() if c>=25}; rt("stem",lambda t:t["stem"] if t["stem"] in C else "~rest")
print("== 3 take each confound out")
S5={g:[k for k,c in Counter(t["stem"] for t in T if t["g"]==g).items() if c>=5] for g in "PMS"}
pos=lambda t:[t["pos"]==0,t["pos"]==1,t["fromend"]==0,t["fromend"]==1,t["xpos"]]
par=lambda t:[t["ps"],t["pe"],min(t["pline"],6)]
wdt=lambda t:[t["nw"],t["full"],t["full"]**2,t["len"]]
crd=lambda t:[t["fromend"]==0,(t["fromend"]==0)*t["full"],t["xpos"],t["xpos"]**2,t["xpos"]**3]
stm=lambda t:[t["stem"]==s for s in S5[t["g"]]]
frc=lambda t:[t["frac"],t["frac"]**2]
siz=lambda t:[t["NL"]]
allc=lambda t:pos(t)+par(t)+wdt(t)+crd(t)+stm(t)+frc(t)
for k,f in dict(position=pos,paragraph=par,width=wdt,crowding=crd,stem=stm,height_on_page=frc,everything=allc,lines_on_page=siz).items(): show("minus "+k,T,resid(T,f))
for g in "MS": U=toks(gs=g); show("minus everything, "+g,U,resid(U,allc))
print("== subsets")
sub=lambda lab,q:show(lab,[t for t in T if q(t)])
sub("no first/last word of line",lambda t:t["pos"]>0 and t["fromend"]>0); sub("only not-last-2 words",lambda t:t["fromend"]>1); sub("no first line of paragraph",lambda t:not t["ps"]); sub("full lines (.85+)",lambda t:t["full"]>=.85)
sub("only qok-ain",lambda t:t["stem"]=="qok"); sub("only other stems",lambda t:t["stem"]!="qok"); sub("only bare/d stem",lambda t:t["stem"] in("","d"))
print("== 4 copying")
def firsts(k,key):
    o=[];last={}
    for t in T:
        a=(t["page"],key(t)); 
        if a not in last or (k is not None and t["line"]-last[a]>k): o.append(t)
        last[a]=t["line"]
    return o
show("same word seen in line/3 lines above: drop",firsts(3,lambda t:t["w"])); show("same stem in line/3 lines above: drop",firsts(3,lambda t:t["stem"])); show("each word once per page",firsts(None,lambda t:t["w"])); 
o=[];seen=set()
for t in T:
    a=(t["page"],t["line"])
    if a not in seen:o.append(t);seen.add(a)
show("one choice word per line",o); show("...from every third line",[t for t in o if t["line"]%3==0])
print("== 5 doubt")
P2=defaultdict(list)
for l in open("replication/IT2a-n.txt",encoding="latin-1"):
    m=re.match(r"<(f\w+)\.\d+\w*,.P\w>\s+(.*)",l)
    if not m: continue
    s=re.sub(r"<[-~]>",".",m[2]);s=re.sub(r"<.*?>","",s);s=re.sub(r"\[(.*?):.*?\]",r"\1",s);s=re.sub(r"@\d+;","*",s);s=re.sub(r"[{}'\s]","",s)
    for a,b in(("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): s=s.replace(a,b)
    P2[m[1]]+=[w for w in re.split("[.,]",s) if w]
def norm(w): return re.sub("ai+n$","aN",w)
conf=Counter();keep=[];by=defaultdict(list)
for t in T: by[t["page"]].append(t)
dis=defaultdict(Counter)
for n,Q in by.items():
    a=[(i,j,w) for i,l in enumerate(PG[n]) for j,w in enumerate(l[0])]; b=P2[n]; M={}
    for i,j,k in difflib.SequenceMatcher(None,[norm(w[2]) for w in a],[norm(w) for w in b],autojunk=False).get_matching_blocks():
        for d in range(k): M[a[i+d][:2]]=b[j+d]
    for t in Q:
        w=M.get((t["line"],t["pos"]))
        if w is None: conf[(t["x"],"unmatched")]+=1
        else:
            y=F["ain"](w); y=y[0][0] if y else "other i-count"; conf[(t["x"],y)]+=1; dis[n][(t["x"],y)]+=1
            if y==t["x"]: keep.append(t)
print("ZL x -> IT2a",dict(conf)); show("only words both readers read alike",keep)
print("disagreeing pages",{n:{str(k):v for k,v in c.items() if k[0]!=k[1]} for n,c in dis.items() if sum(v for k,v in c.items() if k[0]!=k[1])>=3})
show("no '?' in word",[t for t in T if "?" not in t["w"]])
print("== 6 leave one out")
for g,gs in(("PMS",None),("S",None)):
    U=toks(gs=g)
    for k in("sheet","page"):
        R=[]
        for v in sorted({t[k] for t in U},key=str):
            V=[t for t in U if t[k]!=v]; P=pages(V,resid(V)); e=exact(P,samples=40000); R.append((round(e[1],4),v if k=="page" else v[1],round(like(P)["sheet"],3)))
        R.sort(); print(g,"without one",k,"p lowest",R[:3],"highest",R[-6:],"n p<.05:",sum(r[0]<.05 for r in R),"/",len(R))
V=[t for t in T if t["page"] not in("f75r","f75v","f116r")]; show("without f75r f75v f116r",V)
V=[t for t in T if t["sheet"][1] not in("M1","T1")]; show("without sheets M1 T1",V)
