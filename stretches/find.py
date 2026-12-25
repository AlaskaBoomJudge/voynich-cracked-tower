from cliff2 import *
import re,json
F=lambda n:ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf",n)
KIND={"H":"plants","P":"jars","B":"bathing","S":"star list","A":"sky charts","Z":"zodiac","C":"circles","T":"text only"}
R=[]
for n,L in pages:
    m=meta.get(n,{}); ls=[[w for w in l if w] for l in L]; ls=[l for l in ls if l]; q=[w for l in ls for w in l]
    if len(q)>=30: R.append(dict(n=n,leaf=(re.match(r"f\d+",n) or [n])[0],k=m.get("I","?"),s=m.get("L","?"),h=m.get("H","?"),a=[w for l in ls[::2] for w in l],b=[w for l in ls[1::2] for w in l] or q[1::2],q=q))
E=np.array([f6[w] for r in R for w in r["q"]],float); mu,sd=E.mean(0),E.std(0); keep=sd>.05; z=lambda q:((np.mean([f6[w] for w in q],0)-mu)/np.where(keep,sd,1))[keep]
Z=np.array([z(r["q"]) for r in R]); ZA=np.array([z(r["a"]) for r in R]); ZB=np.array([z(r["b"]) for r in R]); N=np.array([len(r["q"]) for r in R],float); NA=np.array([len(r["a"]) for r in R],float); NB=np.array([len(r["b"]) for r in R],float); n=len(R)
D=lambda i,j:((Z[i]-Z[j])**2).mean()-1/N[i]-1/N[j]
J=np.array([np.nan]+[D(i,i-1) for i in range(1,n)]); far=np.mean([D(i,j) for i in range(n) for j in range(i) if i-j>1])
gr={"other side of the same leaf":[],"next leaf, same pictures, same style":[],"next leaf, same pictures, style changes":[],"pictures change, same style":[],"pictures change, style changes":[]}
for i in range(1,n):
    a,b=R[i-1],R[i]; k=("pictures change, " if a["k"]!=b["k"] else "next leaf, same pictures, ")+("same style" if a["s"]==b["s"] else "style changes")
    if a["leaf"]==b["leaf"] and a["k"]==b["k"]: k="other side of the same leaf"
    if "?" in (a["s"],b["s"]) and k.endswith("style changes"): continue
    gr[k].append(J[i])
print(n,"pages; any two pages",round(far,4))
for k,v in gr.items(): print(f"{k:45s}{len(v):4d} mean {np.mean(v):.4f} +- {np.std(v)/np.sqrt(len(v)):.4f}  relative to any two {np.mean(v)/far:.2f}")
# cuts made blind to pictures: best K stretches, K chosen by predicting the unseen half of every page
def dp(X,w,KM):
    cw=np.r_[0,np.cumsum(w)]; cx=np.vstack([np.zeros(X.shape[1]),np.cumsum(X*w[:,None],0)]); cs=np.r_[0,np.cumsum(w*(X**2).sum(1))]
    C=np.full((n+1,n+1),np.inf)
    for i in range(n): 
        j=np.arange(i+1,n+1); s=cx[j]-cx[i]; C[i,j]=cs[j]-cs[i]-(s**2).sum(1)/(cw[j]-cw[i])
    B=np.full((KM+1,n+1),np.inf); T=np.zeros((KM+1,n+1),int); B[0,0]=0
    for k in range(1,KM+1):
        M=B[k-1][:,None]+C; T[k]=M.argmin(0); B[k]=M.min(0)
    def cuts(k):
        o=[];j=n
        while k: j=T[k,j]; o.append(j); k-=1
        return o[::-1]
    return cuts
KM=90; ca,cb=dp(ZA,NA,KM),dp(ZB,NB,KM)
def ev(c,Xf,wf,Xt,wt):
    c=c+[n]; return sum((wt[i:j]*((Xt[i:j]-(Xf[i:j]*wf[i:j,None]).sum(0)/wf[i:j].sum())**2).sum(1)).sum() for i,j in zip(c,c[1:]))
sc=np.array([ev(ca(k),ZA,NA,ZB,NB)+ev(cb(k),ZB,NB,ZA,NA) for k in range(1,KM+1)]); K=int(sc.argmin())+1; print("best number of stretches",K,"; gain over one stretch",[(k,round(100*(1-sc[k-1]/sc[0]),1)) for k in (2,3,5,8,10,15,20,30,40,60,90)])
cf=dp(Z,N,KM); true=[i for i in range(1,n) if R[i]["k"]!=R[i-1]["k"]]; ab=[i for i in range(1,n) if R[i]["s"]!=R[i-1]["s"]]
for k in (6,10,K):
    c=[x for x in cf(k) if x]; near=lambda c,t,d:np.mean([min(abs(x-y) for y in t)<=d for x in c]); rnd=[near(rng.choice(np.arange(1,n),len(c),False),true,1) for _ in range(2000)]; rot=[near([(x+s-1)%(n-1)+1 for x in c],true,1) for s in range(1,n-1)]
    print(k,"stretches: cuts within 1 page of a change of pictures",round(near(c,true,1),2),"luck",round(np.mean(rnd),2),"p",round((1+sum(x>=near(c,true,1) for x in rnd))/2001,4),"rotated p",round((1+sum(x>=near(c,true,1) for x in rot))/(len(rot)+1),4),"| at an A/B or scribe change",round(near(c,[i for i in range(1,n) if R[i]['s']!=R[i-1]['s'] or R[i]['h']!=R[i-1]['h']],0),2)); print("  ",[f"{R[x]['n']}({KIND.get(R[x-1]['k'])}>{KIND.get(R[x]['k'])},{R[x-1]['s']}{R[x-1]['h']}>{R[x]['s']}{R[x]['h']})" for x in c])
out=[]
for k in (10,20,K):
    c=sorted(set([0]+list(cf(k))+[n])); S=[(i,j,int(N[i:j].sum())) for i,j in zip(c,c[1:])]; S.sort(key=lambda s:-s[2]); print(f"\n{k} stretches, longest:")
    for i,j,w in S[:7]:
        h=Counter(R[x]["h"] for x in range(i,j)); s=Counter(R[x]["s"] for x in range(i,j)); kd=Counter(KIND.get(R[x]["k"],"?") for x in range(i,j)); ws=Counter(q for x in range(i,j) for q in R[x]["q"]); print(f"  {R[i]['n']} to {R[j-1]['n']}: {j-i} pages, {w} words, {sum(v>=20 for v in ws.values())} words used 20+ times, scribe {dict(h)}, style {dict(s)}, {dict(kd)}"); out.append(dict(k=k,pages=[R[x]["n"] for x in range(i,j)],words=w))
json.dump(out,open("stretches/longest.json","w"),indent=0)
