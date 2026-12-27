"""Across the sheet or folded? Parts 1-5 of PROTOCOL.md. a=front leaf, b=back leaf; af ab bf bb = a-front a-back b-front b-back"""
import sys,re,itertools; sys.path[:0]=["choice","order"]
import base as b, numpy as np; from lib import PG,M; from pathlib import Path; from collections import defaultdict,Counter
from concurrent.futures import ProcessPoolExecutor
HAND={n:("3" if n=="f115r" else m.get("H")) for n,m in M.items()}
for n,m in b.META.items():
    if n in M: m["H"]="1"                      # only to get past the loader's filter; real labels are in HAND
def text(src): return {n:[(l["w"],l["top"],l["end"]) for l in L] for n,L in b.load(src) if n in PG}
SHEETS=defaultdict(list)
for n in PG: SHEETS[M[n]["Q"]+M[n]["B"]].append(n)
FOUR={s:p for s,p in SHEETS.items() if len(p)==4 and s!="N1" and len({(HAND[n],M[n]["L"]) for n in p})==1 and all(re.fullmatch(r"f\d+[rv]",n) for n in p)}
STAR=["T3","T2","T4","T5","T6","T1"]            # Astra: 105/114 104/115 106/113 107/112 108/111 103/116
NM=["af","ab","bf","bb"]; R4={s:dict(zip(NM,p)) for s,p in list(FOUR.items())+[("T1",SHEETS["T1"])]}
ORD={"F":["af","ab","bf","bb"],"O":["bb","af","ab","bf"],"I":["ab","bf","bb","af"]}
PAIR={"face":[("af","bb"),("ab","bf")],"leaf":[("af","ab"),("bf","bb")],"left":[("af","bf"),("ab","bb")]}
grp=lambda n:(HAND[n],M[n]["L"],M[n]["I"] if M[n]["I"] in "SB" else "H")
class T:
    """a text laid out on the pages: sign-pair counts for any run of lines"""
    def __init__(s,P,both=False):
        s.P=P; s.both=both; c=Counter(w for L in P.values() for l in L for w in l[0]); f=Counter()
        for w,k in c.items():
            q="^"+w+"$"
            for i in range(len(q)-1): f[q[i:i+2]]+=k
        V={k:i for i,(k,_) in enumerate(f.most_common(300))}; s.id={w:i for i,w in enumerate(c)}; s.X=np.zeros((len(c),len(V)),np.float32)
        for w,i in s.id.items():
            q="^"+w+"$"
            for j in range(len(q)-1):
                if q[j:j+2] in V: s.X[i,V[q[j:j+2]]]+=1
        n=len(P); d=Counter(w for L in P.values() for w in {w for l in L for w in l[0]}); s.idf={w:np.log(n/k) for w,k in d.items()}
    def ids(s,n,a=0.,z=1.):
        L=s.P[n]; k=len(L); return np.array([s.id[w] for l in L[round(a*k):round(z*k)] if not l[1] for w in l[0][1 if s.both else 0:-1]],int)
    def v(s,i): x=s.X[i].sum(0); return np.sqrt(x/max(x.sum(),1))
    def part(s,ns,a=0.,z=1.): return np.array([s.v(s.ids(n,a,z)) for n in ns])
def cos(A,B): return (A/(np.linalg.norm(A,axis=1,keepdims=True)+1e-9))@(B/(np.linalg.norm(B,axis=1,keepdims=True)+1e-9)).T
# ---------- part 1
def p1(t,sheets,seed=0,draws=30,N=4000):
    r=np.random.default_rng(seed); g=defaultdict(list)
    for s in sheets:
        for n in FOUR[s]: g[grp(n)].append(n)
    mu={k:t.part(v).mean(0) for k,v in g.items()}; D=[]
    for s in sheets:
        I=[t.ids(n) for n in FOUR[s]]; m=min(map(len,I)); S=0
        if m<15: continue
        for _ in range(draws): X=np.array([t.v(r.choice(i,m,False)) for i in I])-mu[grp(FOUR[s][0])]; S=S+cos(X,X)/draws
        D.append([np.mean([S[NM.index(x),NM.index(y)] for x,y in PAIR[k]]) for k in PAIR])
    D=np.array(D); st=D[:,0]-D[:,1]; o=st.mean(); K=np.array([(x,y) for x in range(3) for y in range(3) if x!=y])[r.integers(0,6,(N,len(D)))]; j=np.arange(len(D))
    z=(D[j,K[...,0]]-D[j,K[...,1]]).mean(1); return dict(n=len(D),m=D.mean(0),d=o,p=(1+(abs(z)>=abs(o)-1e-12).sum())/(N+1),votes=np.bincount(D.argmax(1),minlength=3))
