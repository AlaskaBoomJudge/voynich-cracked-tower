import pickle
from clusters import *
names,S=pickle.load(open("tinyai/dig/signs.pkl","rb")); nm=lambda i:"|" if names[i]==" " else un(names[i])
print("== side by side again, leaving out doubtful spaces, doubtful signs, drawing gaps")
ok=np.array([not d["odd"] and not d["alt"] for d in D]); com=np.array([bool(d["comma"]) for d in D])
P=PP["next",1]
rawsep=[]
for a,b in P: rawsep.append(D[b]["comma"] and D[a]["comma"])
rawsep=np.array(rawsep); 
for name,v in(("Jackdaw dull out",r1),("dull+rarity out",r2),("chain dull out",ri)):
    v=center(np.clip(v,-3,4),pid)
    for lab,q in(("all",np.ones(len(P),bool)),("both words clean, no comma touching",ok[P[:,0]]&ok[P[:,1]]&~com[P[:,0]]&~com[P[:,1]]),("both touch a comma",rawsep)):
        a,m,zz=z(v,P[q],SP,200); print(f"  {name:18s} {lab:38s} n={q.sum()} link {a:+.3f} shuffled {m:+.3f} z {zz:.1f}")
q95=np.quantile(r1,.95); hot=r1>q95; pp=P[ok[P[:,0]]&ok[P[:,1]]&~com[P[:,0]]&~com[P[:,1]]]
sh=[(lambda h:(h[pp[:,0]]&h[pp[:,1]]).sum())(SP(hot.astype(float))>.5) for _ in range(300)]; print("  hot pairs (both in top 5%):",(hot[pp[:,0]]&hot[pp[:,1]]).sum(),"shuffled in page",np.mean(sh),"+-",np.std(sh))
print("== surprise ended words: spaces left out where the model was 95% sure")
X=[s for s in S if s[4]>=.95 and nm(s[3])=="|"]; ms=[s for s in X if s[2]!=s[3]]
L=defaultdict(int); pos=[]
cum=Counter(); tot=Counter()
for s in S: tot[D[s[0]]["n"],D[s[0]]["i"]]+=1
at={}; 
for k,s in enumerate(S): key=(D[s[0]]["n"],D[s[0]]["i"]); cum[key]+=1; at[s[0],s[1]]=cum[key]
def rem(s): key=(D[s[0]]["n"],D[s[0]]["i"]); return tot[key]-at[s[0],s[1]]
G=defaultdict(lambda:[0,0])
for s in X:
    if s[2]==s[3] and D[s[0]]["last"]: continue
    r=rem(s); b="0-4" if r<5 else "5-9" if r<10 else "10-19" if r<20 else "20+"; G["signs left to line end",b][0]+=s[2]!=s[3]; G["signs left to line end",b][1]+=1
    G["scribe",D[s[0]]["H"]][0]+=s[2]!=s[3]; G["scribe",D[s[0]]["H"]][1]+=1
    f="1-10" if at[s[0],s[1]]<=10 else "11+"; G["signs from line start",f][0]+=s[2]!=s[3]; G["signs from line start",f][1]+=1
    kind=D[s[0]]["I"]; G["kind",kind][0]+=s[2]!=s[3]; G["kind",kind][1]+=1
    if s[1]<len(D[s[0]]["w"]): t=len(D[s[0]]["w"])-s[1]; G["signs after the missing space",min(t,6)][0]+=1; G["signs after the missing space",min(t,6)][1]+=1
for k,v in sorted(G.items(),key=str): print("  ",k,v,f"{100*v[0]/v[1]:.2f}%")
# are the two halves real words?
known=lambda w,sh:ca[w]-cs[sh][w]>0
hv=[(D[s[0]]["w"][:s[1]],D[s[0]]["w"][s[1]:],D[s[0]]["sh"],s) for s in ms]; both=[h for h in hv if known(h[0],h[2]) and known(h[1],h[2])]; long=[h for h in hv if len(h[1])>=2]
print("  halves: both known words",len(both),"of",len(hv),"; second part 2+ signs:",len(long),"both known",sum(known(h[0],h[2]) and known(h[1],h[2]) for h in long))
# control: cut same-length words elsewhere at the same place
rng=np.random.default_rng(0); by=defaultdict(list)
for d in D: by[len(d["w"])].append(d)
c=[]
for h in long*5:
    d=by[len(h[0]+h[1])][rng.integers(len(by[len(h[0]+h[1])]))]; k=len(h[0]); c.append(known(d["w"][:k],d["sh"]) and known(d["w"][k:],d["sh"]))
