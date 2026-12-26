"""real-book comparisons without a model: paragraph pairs, paragraph groups, 20-line stretches; link of the two choices"""
from base import *; from scipy.stats import spearmanr,fisher_exact
rng=np.random.default_rng(3); P=read(); 
star=[p for p in P if re.match("f1(0[3-8]|1[1-6])",p) and P[p]["meta"].get("L")=="B"]; B=[p for p in P if P[p]["meta"].get("L")=="B"]
print("star pages",len(star),"with only one paragraph mark:",[p for p in star if sum(P[p]["st"])<3])
sg=lambda c,d:np.sign(c[0]*d.sum()-d[0]*c.sum()) if c.sum() and d.sum() else 0
for nm,f in(("k/t",kt),("edy/ey",ed)):
    r=[];gr=[]
    for p,d in P.items():
        Z=tab(d["L"],f); q=par(d["st"]); U=[Z[q==i].sum(0) for i in range(q[-1]+1)]; s=[i for i,x in enumerate(d["st"]) if x]
        for i in range(len(U)-1):
            if min(U[i].sum(),U[i+1].sum())>=8: r.append((float(g2(U[i],U[i+1])),p,s[i+1],U[i].astype(int).tolist(),U[i+1].astype(int).tolist()))
        for i in range(1,len(U)):
            a,b=sum(U[:i]),sum(U[i:])
            if min(a.sum(),b.sum())>=20: gr.append((float(g2(a,b)),p,s[i],a.astype(int).tolist(),b.astype(int).tolist()))
    r.sort(reverse=True); gr.sort(reverse=True); print("==",nm,"neighbor paragraph pairs",len(r),"top",r[:6]); print("  cuts at paragraph starts",len(gr),"top",gr[:7]); pg={}; [pg.setdefault(x[1],x) for x in gr]; print("  pages",len(pg),"page rank of 116r",list(pg).index("f116r")+1)
# page to page, whole
for nm,f in(("k/t",kt),("edy/ey",ed)):
    k=[p for p in P]; r=[]
    for a,b in zip(k,k[1:]):
        if P[a]["meta"].get("L")!=P[b]["meta"].get("L") or P[a]["meta"].get("I")!=P[b]["meta"].get("I"): continue
        x,y=tab(P[a]["L"],f).sum(0),tab(P[b]["L"],f).sum(0)
        if min(x.sum(),y.sum())>=30: r.append((round(float(g2(x,y)),1),a+">"+b,x.astype(int).tolist(),y.astype(int).tolist()))
    r.sort(reverse=True); print("page to next page, same section",nm,len(r),r[:5])
# 20 line windows
def win(P,f,ps,n=20):
    o=[]
    for p in ps:
        Z=tab(P[p]["L"],f); c=np.vstack([[0,0],Z.cumsum(0)])
        for i in range(len(Z)-n+1): o.append((p,i,c[i+n]-c[i]))
    return o
for nm,f,mn in(("k/t",kt,50),("edy/ey",ed,40)):
    for lab,ps in(("all",list(P)),("star",star)):
        W=[(p,i,z,z[0]/z.sum()) for p,i,z in win(P,f,ps) if z.sum()>=mn]; me=[w for w in W if w[0]=="f116r" and w[1]==30][0]; s=np.array([w[3] for w in W]); o=np.array([w[0]!="f116r" for w in W])
        hi=(s>=me[3]-1e-9) if nm=="k/t" else (s<=me[3]+1e-9); print("20-line stretches",nm,lab,len(W),"from",len({w[0] for w in W}),"pages; lower part share %.3f"%me[3],"others as far out:",Counter(w[0] for w,h,x in zip(W,hi,o) if h and x),"range of others %.3f to %.3f"%(s[o].min(),s[o].max()), "sd %.3f mean %.3f"%(s[o].std(),s[o].mean()))
        up=[w for w in W if w[0]=="f116r" and w[1]==0][0]; pr=[]
        D={(w[0],w[1]):w for w in W}
        for (p,i),w in D.items():
            if (p,i+20) in D: v=D[(p,i+20)]; pr.append((abs(w[3]-v[3]),float(g2(w[2],v[2])),p,i+1))
        pr.sort(reverse=True); bp={}; [bp.setdefault(x[2],x) for x in pr]; print("   neighbor 20s: pages",len(bp),"largest change of share",[(p,round(float(x[0]),2),round(x[1],1),x[3]) for p,x in list(bp.items())[:5]])