def p1edge(t,sheets,seed=0,N=2000):
    """bottom third of X against top third of Y, inside sheets; joins minus non-joins, page names shuffled inside each sheet"""
    r=np.random.default_rng(seed); g=defaultdict(list)
    for s in sheets:
        for n in FOUR[s]: g[grp(n)].append(n)
    B={};A={}
    for v in g.values():
        x=t.part(v,2/3,1); y=t.part(v,0,1/3); x-=x.mean(0); y-=y.mean(0); B.update(zip(v,x)); A.update(zip(v,y))
    E=np.array([cos(np.array([B[n] for n in FOUR[s]]),np.array([A[n] for n in FOUR[s]])) for s in sheets]); W={}
    for k,o in ORD.items():
        for back in(0,1):
            w=np.zeros((4,4)); q=o[::-1] if back else o
            for x,y in zip(q,q[1:]): w[NM.index(x),NM.index(y)]=1/3
            w-=(1-np.eye(4)-(w>0))/9; W[k+"-"*back]=w
    PR=np.array(list(itertools.permutations(range(4)))); Z=E[:,PR[:,:,None],PR[:,None,:]]; out={}; j=np.arange(len(E)); pick=r.integers(0,24,(N,len(E)))
    q={k:(Z*w).sum((2,3)) for k,w in W.items()}
    for k in "FOI": q["arrow "+k]=q[k]-q[k+"-"]
    for k,a in q.items(): o=a[:,0].mean(); z=a[j,pick].mean(1); out[k]=(o,(1+(z>=o-1e-12).sum())/(N+1) if "arrow" not in k else (1+(abs(z)>=abs(o)-1e-12).sum())/(N+1))
    return out
# ---------- part 4
SP=[R4[s] for s in STAR]
def seq(sheets,o,back): return [s[x] for s in sheets for x in (ORD[o][::-1] if back else ORD[o]) if x in s]
def mats(t):
    ns=[n for s in STAR for n in SHEETS[s]]; X=t.part(ns); X-=X.mean(0); B=t.part(ns,2/3,1); A=t.part(ns,0,1/3); B-=B.mean(0); A-=A.mean(0)
    e=[{w for l in t.P[n][-5:] for w in l[0]} for n in ns]; h=[{w for l in t.P[n][:5] for w in l[0]} for n in ns]
    R=np.array([[sum(t.idf[w] for w in x&y)/np.sqrt(len(x)*len(y)) for y in h] for x in e]); Q=[]
    for m in(cos(X,X),cos(B,A),R): k=m[~np.eye(len(ns),dtype=bool)]; Q.append((m-k.mean())/k.std())
    return {n:i for i,n in enumerate(ns)},Q+[sum(Q)/3]
def score(ix,Q,s): i=[ix[n] for n in s]; return np.array([m[i[:-1],i[1:]].mean() for m in Q])
def p4(t):
    ix,Q=mats(t); return {(o,k,rv):score(ix,Q,seq(SP,o,k)[::-1 if rv else 1]) for o in "FOI" for k in(0,1) for rv in(0,1)}
def judge(t,true):
    """true=(order, backwards inside the sheet), sheets in Astra's order forward. right in-sheet order? right whole direction?"""
    r=p4(t); f={k:np.maximum(r[k[0],k[1],0],r[k[0],k[1],1]) for k in r if not k[2]}; o=[]
    for m in range(4):
        best=max(f,key=lambda k:f[k][m]); o.append((best[0]==true[0],best[:2]==true,r[(*true,0)][m]>r[(*true,1)][m]))
    return o
# ---------- part 5
OTH=[n for n in PG if n not in SHEETS["T1"]+sum((FOUR[s] for s in STAR if s!="T1"),[]) and M[n].get("L")=="B" and re.match(r"f\d",n) and sum(len(l[0]) for l in PG[n])>=120]
def welch(x,y):
    x=np.array(x); y=np.array(y); s=np.sqrt(x.var(ddof=1)/len(x)+(y.var(ddof=1)/len(y) if len(y)>1 else 0)); from scipy.stats import t as tt
    d=x.mean()-(y.mean() if len(y) else 0); return d,s,2*tt.sf(abs(d/s),len(x)-1)
