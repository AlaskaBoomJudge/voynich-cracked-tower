import sys;sys.path.insert(0,"leaf58/attack")
from lib import *
rng=np.random.default_rng(1)
two=lambda w:len(re.findall("[ao][lr]",w))>1
S={"al":lambda w:"al" in w,"ly$":lambda w:w.endswith("ly"),"aly$":lambda w:w.endswith("aly"),"ar":lambda w:"ar" in w,"ed":lambda w:"ed" in w,"^qo":lambda w:w.startswith("qo"),"2+":two}
r=lambda ws,h:100*np.mean([h(w) for w in ws])
print("1. RECOUNT")
for nm,a in (("ZL",("ZL",{})),("IT",("IT",{})),("ZL uncertain spaces joined",("ZL",dict(joincomma=True))),("ZL second alternatives",("ZL",dict(alt=1)))):
    T,O=load(a[0],**a[1]); R=runs(T); print(nm,len(fl(T["f58r"])),len(fl(T["f58v"])))
    for k,h in S.items(): print("  %-5s front %.1f back %.1f |"%(k,r(fl(T["f58r"]),h),r(fl(T["f58v"]),h)),{x:round(r(flat(R[x]),h),1) for x in("A1","S3","B2herb","B2bath","H4","H5")})
    pg=sorted([(round(r(fl(T[n]),S["al"]),1),n,len(fl(T[n]))) for n in T if len(fl(T[n]))>=100],reverse=True)[:5]; print("  top pages 100+",pg,"| highest run by group",{k:round(max(r(b,S["al"]) for b in v),1) for k,v in R.items()})
print("\n2. FIRM")
def ft(ws):
    n=len(ws);F=Counter()
    for w in ws:
        F["w "+w]+=1;F["s "+w[:2]]+=1;F["e "+w[-2:]]+=1
        for a,b in zip("^"+w,w+"$"):F["p "+a+b]+=1
    return {k:v/n for k,v in F.items()}
def firm(x,y,R):
    o={}
    for k in {k for z in [x,y]+R for k in z}:
        q=[z.get(k,0) for z in R];a,b=x.get(k,0),y.get(k,0)
        if min(a,b)>max(q): o[k]=1
        elif max(a,b)<min(q): o[k]=-1
    return o
for vn,keep in(("all",lambda w:1),("no al-words",lambda w:"al" not in w),("no al/ar-words",lambda w:"al" not in w and "ar" not in w)):
    for gr in("A1","S3"):
        o=[]
        for f in("ZL","IT"):
            T,_=load(f);R=runs(T); F=lambda ws:[w for w in ws if keep(w)]; B=[ft(F(b)) for b in R[gr]]; o.append(firm(ft(F(fl(T["f58r"]))),ft(F(fl(T["f58v"]))),B))
            if f=="ZL": ch=[len(firm(B[i],B[i+1],B[:i]+B[i+2:])) for i in range(len(B)-1)]
        K=[k for k in o[0] if o[1].get(k)==o[0][k]]; print(vn,gr,"firm both readings",len(K),"chance mean %.1f max %d"%(np.mean(ch),max(ch)),[("+" if o[0][k]>0 else "-")+k for k in K] if vn!="all" else "")
print("\n7. STEADINESS")
for f in("ZL","IT"):
    T,_=load(f); x=[];s=[];p=[];l=[];c=0;pos=[]
    for n in LEAF:
        for i,(q,top) in enumerate(T[n]):
            c+=top
            for j,w in enumerate(q):
                if "?" in w: continue
                x.append("al" in w);s.append(n);p.append(c);l.append((n,i));pos.append(0 if j==0 else 2 if j==len(q)-1 else 1)
    x=np.array(x,float)
    def chi(x,lab): u=np.unique([str(a) for a in lab],return_inverse=True)[1];m=np.bincount(u);return lambda y:((np.bincount(u,y)-m*x.mean())**2/m).sum()
    for nm,lab in(("side",s),("paragraph",p),("line",l),("place",pos)):
        h=chi(x,lab); a=h(x); print(f,nm,"p %.3f"%((1+sum(h(rng.permutation(x))>=a-1e-9 for _ in range(4000)))/4001),end="; ")
    print()
for d in(5,7,9,10,12):
    a=rng.binomial(377,.323+d/200,20000)/377;b=rng.binomial(373,.323-d/200,20000)/373; print("true change",d,"points: found (5%% level) %.0f%% of the time"%(100*np.mean(abs(a-b)>1.96*np.sqrt(.323*.677*(1/377+1/373)))))
print("\n8. NEW WORDS")
for f in("ZL","IT"):
    T,O=load(f); own=defaultdict(Counter);tot=Counter()
    for P in(T,O):
        for n in P:
            for w in fl(P[n]): own[(re.match(r"f\d+",n) or [n])[0]][w]+=1;tot[w]+=1
    nw=lambda w,n:tot[w]==own[(re.match(r"f\d+",n) or [n])[0]][w]
    for nm,ns in(("leaf",LEAF),("front",LEAF[:1]),("back",LEAF[1:]),("A1",[n for n in T if g(n)=="A1"]),("S3",[n for n in T if g(n)=="S3"])):
        v=[(w,nw(w,n)) for n in ns for w in fl(T[n])]; print(f,nm,"new %.0f%%, al-words %.0f%%, others %.0f%%"%tuple(100*np.mean([z for w,z in v if c(w)]) for c in(lambda w:1,lambda w:"al" in w,lambda w:"al" not in w)))
print("\nside change in qo, leaves 250+ words a side")
T,_=load(); d=sorted([(round(abs(r(fl(T[n]),S["^qo"])-r(fl(T[n[:-1]+"v"]),S["^qo"])),1),n) for n in T if n.endswith("r") and n[:-1]+"v" in T and min(len(fl(T[n])),len(fl(T[n[:-1]+"v"])))>250],reverse=True); print(len(d),d[:5])