print("  control, other words cut at the same place: both known",round(np.mean(c),3)," against",round(np.mean([known(h[0],h[2]) and known(h[1],h[2]) for h in long]),3))
hd=Counter(un(h[0][-1])+"|"+un(h[1][0]) for h in long); print("  join signs",hd.most_common(15))
print("== q followed by e (57 spots) and q followed by a tall sign")
W=[d for d in D if d["w"].startswith("qe")]; O=[d for d in D if d["w"].startswith("qo")]
print("  qe words",len(W),"qo words",len(O),"by scribe",{h:(sum(d["H"]==h for d in W),sum(d["H"]==h for d in O)) for h in"12345U"},"by kind",{h:(sum(d["I"]==h for d in W),sum(d["I"]==h for d in O)) for h in"HBSPTAC"})
print("  sign after qe:",Counter(un(d["w"][2:3]) for d in W).most_common(),"\n  sign after qo:",[(un(a),b) for a,b in Counter(d["w"][2:3] for d in O).most_common(8)])
kk=lambda d,x:known(x,d["sh"])
for lab,Y in(("qe+tall",[d for d in W if d["w"][2:3] in list("ktpfTKPF") and len(d["w"])>3]),("qe+other",[d for d in W if d["w"][2:3] and d["w"][2:3] not in "ktpfTKPF"]),("q+tall",[d for d in D if re.match("q[ktpfTKPF]",d["w"])])):
    if lab[:2]=="qe": R_={"qe>qo":lambda w:"qo"+w[2:],"qe>qok":lambda w:"qok"+w[2:],"qe>qoke":lambda w:"qoke"+w[2:],"drop q":lambda w:w[1:],"drop qe":lambda w:w[2:],"qe>oe":lambda w:"oe"+w[2:]}
    else: R_={"add o":lambda w:"qo"+w[1:],"drop q":lambda w:w[1:],"q>o":lambda w:"o"+w[1:],"q>y":lambda w:"y"+w[1:]}
    print("  ",lab,len(Y),"known elsewhere: as written",round(np.mean([kk(d,d["w"]) for d in Y]),2),{k:round(np.mean([kk(d,f(d["w"])) for d in Y]),2) for k,f in R_.items()},[(un(d["w"]),d["n"]) for d in Y[:14]],Counter(d["n"] for d in Y).most_common(4))
print("== when ZL and IT2a differ in one sign: which reading does Jackdaw (taught on ZL) prefer?")
T=np.load("tinyai/dig/tables.npz"); V=list(T["V"]); of={}; cur=None; t=0
for k,s in enumerate(S):
    n=D[s[0]]["n"]
    if n!=cur: cur=n;t=0
    of[k]=t;t+=1
A=defaultdict(list); B=defaultdict(list); cand=[]
for k,s in enumerate(S):
    z0=names[s[2]]; i0=s[6]
    if z0 in" ?" or D[s[0]]["odd"]: continue
    row=T[D[s[0]]["n"]][of[k]]
    if i0 and len(i0)==1 and i0 not in " ?-" and i0!=z0 and i0 in V: v=float(row[V.index(i0)]),float(row[V.index(z0)]); A[z0,i0].append(v[0]>v[1]); cand.append((np.log2(v[0]/v[1]),un(D[s[0]]["w"]),D[s[0]]["n"]+"."+str(locof[D[s[0]]["n"],D[s[0]]["i"]]),un(z0),un(i0)))
    elif i0==z0: B[z0].append(row)
print("  differing signs",sum(map(len,A.values())),"IT2a's sign preferred",round(np.mean([x for v in A.values() for x in v]),3))
ctl=sum(len(v)*np.mean([r[V.index(b)]>r[V.index(a)] for r in B[a]]) for (a,b),v in A.items())/sum(map(len,A.values())); print("  same pair of signs at places where both readings agree:",round(ctl,3))
print("  commonest",[(un(a),un(b),len(v),round(np.mean(v),2),round(float(np.mean([r[V.index(b)]>r[V.index(a)] for r in B[a]])),2)) for (a,b),v in sorted(A.items(),key=lambda x:-len(x[1]))[:12]])
print("  strongest leans to IT2a:",[(w,l,a+">"+b,round(float(x),1)) for x,w,l,a,b in sorted(cand,reverse=True)[:14]])
print("== last words nobody uses elsewhere: cut off, or two words in one?")
pre=defaultdict(set)
for d in D: pre[d["w"]].add(d["sh"])
allp=defaultdict(set)
for d in D:
    for k in range(1,len(d["w"])): allp[d["w"][:k]].add(d["sh"])
cl=[d for d in D if not d["odd"] and not d["alt"] and not d["comma"] and d["els"]==0]
for lab,f in(("last",lambda d:d["last"]),("last, no m",lambda d:d["last"] and d["w"][-1]!="m"),("middle",lambda d:not d["last"] and d["q"]>0),("first",lambda d:d["q"]==0)):
    out=[]
    for Ln in(4,5,6,7):
        Y=[d for d in cl if f(d) and len(d["w"])==Ln]; 
        out.append((len(Y),round(np.mean([len(allp[d["w"]]-{d["sh"]})>0 for d in Y]),2),round(np.mean([any(known(d["w"][:k],d["sh"]) and known(d["w"][k:],d["sh"]) for k in range(2,Ln-1)) for d in Y]),2),round(np.mean([known(d["w"][:-1],d["sh"]) for d in Y]),2),round(np.mean([known(d["w"][1:],d["sh"]) for d in Y]),2)))
    print("  ",lab,"length 4..7: (n, is the front of a known word, splits into two known words of 2+, known without last sign, without first sign)",out)
for Ln in(3,4,5,6,7): print("   length",Ln,"found nowhere else: ",{k:round(np.mean([d["els"]==0 for d in D if not d["odd"] and not d["alt"] and not d["comma"] and len(d["w"])==Ln and f(d)]),3) for k,f in(("first",lambda d:d["q"]==0),("mid",lambda d:0<d["q"]<d["nl"]-2),("last-1",lambda d:0<d["q"]==d["nl"]-2),("last",lambda d:d["last"]),("last no m",lambda d:d["last"] and d["w"][-1]!="m"))})