def p5(t,other=None):
    """axis from the other five sheets, oriented 105 to 103. Units: 1 = one sheet step of the held-out drift"""
    o=other or t; SH=[SHEETS[s] for s in STAR]; mean=np.array([t.part(p).mean(0) for p in SH]); pos=np.arange(6.); D=[];O=[];H=[];lf=[];olf=[]
    pairs=[(n,n[:-1]+"v") for n in OTH if n.endswith("r") and n[:-1]+"v" in OTH]
    if other is not None: OB=o.part(OTH,.5,1)-o.part(OTH,0,.5); FO=o.part([y for _,y in pairs])-o.part([x for x,_ in pairs])
    for s in range(6):
        k=np.arange(6)!=s; q=pos[k]-pos[k].mean(); w=(q[:,None]*mean[k]).sum(0)/(q@q); w/=np.linalg.norm(w); H.append((mean[s]-mean[k].mean(0))@w)
        D+=list((t.part(SH[s],.5,1)-t.part(SH[s],0,.5))@w)
        for a in {n[:-1] for n in SH[s]}:
            if a+"v" in SH[s] and a+"r" in SH[s]: lf.append((t.part([a+"v"])-t.part([a+"r"]))[0]@w)
        if other is not None: O.append(OB@w); olf.append(FO@w)
    H=np.array(H); step=np.polyfit(pos,H,1)[0]; u=abs(step) if abs(step)>1e-6 else 1e-6
    a=welch(D,np.mean(O,0) if O else []); c=welch(lf,np.mean(olf,0) if olf else [])
    return dict(step=step,r=np.corrcoef(pos,H)[0,1],page=(a[0]/u,a[1]/u,a[2]),leaf=(c[0]/u,c[1]/u,c[2]),expect=.125,raw=np.mean(D)/u,oth=np.mean(O)/u if O else 0)
def near_end(t,ns,label="all"):
    X=np.array([t.part(SHEETS[s]).mean(0) for s in STAR]); E=t.part(ns).mean(0); m=X.mean(0); s=((X-m)@(E-m))/np.linalg.norm(E-m)/np.linalg.norm(X-m,axis=1); return s
def slope_p(s): f=lambda x:np.corrcoef(np.arange(6),x)[0,1]; o=f(s); z=np.array([f(np.array(p)) for p in itertools.permutations(s)]); return o,(abs(z)>=abs(o)-1e-12).mean()
# ---------- controls
SHAPE={n:[(len(w),t_,e) for w,t_,e in L] for n,L in text("ZL").items()}
def deal(W,names,i=0):
    P={}
    for n in names:
        L=[]
        for k,a,e in SHAPE[n]: L.append((W[i:i+k],a,e)); i+=k
        P[n]=L
    return P,i
need=lambda ns:sum(l[0] for n in ns for l in SHAPE[n])
def words(f): return re.findall(r"[^\W\d_]+",Path(f).read_text(encoding="utf8",errors="ignore").lower())
def bookjob(a):
    f,k=a; W=words(f); r=np.random.default_rng(k*1000+len(W)); out=[]; allp=sum(FOUR.values(),[]); st=seq(SP,"F",0)
    for o in "FOI":
        full=[R4[s][x] for s in FOUR for x in ORD[o]]
        if len(W)>need(full)+10:
            t=T(deal(W,full,r.integers(len(W)-need(full)))[0]); x=p1(t,list(FOUR),draws=15,N=1000); e=p1edge(t,list(FOUR),N=600); out.append(("p1",o,x["d"],x["p"])); out.append(("edge",o,{q:v for q,v in e.items()}))
        for bk in(0,1):
            s=seq(SP,o,bk); nd=need(s)+need(OTH)
            if len(W)<=need(s)+10: continue
            q=r.integers(len(W)-need(s)); t=T(deal(W,s,q)[0]); out.append(("p4",(o,bk),judge(t,(o,bk))))
            if bk==0: z=p5(t); out.append(("p5",o,z["page"][0],z["page"][2],z["step"]))
            if len(W)>nd+10 and not bk:
                q=r.integers(len(W)-nd); P,i=deal(W,OTH,q); P2,_=deal(W,s,i); t=T({**P,**P2}); z=near_end(t,OTH); out.append(("end",o,z[0]>z[-1],slope_p(z)[0]<0))
    return f,out
