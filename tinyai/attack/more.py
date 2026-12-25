from ai import score; from read3 import *; import pickle,glob
B,CH,WF,WS=pickle.load(open("tinyai/attack/base.pkl","rb"))
print("group: chain2, AI, gain %",{k:(round(sum(CH[2][n].sum() for n in B if f[n]==k)/sum(len(B[n]) for n in B if f[n]==k),3),round(sum(B[n].sum() for n in B if f[n]==k)/sum(len(B[n]) for n in B if f[n]==k),3),round(100*(1-sum(B[n].sum() for n in B if f[n]==k)/sum(CH[2][n].sum() for n in B if f[n]==k)),1)) for k in range(8)})
# color with IT2a's text
I={(n,l):[x for x,_ in w] for n,l,w in load("IT2a")}; Z=defaultdict(list); from difflib import SequenceMatcher
for n,l,w in load("ZL"): Z[n].append((l,"".join(x for x,_ in w)))
a=[];b=[];LN=[];pp=[];chg=0;tot=0; pa={};pb={}
for n,s,W in P:
    L=defaultdict(list)
    for q,(i,j,w,x,e) in enumerate(W): L[i].append((w,B[n][x:e].mean(),s[e-1]))
    k=0; t=[]; info=[]
    for i in sorted(L):
        z="".join(w for w,_,_ in L[i]); h=next(q for q in range(k,len(Z[n])) if Z[n][q][1]==z); k=h+1; it=I.get((n,Z[n][h][0]))
        if not it: continue
        st=[]
        for q,w in enumerate(it): st.append((len(t),len(w)+1)); t+=list(w)+[L[i][-1][2] if q==len(it)-1 else " "]
        info.append(([w for w,_,_ in L[i]],[v for _,v,_ in L[i]],it,st))
    if not t: continue
    o=score(t,f"tinyai/gpu/f{f[n]}_s1.pt"); pb[n]=np.mean([o[x:x+m].mean() for _,_,_,st in info for x,m in st]); pa[n]=np.mean([v for _,vs,_,_ in info for v in vs])
    for zw,zv,it,st in info:
        tot+=len(zw)
        for x,y,g in SequenceMatcher(None,zw,it,autojunk=False).get_matching_blocks():
            for r in range(g): a.append(zv[x+r]); b.append(o[st[y+r][0]:sum(st[y+r])].mean())
        # words not identical, same count: compare too
a=np.array(a);b=np.array(b); allz=np.array([B[n][x:e].mean() for n,s,W in P for *_,x,e in W]); th=np.quantile(allz,.95)
print("words read the same in both",len(a),"of",tot,"color link",round(pe(a,b),3),"typical change",np.std(a-b).round(2)); print("of the most surprising 5% of ZL words, read the same by IT2a:",round((a>=th).sum()/(allz>=th).sum(),2),"other words",round((a<th).sum()/(allz<th).sum(),2)); u=[n for n in pa if len([1 for m,_,W in P if m==n and len(W)>=40])]; print("page averages link",round(sp([pa[n] for n in u],[pb[n] for n in u]),3)); o=sorted(u,key=pb.get); print("most predictable by IT2a",[(n,round(pb[n],2),round(pa[n],2)) for n in o[:6]]); print("by ZL",[(n,round(pa[n],2)) for n in sorted(u,key=pa.get)[:6]])
mm=sorted(((np.mean([B[n][x:e].mean() for *_,x,e in W]),B[n].sum()/len(B[n]),n) for n,s,W in P if len(W)>=60)); print("page mean over words / over signs, lowest:",[(n,round(x,2),round(y,2)) for x,y,n in mm[:4]],"by signs",sorted((round(y,2),n) for x,y,n in mm)[:4]); print("f77v darkest",sorted(((round(B["f77v"][x:e].mean(),2),un(w),i+1) for i,j,w,x,e in dict((m,W) for m,_,W in P)["f77v"]),reverse=True)[:8])
# context: 12 signs against 384
for k in(0,3):
    x=np.load(f"tinyai/gpu/ctx_zl_12_{k}.npz");y=np.load(f"tinyai/gpu/ctx_zl_384_{k}.npz"); g=lambda z:np.array([z[n][p:e].mean() for n,s,W in P if f[n]==k for *_,p,e in W if s[e-1]==" "]); p,q=g(x),g(y); print("group",k,"map with 12 signs of memory against 384: link",round(pe(p,q),3))
print("== tails after the inner y/n")
D=[]
for n,l,w in load("ZL"): D+=[(n,l,q,len(w),x) for q,(x,_) in enumerate(w)]
known=Counter(d[4] for d in D if 0<d[2]<d[3]-1); lastL=Counter(min(len(d[4]),6) for d in D if d[2]==d[3]-1 and d[2]>0); T=Counter();H=0;tl=[]
for lab,sel in(("last",lambda d:d[2]==d[3]-1 and d[2]>0),("middle",lambda d:0<d[2]<d[3]-2)):
    tl=[];hd=[]
    for d in D:
        w=d[4]
        if not sel(d) or "?" in w: continue
        p=[i for i,c in enumerate(w) if (c=="y" and 0<i<len(w)-1) or (c=="n" and i<len(w)-1)]
        if p: tl.append(w[p[-1]+1:]); hd.append(w[:p[-1]+1])
    print(lab,len(tl),"tail lengths",{k:round(v/len(tl),2) for k,v in sorted(Counter(min(len(t),6) for t in tl).items())},"tail is a mid-line word (5+)",round(np.mean([known[t]>=5 for t in tl]),2),"front is",round(np.mean([known[h]>=5 for h in hd]),2),[(un(t),c) for t,c in Counter(tl).most_common(12)])
n_=sum(lastL.values()); print("lengths of ordinary last words",{k:round(v/n_,2) for k,v in sorted(lastL.items())})
# ZL's doubtful spaces standing after y/n: length of what follows
C={"last":Counter(),"middle":Counter()}; O={"last":Counter(),"middle":Counter()}
for l in open(FILES["ZL"],encoding="latin-1"):
    m=re.match(r"<(f\w+)\.(\w+),.(.).?>\s*(.*)",l)
    if not(m and m[3]=="P" and m[1] in meta): continue
    t=re.sub(r"<!.*?>|<[^>]*>|\s|[{}']","",m[4].replace("<->",".")); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"@\d+;?","?",t); x=[y for y in re.split(r"([.,])",t)]
    for i in range(1,len(x)-1,2):
        if x[i-1][-1:] in("y","n"): k="last" if i+2>=len(x) else "middle"; (C if x[i]=="," else O)[k][min(len(enc(x[i+1])),6)]+=1
for k in C: a_,b_=sum(C[k].values()),sum(O[k].values()); print("spaces after y/n,",k,"doubtful",a_,"of",a_+b_,"; share doubtful by length of next word",{g:round(C[k][g]/(C[k][g]+O[k][g]),2) for g in range(1,7)})