# joint
W1={(p,i):z for p,i,z in win(P,kt,star)}; W2={(p,i):z for p,i,z in win(P,ed,star)}; a=W1["f116r",30]; b=W2["f116r",30]
print("star stretches with k>=.80 and ey>=.75:",Counter(p for (p,i),z in W1.items() if z[0]/z.sum()>=.8 and W2[p,i].sum()>=20 and W2[p,i][1]/W2[p,i].sum()>=.75))
print("== LINK in single words")
M=lambda w:(sum(kt(w)),sum(ed(w)))
for lab,ps in(("all pages",list(P)),("style B",B),("star",star),("star without 116r",[p for p in star if p!="f116r"])):
    T=np.zeros((2,2)); num=den=va=0
    for p in ps:
        t=np.zeros((2,2))
        for l in P[p]["L"]:
            for w in l:
                k,e=kt(w),ed(w)
                if sum(k)==1 and sum(e)==1: t[0 if k[0] else 1,0 if e[0] else 1]+=1
        n=t.sum(); T+=t
        if n>1: num+=t[0,0]-t[0].sum()*t[:,0].sum()/n; va+=t[0].sum()*t[1].sum()*t[:,0].sum()*t[:,1].sum()/(n*n*(n-1)); den+=1
    print(lab,"k-edy k-ey t-edy t-ey",T.astype(int).ravel().tolist(),"odds ratio k with edy %.2f"%(T[0,0]*T[1,1]/T[0,1]/T[1,0]),"within pages z %.2f"%(num/np.sqrt(va)))
d=P["f116r"]
for a,b in((0,30),(30,50)):
    w=[w for l in d["L"][a:b] for w in l]; both=[x for x in w if sum(kt(x)) and sum(ed(x))]; print("116r",a+1,b,"words with both",len(both),"k/t in other words",np.sum([kt(x) for x in w if not sum(ed(x))],0),"edy/ey in words with no k,t",np.sum([ed(x) for x in w if not sum(kt(x))],0))
F1=tab(d["L"],lambda w:kt(w) if not sum(ed(w)) else (0,0)); F2=tab(d["L"],lambda w:ed(w) if not sum(kt(w)) else (0,0)); print("G at 30: k/t in words without edy/ey %.1f; edy/ey in words without k,t %.1f"%(g2(F1[:30].sum(0),F1[30:].sum(0)),g2(F2[:30].sum(0),F2[30:].sum(0))))
print("== LINK between neighbors words (after own-page rate): k/t of a word v edy/ey of the next/previous word")
for lab,ps in(("star without 116r",[p for p in star if p!="f116r"]),("style B without 116r",[p for p in B if p!="f116r"]),("116r",["f116r"])):
    for gap in(1,-1,2):
        num=va=0
        for p in ps:
            x=[];y=[]
            for l in P[p]["L"]:
                for j,w in enumerate(l):
                    if sum(kt(w))==1 and 0<=j+gap<len(l) and sum(ed(l[j+gap])): x.append(kt(w)[0]); y.append(ed(l[j+gap])[1])
            if len(x)>3: x=np.array(x,float);y=np.array(y,float); num+=((x-x.mean())*(y-y.mean())).sum(); va+=x.var()*y.var()*len(x)**2/(len(x)-1)
        print("  ",lab,"gap",gap,"z k with ey %.2f"%(num/np.sqrt(va)))