def plant(P,o,bk,jump,r):
    """star section rebuilt from real lines of the two end sheets; the share of 'last sheet' lines rises 0 to 1 along the true order"""
    s=seq(SP,o,bk); A,Z=[[n for n in SHEETS[x]] for x in(STAR[0],STAR[-1])]; Q=dict(P); N=sum(len(P[n]) for n in s); i=0; c=0
    for k,sh in enumerate(STAR):
        p=[n for n in s if n in SHEETS[sh]]; m=sum(len(P[n]) for n in p); j=0
        for n in p:
            a=[l for x in r.choice(A,2,False) for l in P[x]]; z=[l for x in r.choice(Z,2,False) for l in P[x]]; L=[]
            for _ in P[n]:
                lin=(i+.5)/N; mid=(c+m/2)/N; u=lin if not jump else mid+(lin-mid)*.5; y=z if r.random()<u else a; L.append(y[r.integers(len(y))]); i+=1
            Q[n]=L
        c+=m
    return Q
def plantjob(k):
    r=np.random.default_rng(k); P=text("ZL"); real=T(P); out=[]
    for jump in(0,1):
        for o in "FOI":
            for bk in(0,1):
                Q=plant(P,o,bk,jump,r); t=T(Q); out.append(("p4",jump,(o,bk),judge(t,(o,bk))))
                if not bk: z=p5(t,t); out.append(("p5",jump,o,z["page"][0],z["page"][2],z["step"]))
                if not bk: x=p1(t,[s for s in STAR if s!="T1"],draws=10,N=500); out.append(("p1",jump,o,x["d"],x["p"]))
    for f in(.1,.2,.3):                        # whole book: names shuffled inside each sheet, then a share f of the words copied from the face (or leaf) mate
        for kind in("face","leaf"):
            Q=dict(P)
            for s,p in FOUR.items():
                q=[P[p[i]] for i in r.permutation(4)]; mate={}
                for x,y in PAIR[kind]: mate[x]=y; mate[y]=x
                for i,x in enumerate(NM):
                    pool=[w for l in q[NM.index(mate[x])] for w in l[0]]; Q[p[i]]=[([pool[r.integers(len(pool))] if r.random()<f else w for w in l[0]],*l[1:]) for l in q[i]]
            x=p1(T(Q),list(FOUR),draws=10,N=800); out.append(("mate",f,kind,x["d"],x["p"]))
    return out
# ---------- part 2
def faces(ss):
    o=[]
    for s in ss:
        d=R4[s]
        if "bb" in d: o.append((d["bb"],d["af"]))
        o.append((d["ab"],d["bf"]))
    return o
def linkmodel(P,ns):
    c=Counter((x[-1],y[0]) for n in ns for l in P[n] for x,y in zip(l[0],l[0][1:])); a=Counter();z=Counter()
    for (x,y),k in c.items(): a[x]+=k; z[y]+=k
    N=sum(c.values()); return lambda x,y:np.log((c[x,y]+5*a[x]*z[y]/N/5+.5)/(a[x]*z[y]/N+1.5)) if x in a and y in z else 0.
def linkz(rows,lo,r,N=1000):
    """rows: per page list of (end sign, start sign); start signs shuffled inside the page"""
    Ms=[np.array([[lo(x,y) for _,y in R] for x,_ in R]) for R in rows if len(R)>3]; n=sum(map(len,Ms)); o=sum(np.trace(m) for m in Ms)/n
    z=np.array([sum(m[np.arange(len(m)),r.permutation(len(m))].sum() for m in Ms)/n for _ in range(N)]); return o-z.mean(),(o-z.mean())/z.std(),n
