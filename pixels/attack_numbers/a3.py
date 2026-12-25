import sys; sys.path.insert(0,"pixels/attack_numbers")
from lib import *
import copy
PG=load("data/raw/zl/ZL3b-n.txt"); M=metas(PG); o=prep(PG,M)
def masks(o): h=np.array([g[0] for g in o.g]); A=np.array([g[1] for g in o.g]); I=np.array([g[2] for g in o.g]); ok=np.isin(A,["A","B"]); return {"scribe 1":ok&(h=="1"),"scribes 2+3":ok&np.isin(h,["2","3"]),"bathing":ok&(h=="2")&(I=="B"),"stars":ok&(h=="3")&(I=="S")}
MK=masks(o)
def one(o,ok,**k): return est(o,table(o,ok,PG,**k),far(o,ok,k.get("ident_out",False)))
def fade(o,ok):
    F=far(o,ok); a,b,dp,st,s,n,bn=table(o,ok,PG,samepar=None); f=np.array([F.get(g,0) for g in o.g[a]]); q=lambda m:(s-f*n)[m].sum()/n[m].sum(); return 1-q((dp==0)&(bn==5))/q((dp==0)&(bn==1))
print("fade 100-140 against 8-25 words, same page:",{k:round(float(fade(o,m)),2) for k,m in MK.items()})
# 1. move the page breaks: real place should be the peak
print("JUMP when all page breaks are slid by part of a page (0 = true place)")
runs=[];pp=sorted(set(o.page)); 
for p in pp:
    g=o.g[o.page==p][0]
    if runs and runs[-1][0]==g and runs[-1][1][-1]==p-1: runs[-1][1].append(p)
    else: runs.append((g,[p]))
def slide(d,signed=0):
    page=o.page.copy()
    for g,ps in runs:
        for p in ps[1:]:
            m=np.flatnonzero(o.page==p); k=int(round(abs(d)*len(m)))
            if d>0: page[m[:k]]=p-1
        if d<0:
            for p in ps[:-1]: m=np.flatnonzero(o.page==p); k=int(round(-d*len(m))); page[m[len(m)-k:]]=p+1 if k else page[m[len(m)-k:]]
    return page
q=copy.copy(o)
for d in(-.4,-.3,-.2,-.1,0,.1,.2,.3,.4,.5):
    q.page=slide(d); print("  %+.1f"%d," ".join("%s %.1f"%(k,1000*one(q,m)[2]) for k,m in MK.items()),flush=True)
# 2. fakes in this version
bypage={p:[w for i in np.flatnonzero(o.page==p) for w in o.W[i]] for p in pp}
def fk(kind):
    W=[]; 
    pos={}
    for g,ps in runs:
        for t,p in enumerate(ps):
            m=np.flatnonzero(o.page==p)
            for c,i in enumerate(m): pos[i]=(t+(c+.5)/len(m)-.5,ps)
    grp={}
    for p in pp: grp.setdefault(o.g[o.page==p][0],[]).append(p)
    own={}
    for i,u in enumerate(o.W):
        x,ps=pos[i]; t=[]
        for _ in u:
            if kind=="page": s=o.page[i]
            elif kind=="paragraph": s=own.setdefault(o.par[i],grp[o.g[i]][rng.integers(len(grp[o.g[i]]))])
            else: a=int(np.floor(x)); s=ps[min(len(ps)-1,max(0,a+(rng.random()<x-a)))]
            v=bypage[s]; t.append(v[rng.integers(len(v))])
        W.append(t)
    return W
for kind in("page","drift","paragraph"):
    R={k:[] for k in MK}
    for _ in range(8):
        z=prep(PG,M,W=fk(kind),base=copy.copy(o))
        for k,m in MK.items(): r=one(z,m); R[k].append((r[2]*1000,r[3],fade(z,m)))
    for k,v in R.items(): v=np.array(v); print("FAKE",kind,k,"jump",np.median(v[:,0]).round(1),v[:,0].min().round(1),v[:,0].max().round(1),"| cliff",np.median(v[:,1]).round(2),v[:,1].min().round(2),v[:,1].max().round(2),"| fade",np.median(v[:,2]).round(2),v[:,2].min().round(2),v[:,2].max().round(2),flush=True)
# 3. size: share of words
for k,m in MK.items():
    J=np.zeros(60);Sn=np.zeros(60);D=np.zeros(60); t=table(o,m,PG); a,b,dp,st,_,n,bn=t; keep=np.flatnonzero(m)
    for f in range(60):
        x=o.X[:,f].astype(float); s=x[a]*x[b]; F={}
        for g in set(o.g[m]):
            i=np.flatnonzero(m&(o.g==g)); kk=np.abs(o.page[i][:,None]-o.page[i][None])>=4
            if kk.sum(): F[g]=(np.outer(x[i],x[i])*kk).sum()/(np.outer(o.n[i],o.n[i])*kk).sum()
        r=est(o,(a,b,dp,st,s,n,bn),F); J[f]=r[2]; D[f]=r[1]; Sn[f]=r[0]
    out=[]
    for j,nm in enumerate(("start","middle","end")):
        q_=slice(20*j,20*j+20); p=o.fr[q_]; c=.5*np.sqrt(2/np.pi)
        out.append("%s: jump %.0f%%, all page-to-page %.0f%%"%(nm,100*c*np.sqrt(2*max(0,J[q_].mean()))*np.sqrt(p).sum(),100*c*np.sqrt(2*max(0,Sn[q_].mean()))*np.sqrt(p).sum())+" (feature by feature jump %.0f%%)"%(100*c*(np.sqrt(2*np.maximum(0,J[q_])*p)).sum()))
    print("SIZE",k,"least share of words to swap, neighbouring page |"," | ".join(out))
    lab=[]
    for j in range(3):
        c=Counter(parts(w)[j] for u in o.W for w in u); lab+=[("start ","mid ","end ")[j]+(x or "(none)") for x,_ in c.most_common(20)]
    e=np.argsort(-J)[:8]; print("   main movers",[(lab[i],"%.1f%% +- %.1f"%(100*o.fr[i],100*np.sqrt(max(0,J[i])*o.fr[i]))) for i in e],"share of whole jump, top 8: %.2f"%(J[e].sum()/J.sum()))