print("== LINK between places: does ey go with k")
def rate(z): return np.log((z[0]+.5)/(z[1]+.5))
for lab,ps in(("star",[p for p in star if p!="f116r"]),("style B",[p for p in B if p!="f116r"])):
    x=np.array([(rate(tab(P[p]["L"],kt).sum(0)),-rate(tab(P[p]["L"],ed).sum(0))) for p in ps if tab(P[p]["L"],kt).sum()>=40 and tab(P[p]["L"],ed).sum()>=30]); s=spearmanr(x[:,0],x[:,1]); print(lab,"pages",len(x),"rho %.2f p %.3f"%s)
    # paragraphs, page means removed; pages permuted inside
    u=[]
    for p in ps:
        q=par(P[p]["st"]); K=tab(P[p]["L"],kt);E=tab(P[p]["L"],ed); v=[(rate(K[q==i].sum(0)),-rate(E[q==i].sum(0))) for i in range(q[-1]+1) if K[q==i].sum()>=8 and E[q==i].sum()>=6]
        if len(v)>2: v=np.array(v); u.append(v-v.mean(0))
    c=lambda u:np.sum([(v[:,0]*v[:,1]).sum() for v in u]); o=c(u); q=np.array([c([np.c_[v[rng.permutation(len(v)),0],v[:,1]] for v in u]) for _ in range(5000)]); A=np.vstack(u); print("   paragraphs inside pages",len(A),"r %.3f p two-sided %.3f"%(np.corrcoef(A.T)[0,1],(np.abs(q)>=abs(o)).mean()))
    u=[]
    for p in ps:
        K=tab(P[p]["L"],kt);E=tab(P[p]["L"],ed); k5=range(0,len(K)-4,5); v=[(rate(K[i:i+5].sum(0)),-rate(E[i:i+5].sum(0))) for i in k5 if K[i:i+5].sum()>=5 and E[i:i+5].sum()>=4]
        if len(v)>2: v=np.array(v); u.append(v-v.mean(0))
    o=c(u); q=np.array([c([np.c_[v[rng.permutation(len(v)),0],v[:,1]] for v in u]) for _ in range(5000)]); A=np.vstack(u); print("   5-line blocks inside pages",len(A),"r %.3f p %.3f"%(np.corrcoef(A.T)[0,1],(np.abs(q)>=abs(o)).mean()))
print("== same cuts: page's best cut for one choice, what the other does there (p by shuffling lines)")
def one(p,f,h):
    Z,H=tab(P[p]["L"],f),tab(P[p]["L"],h)
    if len(Z)<12 or min(Z.sum(0).min(),H.sum(0).min())<5: return
    c=int(Gc(Z).argmax())+5; g=float(g2(H[:c].sum(0),H[c:].sum(0))); q=np.array([g2(H[o[:c]].sum(0),H[o[c:]].sum(0)) for o in (rng.permutation(len(H)) for _ in range(1000))]); a,b=Z[:c].sum(0),Z[c:].sum(0); u,v=H[:c].sum(0),H[c:].sum(0)
    return p,c,round(float(Gc(Z).max()),1),a.astype(int).tolist(),b.astype(int).tolist(),round(g,1),u.astype(int).tolist(),v.astype(int).tolist(),(1+(q>=g-1e-9).sum())/1001,int(sg(a,b)*sg(u,v))
for lab,f,h in(("cut from k/t, look at edy/ey",kt,ed),("cut from edy/ey, look at k/t",ed,kt)):
    r=[x for p in B if (x:=one(p,f,h))]; r.sort(key=lambda x:-x[2]); print(lab,"pages",len(r),"other changes with p<.05: %d (chance %.1f)"%(sum(x[8]<.05 for x in r),.05*len(r)),"same direction as 116r (k up, ey up):",sum(x[9]<0 for x in r if x[0]!="f116r"),"opposite",sum(x[9]>0 for x in r if x[0]!="f116r")); 
    for x in r[:9]: print("   ",x)
for p,c in(("f114v",25),("f114r",38),("f107v",37),("f106r",10)):
    K,E=tab(P[p]["L"],kt),tab(P[p]["L"],ed); print(p,"paragraph starts",[i+1 for i,s in enumerate(P[p]["st"]) if s],"cut",c,"kt",K[:c].sum(0),K[c:].sum(0),"G %.1f"%g2(K[:c].sum(0),K[c:].sum(0)),"edy/ey",E[:c].sum(0),E[c:].sum(0),"G %.1f"%g2(E[:c].sum(0),E[c:].sum(0)))