def across(P,ss,r,rep=True):
    F=faces(ss); ns=sorted({n for f in F for n in f}); lo=linkmodel(P,ns); W=lambda n,i:P[n][i][0]; out={}
    out["normal next line"]=linkz([[(W(n,i)[-1][-1],W(n,i+1)[0][0]) for i in range(len(P[n])-1) if not P[n][i+1][1]] for n in ns],lo,r)
    for h in range(-4,5):
        out[f"left i, right i{h:+d}"]=linkz([[(W(a,i)[-1][-1],W(c,i+h)[0][0]) for i in range(len(P[a])) if 0<=i+h<len(P[c])] for a,c in F],lo,r)
        out[f"right i, left i{h+1:+d}"]=linkz([[(W(c,i)[-1][-1],W(a,i+h+1)[0][0]) for i in range(len(P[c])) if 0<=i+h+1<len(P[a])] for a,c in F],lo,r)
    idf=Counter(w for n in ns for l in P[n] for w in set(l[0])); N=sum(len(P[n]) for n in ns)
    ov=lambda x,y:sum(np.log(N/idf[w]) for w in set(x)&set(y))
    res={}
    for h in range(-6,7): res[h]=np.mean([ov(W(a,i),W(c,i+h)) for a,c in F for i in range(len(P[a])) if 0<=i+h<len(P[c])])
    nx={h:np.mean([ov(W(n,i),W(n,i+h)) for n in ns for i in range(len(P[n])-h)]) for h in range(1,8)}
    sh=[res[h] for h in res if h]; return out,(res[0],np.mean(sh),np.std(sh,ddof=1),sorted(sh)[-1]),nx
def p2plant(P,ss,share,r):
    """power: at the same row the right page's first word is redrawn so that it follows the end-to-start habit seen inside lines"""
    F=faces(ss); ns=sorted({n for f in F for n in f}); lo=linkmodel(P,ns); Q={n:[(list(l[0]),*l[1:]) for l in P[n]] for n in P}
    for a,c in F:
        pool=[l[0][0] for l in P[c]]
        for i in range(min(len(P[a]),len(P[c]))):
            if r.random()<share: x=P[a][i][0][-1][-1]; w=np.exp([lo(x,y[0]) for y in pool]); Q[c][i][0][0]=pool[r.choice(len(pool),p=w/w.sum())]
    return linkz([[(Q[a][i][0][-1][-1],Q[c][i][0][0][0]) for i in range(min(len(Q[a]),len(Q[c])))] for a,c in F],lo,r,300)[1]
