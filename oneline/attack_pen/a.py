import sys; sys.path[:0]=["oneline/attack_pen"]
from core import *
LN=(("anchored",an),("blind",pc)); ang=Y7["pen angle"][0]; tt=Y7["thick-thin"][0]
print("rebuilt place = saved place:",np.abs(an-[s["an"] for s in SH]).max().round(6),np.abs(pc-[s["pc"] for s in SH]).max().round(6))
print("\n(a) JOINT, one shuffle for all measures")
def joint(tag,lab,m,lines,cov=(),drop=(),N=20000):
    ok=np.all([np.isfinite(y) for y,_ in Y7.values()],0); bl=blocks(lab,ok,m); al=np.concatenate(bl); Y=np.array([dm(y,bl,c)[al] for k,(y,c) in Y7.items() if k not in drop]); P=np.array([dm(p,bl)[al] for _,p in lines])
    if cov: Z=np.column_stack([dm(z,bl)[al] for z in cov]); h=np.eye(len(al))-Z@np.linalg.pinv(Z); Y=Y@h; P=P@h
    else: h=None
    Y=Y/np.linalg.norm(Y,axis=1,keepdims=True); S=np.zeros((N+1,len(P),len(Y)))
    pos=np.cumsum([0]+[len(i) for i in bl])
    for k in range(N+1):
        e=np.concatenate([a+g.permutation(b-a) for a,b in zip(pos,pos[1:])]) if k else np.arange(len(al)); z=P[:,e]
        if h is not None: z=z@h
        S[k]=z/np.linalg.norm(z,axis=1,keepdims=True)@Y.T
    for i,(n,_) in enumerate(lines):
        q=(S[:,i]**2).sum(1); mx=abs(S[:,i]).max(1); print(f"  {tag:34s} {n:9s} sum r2 {q[0]:.3f} (shuffled mean {q[1:].mean():.3f}) p {(q>=q[0]-1e-12).mean():.3f} | best single r {mx[0]:.2f}, p after {len(Y)} measures {(mx>=mx[0]-1e-12).mean():.3f} n {len(al)}")
    mx=abs(S).max((1,2)); print(f"  {'':34s} best of {S[0].size} (both lines) p {(mx>=mx[0]-1e-12).mean():.3f}")
joint("groups",H,3,LN); joint("groups, page order out",H,3,LN,(ORD,)); HQ=np.array([a+b for a,b in zip(H,Q)]); joint("shuffle inside group and quire",HQ,2,LN); joint("without pen angle, thick-thin",H,3,LN,drop=("pen angle","thick-thin")); joint("without pen angle",H,3,LN,drop=("pen angle",))
bl=blocks(H,np.isfinite(ang),3); al=np.concatenate(bl); print("  measures against each other: angle x thick-thin r %+.2f, angle x word width %+.2f, thick-thin x word width %+.2f"%tuple(np.corrcoef(dm(a,bl,c)[al],dm(b,bl)[al])[0,1] for a,c,b in ((ang,1,tt),(ang,1,Y7["word width"][0]),(tt,0,Y7["word width"][0]))))
bal=sheet(fa("bal",K),1); fake=sheet(lambda p:K[p]["fake"][0],1); bt=sheet(lambda p:np.log(K[p]["bal"][1])); ft=sheet(lambda p:np.log(K[p]["fake"][1])); sub=sheet(fa("sub",K),1); edge=sheet(EDGE,1); low=sheet(fa("low",K),1)
nw=np.log([s["n"] for s in SH]); fk=dm(fake,blocks(H,np.isfinite(fake),1),1)
for n,p in LN:
    print(f"\n=== {n} line")
    print("(b) letters"); show("pen angle",p,ang,1); show("  ranks instead",p,ang,1,rank=True); show("letter-balanced angle",p,bal,1); show("made-up page angle (words only)",p,fake,1); show("pen angle, made-up angle out",p,ang,1,cov=(fk,)); show("letter-balanced, made-up angle out",p,bal,1,cov=(fk,))
    show("thick-thin",p,tt); show("letter-balanced thick-thin",p,bt); show("made-up thick-thin",p,ft); show("thick-thin, made-up out",p,tt,cov=(ft,)); show("same number of stroke points",p,sub,1); show("small letters only",p,low,1)
    print("(c) page order and quire"); 
    for t,y,c in (("pen angle",ang,1),("letter-balanced angle",bal,1),("thick-thin",tt,0)): show(t+", page order out",p,y,c,cov=(ORD,)); show(t+", page order curve out",p,y,c,cov=(ORD,(ORD-ORD.mean())**2)); show(t+", inside quires",p,y,c,lab=HQ,m=2); show(t+", words out",p,y,c,cov=(nw,))
    show("pen angle against page order itself",ORD,ang,1); show("thick-thin against page order itself",ORD,tt)
    print("(d) who carries it")
    for h in ("1A-plants","3B-stars","2B-bathing","2B-plants","1A-jars"): show("only "+h,p,ang,1,mask=H==h); show("  without it",p,ang,1,mask=H!=h); show("  thick-thin, only it",p,tt,mask=H==h)
    L=[]
    for i in range(NS):
        if H[i] in ("1A-plants","3B-stars","2B-bathing","2B-plants","1A-jars"): k=np.arange(NS)!=i; q=test(p,ang,1,mask=k,N=4000,m=2); L.append((q[0],q[1],KEY[i]))
    L.sort(); print("  leave one sheet out: r",[(round(a,2),round(b,3),c) for a,b,c in L[:3]],"to",[(round(a,2),round(b,3),c) for a,b,c in L[-1:]],"; above .05:",sum(q[1]>.05 for q in L),"of",len(L))
    print("  leave one quire out:"," ".join(f"{q}:{(z:=test(p,ang,1,mask=Q!=q,N=4000))[0]:+.2f}/{z[1]:.3f}" for q in sorted(set(Q))))
    show("no mixed sheets, plants only quires A-G",p,ang,1,mask=(H=="1A-plants")&np.isin(Q,list("ABCDEFG")))
    show("EDGES ruler",p,edge,1); show("EDGES, page order out",p,edge,1,cov=(ORD,)); show("EDGES, inside quires",p,edge,1,lab=HQ,m=2); show("EDGES, old ruler on same sheets",p,np.where(np.isfinite(edge),ang,np.nan),1)
    for c in (1.0,1.4,1.5): show(f"old ruler, pages with thick-thin >= {c}",p,sheet(fa(lo=c),1),1)
    print("(e) photo and skin facts")
    PH={"photo height":sheet(lambda p:K[p]["ph"]),"brightness":sheet(lambda p:K[p]["br"]),"red/blue":sheet(lambda p:K[p]["rb"]),"red/green":sheet(lambda p:K[p]["rg"]),"shade":sheet(lambda p:K[p]["shade"]),"sharpness":sheet(lambda p:F[p]["sharp"]),"tilt":sheet(lambda p:F[p]["lt"]),"roughness":sheet(lambda p:K[p]["tex"]),"grain level":sheet(lambda p:K[p]["gc"]),"grain diagonal":sheet(lambda p:K[p]["gs"]),"leaf area":sheet(lambda p:K[p]["leaf"])}
    for k,v in PH.items():
        a=test(p,v,N=4000); b=test(p,ang,1,cov=(v,),N=4000); d=test(p,tt,cov=(v,),N=4000); print(f"  {k:16s} follows place r {a[0]:+.2f} p {a[1]:.3f} | with it out: angle r {b[0]:+.2f} p {b[1]:.3f}, thick-thin r {d[0]:+.2f} p {d[1]:.3f}")
    show("angle, all 11 out",p,ang,1,cov=tuple(PH.values())); show("thick-thin, all 11 out",p,tt,cov=tuple(PH.values())); show("angle, 11 + page order + made-up out",p,ang,1,cov=(*PH.values(),ORD,fk))
