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
# picture
CUT=[x for x in cf(10) if x]; W=2300; im=Image.new("RGB",(W,1960),(18,18,20)); d=ImageDraw.Draw(im); d.text((40,20),"How different is each page from the page before it?",font=F(42),fill="white")
d.text((40,80),"High = a big jump. The dashed line is how different two pages picked anywhere in the book usually are. White lines: where the spelling alone, blind to the pictures, cuts the book into 10 stretches.",font=F(23),fill=(195,195,200))
CO={"A":(238,107,166),"B":(90,205,102),"?":(150,150,155)}; x=40
for s,t in(("A","style A page"),("B","style B page"),("?","style not marked")): d.ellipse((x,128,x+16,144),fill=CO[s]); d.text((x+24,120),t,font=F(23),fill="white"); x+=230
rows=4; per=-(-n//rows); top=np.nanpercentile(J,98.5)
for r in range(rows):
    y0=190+r*440; h=300; st=(W-80)/per; X=lambda i:40+(i-r*per+.5)*st; Y=lambda v:y0+60+h-min(max(v,0),top)/top*h
    I=range(r*per,min(n,(r+1)*per)); i=I[0]
    while i<=I[-1]:
        j=i
        while j+1<=I[-1] and R[j+1]["k"]==R[i]["k"]: j+=1
        d.rectangle((X(i)-st/2+1,y0+30,X(j)+st/2-1,y0+60+h),fill=(30,30,36)); t=KIND.get(R[i]["k"],"?")
        if d.textlength(t,font=F(21))<(j-i+1)*st: d.text((X(i)-st/2+4,y0),t,font=F(21),fill=(215,215,220))
        i=j+1
    for x in range(40,W-40,18): d.line((x,Y(far),x+9,Y(far)),fill=(130,130,138),width=2)
    for c in CUT:
        if c in I: d.line((X(c)-st/2,y0+24,X(c)-st/2,y0+62+h),fill="white",width=4)
    p=[(X(i),Y(J[i])) for i in I if i]; d.line(p,fill=(120,150,190),width=3,joint="curve")
    for i in I:
        if i: d.ellipse((X(i)-6,Y(J[i])-6,X(i)+6,Y(J[i])+6),fill=CO.get(R[i]["s"],CO["?"]))
        if (i-I[0])%5==0: d.text((X(i),y0+66+h),R[i]["n"],font=F(18),fill=(160,160,165),anchor="ma")
im.save("pixels/line.png")
# below the page: pieces of about 40 words, never crossing a page. Do blind cuts prefer page turns?
S=[]
for r in R:
    ls=[l for l in dict((a,b) for a,b in pages)[r["n"]]]; ls=[[w for w in l if w] for l in ls]; ls=[l for l in ls if l]; t=max(1,round(len(r["q"])/40)); c=np.cumsum([len(l) for l in ls]); g=np.minimum(((c-1)*t//c[-1]),t-1)
    for u in range(t):
        q=[l for l,x in zip(ls,g) if x==u]; w=[x for l in q for x in l]
        if len(w)>=12: S.append((r,w))
Zs=np.array([z(w) for _,w in S]); Ns=np.array([len(w) for _,w in S],float); m_=len(S); ds=lambda i,j:((Zs[i]-Zs[j])**2).mean()-1/Ns[i]-1/Ns[j]
g2={"next piece, same page":[],"across to the other side of the leaf":[],"across to a new leaf, same pictures and style":[]}; two=[]
for i in range(1,m_):
    a,b=S[i-1][0],S[i][0]
    if a is b: g2["next piece, same page"].append(ds(i,i-1))
    elif a["leaf"]==b["leaf"]: g2["across to the other side of the leaf"].append(ds(i,i-1))
    elif a["k"]==b["k"] and a["s"]==b["s"]: g2["across to a new leaf, same pictures and style"].append(ds(i,i-1))
print("\nbelow the page:",m_,"pieces of about 40 words")
for k,v in g2.items(): print(f"{k:48s}{len(v):4d} mean {np.mean(v):.4f} +- {np.std(v)/np.sqrt(len(v)):.4f}  relative to any two pages {np.mean(v)/far:.2f}")
sm=[ds(i,j) for i in range(m_) for j in range(i-1,max(-1,i-12),-1) if S[i][0] is S[j][0] and i-j>=3]; print("pieces of the same page, 3 or more apart",len(sm),round(np.mean(sm),4),round(np.mean(sm)/far,2))