def main():
    r=np.random.default_rng(5); P={s:text(s) for s in("ZL","IT")}; big=[str(p) for p in sorted(Path("data/raw/medieval_books").glob("*.txt")) if p.stat().st_size>80000]
    B=[a for a in ((f,k) for f in big for k in range(3))]
    with ProcessPoolExecutor(8) as ex: BO=[x for _,o in ex.map(bookjob,B) for x in o]; PL=[x for o in ex.map(plantjob,range(int(sys.argv[1]) if len(sys.argv)>1 else 40)) for x in o]
    print("CONTROL: real books used",len(big),"three starts each; planted star sections 40 per setting")
    print("four-page sheets",len(FOUR),Counter(grp(p[0]) for p in FOUR.values()))
    print("\nPART 1 same face / same leaf / leftover")
    for e in P:
        for both in(0,1):
            x=p1(T(P[e],both),list(FOUR),draws=60); print(e,"both end words out" if both else "MAIN last words out",f"n {x['n']} likeness {x['m'].round(4)} face-leaf {x['d']:+.4f} p {x['p']:.3f} votes face/leaf/left {x['votes']}")
        for k,S in(("stars","T"),("bathing","M"),("plants etc","ABCDEFGQS")): x=p1(T(P[e]),[s for s in FOUR if s[0] in S],draws=60); print("   ",e,k,f"n {x['n']} {x['m'].round(3)} face-leaf {x['d']:+.3f} p {x['p']:.3f} votes {x['votes']}")
        print("   edges",{k:(round(float(v[0]),4),round(float(v[1]),3)) for k,v in p1edge(T(P[e]),list(FOUR)).items()})
    for o in "FOI":
        q=[x for x in BO if x[0]=="p1" and x[1]==o]; s=1 if o!="F" else -1; print(f"   books written {o}: n {len(q)} right sign {np.mean([x[2]*s>0 for x in q]):.2f} right sign and p<=.05 {np.mean([x[2]*s>0 and x[3]<=.05 for x in q]):.2f} wrong sign and p<=.05 {np.mean([x[2]*s<0 and x[3]<=.05 for x in q]):.2f}")
        q=[x[2] for x in BO if x[0]=="edge" and x[1]==o]; print("      edges: own order p<=.05",round(np.mean([x[o][1]<=.05 for x in q]),2),"own order best of 6",round(np.mean([max(list(x)[:6],key=lambda k:x[k][0])==o for x in q]),2),"arrow right",round(np.mean([x["arrow "+o][0]>0 for x in q]),2),"and p<=.05",round(np.mean([x["arrow "+o][0]>0 and x["arrow "+o][1]<=.05 for x in q]),2))
    for f in(.1,.2,.3):
        for k in("face","leaf"): q=[x for x in PL if x[0]=="mate" and x[1]==f and x[2]==k]; print(f"   planted: {f:.0%} of words shared with the {k} mate: power {np.mean([(x[3]>0)==(k=='face') and x[4]<=.05 for x in q]):.2f}")
    for j in(0,1): print("   planted star drift",["all inside pages","half in jumps"][j],{o:round(np.mean([(x[3]>0)==(o!='F') and x[4]<=.05 for x in PL if x[0]=="p1" and x[1]==j and x[2]==o]),2) for o in "FOI"},"(5 star sheets)")
    print("\nPART 2 lines over the fold (link above page shuffle, z, pairs)")
    sets={"stars":[s for s in R4 if s[0]=="T"],"bathing":[s for s in FOUR if s[0]=="M"],"all":list(R4)}
    for e in P:
        for k,ss in sets.items():
            o,w,nx=across(P[e],ss,r); print(e,k,"| normal next line %+.3f z %.1f n %d"%o["normal next line"]); 
            print("    left row i to right row i  ",[round(o[f"left i, right i{h:+d}"][1],1) for h in range(-4,5)],"z, shifts -4..4, n",o["left i, right i+0"][2]); print("    right row i to left row i+1",[round(o[f"right i, left i{h+1:+d}"][1],1) for h in range(-4,5)],"z, shifts -4..4")
            print("    shared words same row %.3f, shifted mean %.3f sd %.3f max %.3f"%w,"| same page, 1..7 lines on",[round(v,3) for v in nx.values()])
    for k,ss in sets.items(): print("   power",k,{s:round(np.mean([p2plant(P["ZL"],ss,s,r)>1.64 for _ in range(60)]),2) for s in(1,.5)},"(all lines / half the lines run over)")
    print("\nPART 4 star section, Astra's sheet order; mean z of joins: page, bottom-top, words, all three")
    for e in P:
        t=T(P[e]); ix,Q=mats(t); res=p4(t); print(e); al={}
        for o in "FOI":
            for bk in(0,1): al[o,bk]=np.array([score(ix,Q,seq([SP[i] for i in p],o,bk)) for p in itertools.permutations(range(6))])
        for (o,bk,rv),v in res.items():
            if (bk,rv) in((0,0),(1,0),(0,1),(1,1)):
                A=al[o,bk^rv]; print(f"   {o}{'-' if bk^rv else ' '} pages, sheets {'103 to 105' if rv else '105 to 103'}: {v.round(2)}  share of 720 sheet orders as good {(A>=v-1e-9).mean(0).round(3)}")
        print("   bound order",score(ix,Q,sorted(ix,key=lambda n:(int(n[1:-1]),n[-1]))).round(2))
        rnd=np.array([score(ix,Q,[s[x] for s in SP for x in r.permutation(list(s))]) for _ in range(5000)]); print("   pages shuffled inside the sheets: mean",rnd.mean(0).round(2),"95%",np.quantile(rnd,.95,0).round(2),"| best of the 12 beats",{k:(rnd<max(v[k] for v in res.values())).mean().round(3) if 0 else round(float((rnd[:,k]<max(v[k] for v in res.values())).mean()),3) for k in range(4)})
        bx=np.array([max(max(score(ix,Q,q),score(ix,Q,q[::-1]),key=lambda v:v[3])[3] for o in "FOI" for bk in(0,1) for q in [[n for s,m in zip(SP,pm) for n in [s[m[NM.index(x)]] for x in (ORD[o][::-1] if bk else ORD[o]) if m[NM.index(x)] in s]]]) for pm in ([dict(enumerate(r.permutation(NM))) for _ in SP] for _ in range(1000))]); print("   p for the best of 12, all-three score, page names shuffled inside sheets:",round(float((bx>=max(v[3] for v in res.values())-1e-9).mean()),3))
    nm=["page","bottom-top","words","all three"]
    for lab,X in(("books",[(x[1],x[2]) for x in BO if x[0]=="p4"]),("planted, all inside pages",[(x[2],x[3]) for x in PL if x[0]=="p4" and x[1]==0]),("planted, half in jumps",[(x[2],x[3]) for x in PL if x[0]=="p4" and x[1]==1])):
        print("  ",lab,len(X),{n:"F/O/I right %.2f (chance .33), exact %.2f (.17), direction %.2f (.5)"%tuple(np.mean([x[1][i] for x in X],0)) for i,n in enumerate(nm)})
    print("\nPART 5 arrow inside pages, unit = one sheet step; + means 105 to 103; expected .125 if all drift is inside pages, .0625 if half")
    for e in P:
        t=T(P[e]); z=p5(t,t); print(e,"held-out sheets follow the axis r %.2f"%z["r"],"| bottom minus top, stars less others %+.3f se %.3f p %.3f"%z["page"],"(stars alone %+.3f, others %+.3f)"%(z["raw"],z["oth"]),"| back minus front of leaf %+.3f se %.3f p %.3f (F would give +.25)"%z["leaf"])
    q=[x for x in BO if x[0]=="p5"]; print("   books: arrow right %.2f, right and p<=.05 %.2f, wrong and p<=.05 %.2f"%(np.mean([x[2]*np.sign(x[4])>0 for x in q]),np.mean([x[2]*np.sign(x[4])>0 and x[3]<=.05 for x in q]),np.mean([x[2]*np.sign(x[4])<0 and x[3]<=.05 for x in q])),len(q))
    for j in(0,1): q=[x for x in PL if x[0]=="p5" and x[1]==j]; print("   planted",["all inside pages","half in jumps"][j],"arrow right %.2f, right and p<=.05 %.2f"%(np.mean([x[3]>0 for x in q]),np.mean([x[3]>0 and x[4]<=.05 for x in q])))
    G={"bathing":sum((SHEETS[s] for s in SHEETS if s[0]=="M"),[]),"label 2 plants":[n for n in PG if HAND[n]=="2" and M[n]["I"]=="H"],"label 2 text pages f85-86":[n for n in SHEETS["N1"] if HAND[n]=="2"],"label 3 plants f94-95":SHEETS["Q2"],"f58 (label 3, language A)":["f58r","f58v"]}
    for e in P:
        t=T(P[e]); print(e,"likeness of the sheets",[SHEETS[s][0][1:-1] for s in STAR],"to other sections; slope r (minus = nearer the 105 end), p of 720")
        for g,ns in list(G.items())+[("bathing + label 2 plants + label 3 plants",G["bathing"]+G["label 2 plants"]+G["label 3 plants f94-95"])]: s=near_end(t,[n for n in ns if n in P[e]]); print("   ",g,s.round(2),"r %+.2f p %.3f"%slope_p(s))
    q=[x for x in BO if x[0]=="end"]; print("   books: the first sheet is nearer the text before it than the last sheet is %.2f (.5), slope right %.2f"%(np.mean([x[2] for x in q]),np.mean([x[3] for x in q])),len(q))