print("\n(g) inside one sheet: the leaf further along against the other leaf")
ls=[(i,[q for q in s["pages"] if int(re.match(r"f(\d+)",q)[1])==f]) for i,s in enumerate(SH) if len(s["fol"])==2 for f in s["fol"]]
wc=[sum(len(l) for q in p for l,*_ in PG[q]) for _,p in ls]; pl=np.array([anch(i,vec(cnt(p))) for i,p in ls])
for t,f,c in (("pen angle",PEN,1),("letter-balanced",fa("bal",K),1),("EDGES",EDGE,1),("thick-thin",SEVEN["thick-thin"][0],0)):
    y=sheet(f,c,[p for _,p in ls]); d=[(pl[j+1]-pl[j],gp(y[j+1],y[j]) if c else y[j+1]-y[j]) for j in range(0,len(ls),2) if min(wc[j],wc[j+1])>=60 and np.isfinite(y[j]+y[j+1])]; a,b=np.array(d).T; r=np.sum(a*b)/np.sqrt(np.sum(a*a)*np.sum(b*b)); z=((g.integers(0,2,(20000,len(a)))*2-1)*a)@b/np.sqrt(np.sum(a*a)*np.sum(b*b)); print(f"  {t:20s} r {r:+.2f} p {np.mean(abs(z)>=abs(r)):.3f} sheets {len(a)}")
print("\n(f) range and power")
for n,p in LN:
    for t,y,c in (("angle",ang,1),("thick-thin",tt,0)):
        for u,cv in (("plain",()),("page order out",(ORD,))):
            a,b=test(p,y,c,cov=cv,N=10)[3:]; i=g.integers(0,len(a),(5000,len(a))); z=[np.corrcoef(a[j],b[j])[0,1] for j in i]; print(f"  {n} {t}, {u}: r {np.corrcoef(a,b)[0,1]:+.2f} 95% [{np.percentile(z,2.5):+.2f}, {np.percentile(z,97.5):+.2f}]")
def power(rho,lab,m,al,cov=(),sims=400):
    k=0
    for _ in range(sims):
        bl=blocks(lab,np.isfinite(ang),m); q=np.concatenate(bl); x=dm(an,bl); y=np.full(NS,np.nan); s=np.nanstd(x[q]); y[q]=rho*x[q]/s+np.sqrt(1-rho**2)*g.standard_normal(len(q)); k+=test(an,y,lab=lab,m=m,cov=cov,N=1000)[1]<=al
    return k/sims
for rho in (.3,.4,.5): print(f"  true r {rho}: found at .05 / .007: groups {power(rho,H,3,.05):.2f} / {power(rho,H,3,.007):.2f}; page order out {power(rho,H,3,.05,(ORD,)):.2f}; inside quires {power(rho,HQ,2,.05):.2f}")
