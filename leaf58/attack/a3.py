"""nearest pages, and the A-B scale, with boosted fakes"""
import sys;sys.path.insert(0,"leaf58/attack")
from lib import *
from a2 import boost,mixrun
rng=np.random.default_rng(3)
CIRC=lambda u:g(u[0])=="H4"
for f in("ZL","IT"):
    T,O=load(f);R=runs(T);U=[(n,k,fl(P[n])) for k,P in(("text",T),("rings/labels",O)) for n in P if n not in LEAF and len(fl(P[n]))>=30 and n in META]
    book=pr([w for n in T if n not in LEAF for w in fl(T[n])])
    UP=[(u,pr(u[2])) for u in U]
    def near(ws,skip=()): # gain per pair, page predicted from ws rather than the book
        m=pr(ws);nm=sum(m.values());o=[]
        for u,x in UP:
            if u[0] in skip: continue
            bk=book-x if u[1]=="text" else book;nb=sum(bk.values());V=len(set(bk)|set(x)|set(m));pb=lambda k:(bk.get(k,0)+.5)/(nb+.5*V)
            o.append((sum(c*np.log2((m.get(k,0)+60*pb(k))/(nm+60)/pb(k)) for k,c in x.items())/sum(x.values()),u))
        return sorted(o,key=lambda z:-z[0])
    leaf=fl(T["f58r"])+fl(T["f58v"]); N=near(leaf); print("=====",f,"scribe 4 units",sum(CIRC(u) for u in U),"of",len(U)); print(" leaf top 8",[(u[0],u[1],"kind "+META[u[0]]["I"],len(u[2]),round(100*np.mean(["al" in w for w in u[2]])),round(s,3)) for s,u in N[:8]])
    # size-matched other distance: thin leaf to the unit's size, js, minus js of a same-size draw from the book
    al=np.array([np.mean(["al" in w for w in u[2]]) for _,u in N]); s=np.array([z for z,_ in N]); rk=lambda x:np.argsort(np.argsort(x)); print(" rank link between nearness and the page's own al share %.2f"%np.corrcoef(rk(al),rk(s))[0,1])
    for v,keep in(("no al",lambda w:"al" not in w),("no al/ar",lambda w:"al" not in w and "ar" not in w)):
        sv=UP; UP=[(u,pr([w for w in u[2] if keep(w)])) for u in U]; UP=[z for z in UP if sum(z[1].values())>60]; sb=book; book=pr([w for n in T if n not in LEAF for w in fl(T[n]) if keep(w)]); print(" ",v,"top 8",[(u[0],u[1],g(u[0])) for _,u in near([w for w in leaf if keep(w)])[:8]]); UP=sv;book=sb
    if f=="ZL":
        # each fake is judged with its own pages left out
        for gr in("A1","S3","B2herb","mix"):
            src=R["A1"] if gr=="mix" else R[gr];c=[];c0=[];who=Counter()
            for i in range(0,len(src)-1,max(1,len(src)//10)):
                a=src[i]+src[i+1]; a=a if gr!="mix" else mixrun(R["A1"][i],R["S3"][i])+mixrun(R["A1"][i+1],R["S3"][i+1])
                sk=[n for n in T if len(fl(T[n]))>=30 and gr!="mix" and len(set(fl(T[n]))-set(a))==0]
                alls=flat([x for v in(R["A1"],R["S3"]) for x in v]) if gr=="mix" else flat(src)
                z=near(boost(a,alls,.32),sk)[:4];c.append(sum(CIRC(u) for _,u in z)); who.update(u[0] for _,u in z); c0.append(sum(CIRC(u) for _,u in near(a,sk)[:4]))
            print(" fakes from",gr,": scribe 4 pages in top 4, boosted",c,"| same runs not boosted",c0,"| most named",who.most_common(6),flush=True)
    # scale
    BK=["S3","B2herb","B2bath","B2other","B3herb","H5"]
    print(" A-B scale (0 middle of B, 100 middle of A): A runs | B runs | front, back")
    cnt=Counter()
    for bn,BG in(("all B",BK),("stars only",["S3"])):
        for v,keep in(("all",lambda w:1),("no al",lambda w:"al" not in w),("no al/ar",lambda w:not re.search("a[lr]",w)),("no al/ed",lambda w:"al" not in w and "ed" not in w),("no al/ar/ed",lambda w:not re.search("a[lr]|ed",w))):
            F=lambda ws:[w for w in ws if keep(w)]
            for tn,fn in(("pairs",pr),("words",Counter)):
                A=[fn(F(b)) for b in R["A1"]];B=[fn(F(b)) for k in BG for b in R[k]];sA=sum(A,Counter());sB=sum(B,Counter()); top={k for q in(sA,sB) for k,_ in q.most_common(200)}
                def lo(x,a,b):
                    a={k:a.get(k,0) for k in top};b={k:b.get(k,0) for k in top};na,nb=sum(a.values()),sum(b.values());n=sum(x.get(k,0) for k in top); return sum(x.get(k,0)*np.log2((a[k]+.5)/(na+.5*len(top))*(nb+.5*len(top))/(b[k]+.5)) for k in top)/n
                a=[lo(x,sA-x,sB) for x in A];b=[lo(x,sA,sB-x) for x in B];sc=lambda q:100*(q-np.mean(b))/(np.mean(a)-np.mean(b)); y=[sc(lo(fn(F(w)),sA,sB)) for w in(fl(T["f58r"]),fl(T["f58v"]))]
                st=["A" if q>=sc(min(a)) else "B" if q<=sc(max(b)) else "gap" for q in y]; cnt.update([("front",st[0]),("back",st[1])])
                ex=""
                if v=="all" and bn=="all B": ex=" boosted fakes: A1 %.0f, S3 %.0f"%tuple(np.mean([sc(lo(fn(boost(q,flat(R[k]),.32)),sA,sB)) for q in R[k]]) for k in("A1","S3"))
                print("  %-10s %-11s %-5s %.0f to %.0f | %.0f to %.0f | %.0f %s, %.0f %s"%(bn,v,tn,sc(min(a)),sc(max(a)),sc(min(b)),sc(max(b)),y[0],st[0],y[1],st[1])+ex)
    print("  tally of 20",dict(cnt))