def runover():
    print("\nPART 3 run-over paragraphs"); raw=b.ZR; P=text("ZL"); L=defaultdict(list)
    for m in re.finditer(r"(?m)^<(f[^>.]*)\.[^>]*,[^>]*P\w*>\s*(.*)$",raw): L[m[1]].append(m[2])
    names=[n for n in PG if re.match(r"f\d",n)]; tall="ktpfKTPF"; print("text pages",len(names),"| first line without a paragraph start:",[n for n in names if "<%>" not in L[n][0]],"| last line without a paragraph end:",[n for n in names if "<$>" not in L[n][-1]])
    for n,nx in zip(names,names[1:]):
        c=lambda l:sum(map(len,l[0]))+len(l[0]); w=[c(l) for l in P[n] if not l[2]]; full=c(P[n][-1])/np.median(w) if w else 0
        if M[n].get("I") in("S","B","T") and len(P[n])>15 and full>=.85: print(f"{n} last line {full:.0%} of normal, tall start on {nx}: {any(x in tall for x in P[nx][0][0][0][:2])}\n     ends:   {L[n][-1][:110]}\n     starts: {L[nx][0][:110]}")
    print("star pages whose first word has no tall sign in its first two places:",[(n,P[n][0][0][:3]) for s in STAR for n in SHEETS[s] if not any(x in tall for x in P[n][0][0][0][:2])])
    print("same for all text pages:",[(n,P[n][0][0][0]) for n in names if M[n].get("I") in("B","T") and not any(x in tall for x in P[n][0][0][0][:2])])
if __name__=="__main__": runover() if sys.argv[1:]==["3"] else (main(),runover())
