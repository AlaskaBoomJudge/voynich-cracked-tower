"""One real word per line? Rules in PROTOCOL.md.
 run.py plant          texts with a coded Latin word in every line, and shuffled null texts -> cache/text_*.json
 run.py score 1,3 ..   (GPU python) tiny-AI bits per word -> cache/bits_*.json
 run.py known N        N processes: tests on the planted texts -> cache/known.jsonl
 run.py show           table of the known texts
 run.py voynich        ZL and IT2a"""
import sys,json,re,os,glob,zlib; import numpy as np; from collections import Counter,defaultdict
sys.path[:0]=["cleancore"]; C_="oneword/cache/"; LEV=["random table","frequency table","after-1 table","after-2 table","rare real word","ordinary real word","half rare, half ord.","word of same page"]
def cv(w):
    for a,b in (("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): w=w.replace(a,b)
    return w
def base(which):
    """-> lines: dict p,s,b,l,top,end,w[list],why[list]"""
    import core; L=[]
    for t in core.load(which):
        if not L or (L[-1]["p"],L[-1]["l"])!=(t["p"],t["l"]): L.append(dict(p=t["p"],s=t["s"],b=t["b"],l=t["l"],top="T" in t["why"],w=[],why=[]))
        L[-1]["w"].append(cv(t["w"])); L[-1]["why"].append(t["why"])
    for i,x in enumerate(L): x["end"]=i+1==len(L) or L[i+1]["p"]!=x["p"] or L[i+1]["top"]
    return L
ok=lambda x:5<=len(x["w"])<=14
def latin():
    t=re.sub(r"[^a-z\s]"," ",open("data/raw/medieval_books/latin_herbarium_egerton747.txt",encoding="utf8").read().lower()).replace("j","i").replace("v","u").replace("w","u").split()
    return [w for w in t[3000:] if 3<=len(w)<=8]
def plant(L,lev,how,seed,LA):
    r=np.random.default_rng(seed); L=[dict(x,w=list(x["w"]),plant=-1) for x in L]
    un=Counter();b1=defaultdict(Counter);b2=defaultdict(Counter);voc=defaultdict(Counter)
    for x in L:
        for w,y in zip(x["w"],x["why"]):
            if "U" in y: continue
            voc[x["b"][0]][w]+=1; q="^^"+w
            for i in range(2,len(q)): un[q[i]]+=1;b1[q[i-1]][q[i]]+=1;b2[q[i-2:i]][q[i]]+=1
    al=[c for c,_ in Counter("".join(LA)).most_common()]; sg=[c for c,_ in un.most_common(len(al))]; rk={c:i for i,c in enumerate(al)}; ran=list(r.permutation(sg)); while_=Counter(LA); lr={w:i for i,(w,_) in enumerate(while_.most_common())}
    com={s:[w for w,_ in v.most_common()] for s,v in voc.items()}; rare={s:[w for w,c in v.items() if c<=2 and len(w)>2] for s,v in voc.items()}
    pgw=defaultdict(list)
    for x in L:
        if lev==7: pgw[x["p"]]+=[w for w,y in zip(x["w"][1:-1],x["why"][1:-1]) if "U" not in y]
    def code(w,s,x,j):
        if lev==7:   # Latin word picks a word already on this page, same length as the one replaced
            c=sorted(v for v in pgw[x["p"]] if len(v)==len(x["w"][j])); return c[zlib.crc32((w+str(seed)).encode())%len(c)]
        if lev==6: return (com[s][lr[w]%len(com[s])] if r.random()<.5 else rare[s][zlib.crc32((w+str(seed)).encode())%len(rare[s])])
        if lev==5: return com[s][lr[w]%len(com[s])]
        if lev==4: return rare[s][zlib.crc32((w+str(seed)).encode())%len(rare[s])]
        o="^^"
        for c in w:
            k=rk[c]
            if lev==0: z=ran[k%len(ran)]
            elif lev==1: z=sg[k%len(sg)]
            else:
                a=b1[o[-1]]; d=b2[o[-2:]] if lev==3 else {}; z=sorted(sg,key=lambda g:(-d.get(g,0),-a.get(g,0),-un[g]))[k%len(sg)]
            o+=z
        return o[2:]
    kind=seed%4; end=(seed//4)%2; tab={}; T=lambda k:tab.setdefault(k,int(r.integers(0,6)))
    kf=[lambda w:w[0],lambda w:w[-1],lambda w:min(len(w),9),lambda w:w][kind if how=="word" else kind%3]; fc=Counter(x["w"][0] for x in L); at=int(r.integers(len(LA)-9000)); par=(seed//2)%2; off=(seed//3)%2; kl=None; m=0
    for i,x in enumerate(L):
        new=x["top"] if par else (i==0 or L[i-1]["p"]!=x["p"])
        if new or kl is None: kl=(list(x["w"]),list(x["why"])); m=0
        else: m+=1   # line m+1 of the stretch
        at+=1
        if not ok(x): continue
        n=len(x["w"]); k=None
        if how=="word" and "U" not in x["why"][0]: k=kf(x["w"][0]); k=None if kind==3 and fc[k]<8 else k
        if how=="line" and m and m-off<len(kl[0]) and "U" not in kl[1][m-off]: k=kf(kl[0][m-off])
        t=T(k) if k is not None else int(r.integers(0,50)); j=n-2-t%(n-3) if end else 2+t%(n-3)
        if "U" in x["why"][j]: continue
        x["w"][j]=code(LA[at],x["b"][0],x,j); x["plant"]=j
    return L
def shuf(L,seed):
    r=np.random.default_rng(seed); L=[dict(x,w=list(x["w"]),why=list(x["why"]),plant=-1) for x in L]; G=defaultdict(list)
    for a,x in enumerate(L):
        if ok(x):
            for j in range(1,len(x["w"])-1): G[x["p"],j].append((a,j))
    for c in G.values():
        v=[(L[a]["w"][j],L[a]["why"][j]) for a,j in c]
        for (a,j),k in zip(c,r.permutation(len(c))): L[a]["w"][j],L[a]["why"][j]=v[k]
    return L
def score(seeds,Z=None,files=None):
    if Z is None: os.environ.update(D="80",LAY="3",HEADS="4",CTX="384",DROP="0.1"); sys.argv=["x",seeds]; sys.path.insert(0,"tinyai"); import surprise as Z,torch; torch.set_num_threads(2)
    import torch; ix=Z.ix; CT=384
    for fn in (files or sorted(glob.glob(C_+"text_*.json"))):
        out=fn.replace("text_","bits_")
        if os.path.exists(out): continue
        L=json.load(open(fn,encoding="utf8")); X=defaultdict(list); loc=defaultdict(list)
        for x in L:
            q=X[x["p"]] or X[x["p"]].extend([ix["<pg>"],ix["<U>"]]) or X[x["p"]]
            for j,w in enumerate(x["w"]):
                a=len(q); q+=[ix.get(c,ix["?"]) for c in w]+[ix["=" if x["end"] else "\n"] if j==len(x["w"])-1 else ix[" "]]; loc[x["p"]].append((a,len(q)))
        res={}
        for k in range(8):
            W=[];
            for p,x in X.items():
                if Z.f[p]!=k: continue
                n=len(x)-1; a=0; res[p]=np.zeros(n+1)
                while a<n: b=min(n,a+(CT if a==0 else 64)); st=max(0,b-CT); W.append((p,a,b,st)); a=b
            for i in range(0,len(W),64):
                w=W[i:i+64]; t=np.zeros((len(w),CT),int)
                for r_,(p,a,b,st) in enumerate(w): t[r_,:b-st]=X[p][st:b]
                with torch.no_grad(): P=sum(torch.softmax(Z.M[k,s](torch.tensor(t,device=Z.DEV)).float(),-1) for s in Z.SEEDS)/len(Z.SEEDS)
                P=P.cpu().numpy()
                for r_,(p,a,b,st) in enumerate(w):
                    y=np.array(X[p][a+1:b+1]); q=P[r_,a-st:b-st]; v=q[np.arange(b-a),y]; e=np.isin(y,Z.END); v[e]=q[e][:,Z.END].sum(1); res[p][a+1:b+1]=-np.log2(np.maximum(v,1e-12))
        c=Counter(); o=[]
        for x in L:
            v=[]
            for _ in x["w"]: a,b=loc[x["p"]][c[x["p"]]]; c[x["p"]]+=1; v.append(round(float(res[x["p"]][a:b].sum()),3))
            o.append(v)
        json.dump(o,open(out,"w")); print(out,round(np.mean([z for v in o for z in v]),3),flush=True)
def retrain(names):
    """what if the AI had learned on the coded text itself: 8 new copies per text, one seed, own sheet always left out; then the same bits"""
    os.environ.update(D="80",LAY="3",HEADS="4",CTX="384",DROP="0.1",STEPS="5000"); sys.argv=["x"]; sys.path.insert(0,"tinyai"); import gpt2 as G,torch,types; torch.set_num_threads(2); f=G.folds(); ix=G.ix
    for nm in names.split(","):
        if os.path.exists(C_+f"bits_R{nm}.json"): continue
        L=json.load(open(C_+f"text_{nm}.json",encoding="utf8")); X=defaultdict(lambda:[ix["<pg>"],ix["<U>"]])
        for x in L:
            for j,w in enumerate(x["w"]): X[x["p"]]+=[ix.get(c,ix["?"]) for c in w]+[ix["=" if x["end"] else "\n"] if j==len(x["w"])-1 else ix[" "]]
        X={p:np.array(v) for p,v in X.items()}; M={}
        for k in range(8): m,v,st=G.train([x for p,x in X.items() if f[p] not in(k,(k+1)%8)],[x for p,x in X.items() if f[p]==(k+1)%8],1,log=lambda *a,**b:0); m.eval(); M[k,1]=m; print(nm,k,round(v,3),st,flush=True)
        json.dump(L,open(C_+f"text_R{nm}.json","w",encoding="utf8")); Z=types.SimpleNamespace(ix=ix,f=f,M=M,SEEDS=[1],DEV=G.DEV,END=[ix[c] for c in " \n="]); score(None,Z,[C_+f"text_R{nm}.json"])
def count_bits(L):
    """word rarity plus sign triples, same style, own sheet left out"""
    S=defaultdict(lambda:[Counter() for _ in range(4)]); st={}
    for x in L:
        st[x["s"]]=x["b"][0]
        for w,y in zip(x["w"],x["why"]):
            if "U" in y: continue
            c=S[x["s"]]; c[0][w]+=1; q="^^"+w+"$"
            for i in range(2,len(q)): c[3][q[i-2:i+1]]+=1;c[3][q[i-2:i]+"."]+=1;c[2][q[i-1:i+1]]+=1;c[2][q[i-1]+"."]+=1;c[1][q[i]]+=1;c[1]["."]+=1
    tot={z:[Counter() for _ in range(4)] for z in "AB"}
    for s,c in S.items():
        for a,b in zip(tot[st[s]],c): a.update(b)
    N={z:sum(t[0].values()) for z,t in tot.items()}; O={s:sum(c[0].values()) for s,c in S.items()}; memo={}; out=[]
    for x in L:
        s=x["s"];T=tot[st[s]];c=S[s];v=[]; g=lambda n,k:T[n][k]-c[n][k]
        for w,y in zip(x["w"],x["why"]):
            if (s,w) not in memo:
                q="^^"+w+"$"; lp=0
                for i in range(2,len(q)):
                    p=(g(1,q[i])+.5)/(g(1,".")+15); p=(g(2,q[i-1:i+1])+3*p)/(g(2,q[i-1]+".")+3); p=(g(3,q[i-2:i+1])+3*p)/(g(3,q[i-2:i]+".")+3); lp+=np.log2(p)
                memo[s,w]=-np.log2(.5*g(0,w)/(N[st[s]]-O[s])+.5*2**lp)
            v.append(memo[s,w])
        out.append(v)
    return out
def cells(L,B):
    """candidates with habits taken out: normal scores, one row per surprise kind"""
    from scipy.stats import norm,rankdata
    R=[]; 
    for a,x in enumerate(L):
        if not ok(x): continue
        n=len(x["w"])
        for j in range(1,n-1):
            if "U" in x["why"][j]: continue
            R.append((a,j,n-1-j,min(len(x["w"][j]),9),x["top"],"D" in x["why"][j],j==x.get("plant",-1),*(b[a][j] for b in B)))
    A=np.array(R,float); a,j,e,ln=A[:,:4].astype(int).T; pg=np.unique([L[i]["p"] for i in a],return_inverse=True)[1]; bl=np.unique([L[i]["b"] for i in a],return_inverse=True)[1]
    def dum(v): return (v[:,None]==np.unique(v)[None,1:]).astype(float)
    top=A[:,4].astype(int); X=np.hstack([(pg[:,None]==np.arange(pg.max()+1)).astype(float),dum(ln*10+bl),dum(np.minimum(j,6)*2+top),dum(np.minimum(e,6)*2+top),A[:,5:6]]); Z=[]
    for y in A[:,7:].T:
        q=y-X@np.linalg.lstsq(X,y,rcond=None)[0]; z=np.zeros(len(q))
        for k in np.unique(ln): m=ln==k; z[m]=norm.ppf((rankdata(q[m])-.5)/m.sum())
        Z.append(z)
    sh=np.unique([L[i]["s"] for i in a],return_inverse=True)[1]
    return dict(a=a,j=j,e=e,pg=pg,sh=sh,top=top,pl=A[:,6]>0,Z=np.array(Z))
def maxp(S):
    """S[0]=real, rest shuffles; variants in columns -> p of best variant, z of each"""
    m,s=S[1:].mean(0),S[1:].std(0)+1e-12; z=(S-m)/s; M=z.max(1); return float((M[1:]>=M[0]-1e-12).mean()*(len(S)-1)/len(S)+1/len(S)),z[0]
def grp(L,c): u,i=np.unique(c["a"],return_inverse=True); return u,i
TH=(8,6,10)
def test1(L,c,n,rng,names=False):
    u,li=grp(L,c); nl=len(u); nc=np.bincount(li); pg=c["pg"]; gr=pg*20+c["j"]; order0=np.argsort(gr,kind="stable"); V=[]
    for z in c["Z"]:
        o=np.lexsort((z,pg)); cnt=np.bincount(pg); st=np.cumsum(cnt)-cnt; rk=np.empty(len(z)); rk[o]=np.arange(len(z))-st[pg[o]]; fr=(rk+.5)/cnt[pg]; V.append(([fr>1-1/t for t in TH],z))
    rate=[[np.bincount(pg,q)/np.bincount(pg) for q in v[0]] for v in V]; lp=pg[np.unique(li,return_index=True)[1]]; ls=c["sh"][np.unique(li,return_index=True)[1]]; nS=ls.max()+1
    S=np.zeros((n+1,8,nS)); info=[]
    for b in range(n+1):
        if b: p=np.empty(len(gr),int); p[order0]=np.lexsort((rng.random(len(gr)),gr))
        else: p=np.arange(len(gr))
        for v,(Q,z) in enumerate(V):
            for t,q in enumerate(Q):
                k=np.bincount(li,q[p],nl); S[b,v*4+t]=np.bincount(ls,-(k-rate[v][t][lp]*nc)**2,nS)
                if v*4+t in(0,4): info.append((v,b,(k==0).mean(),(k==1).mean(),(k>=2).mean()))
            y=z[p]; o=np.lexsort((-y,li)); f=np.cumsum(nc)-nc; g=np.where(nc>1,y[o[f]]-y[o[np.minimum(f+1,len(o)-1)]],0); S[b,v*4+3]=np.bincount(ls,g,nS)
    p,z=maxp(S.sum(2)); sz=(S[0]-S[1:].mean(0))/(S[1:].std(0)+1e-9)   # sheets as units: random signs
    tt=lambda x:x.mean(-1)/(x.std(-1)/np.sqrt(x.shape[-1])+1e-12); f=rng.choice([-1,1],(2000,1,nS)); ps=float(((tt(sz*f).max(1)>=tt(sz).max()).sum()+1)/2001)
    I=np.array(info); inf=[[*I[(I[:,0]==v)&(I[:,1]==0)][0,2:],*I[(I[:,0]==v)&(I[:,1]>0)][:,2:].mean(0)] for v in(0,1)]
    return dict(p=max(p,ps),pshuf=p,psheet=ps,z=z.tolist(),info=np.array(inf).tolist())
def halves(sh,L,c):
    b={}; 
    for i,a in zip(sh,c["a"]): b[i]=L[a]["b"]
    H=[]
    for r in range(2):
        g=np.random.default_rng(100+r); h=np.zeros(max(b)+1,int); k=0
        for bl in sorted(set(b.values())):
            for i in g.permutation([i for i in b if b[i]==bl]): h[i]=k%2; k+=1
        H.append(h)
    return H
def odd(c,m,li,nl):
    """is it the oddest candidate of its line, minus chance; minus the habit of the place"""
    E=[]
    for z in c["Z"]:
        y=np.where(m,z,-99); o=np.lexsort((-y,li)); f=np.r_[True,li[o][1:]!=li[o][:-1]]; e=np.zeros(len(li)); e[o[f]]=1; n=np.bincount(li,m,nl)[li]; e=np.where(m&(n>1),e-1/np.maximum(n,1),0); E.append(e)
    return E
def fit(e,k,j,h,K):
    """learn key x place table on one half, score on the other; both ways"""
    c=k*15+j; A=[np.bincount(c[h==i],e[h==i],K*15) for i in(0,1)]; n=[np.bincount(c[h==i],e[h==i]!=0,K*15)+10 for i in(0,1)]; q=(A[0]/n[0]*A[1]).reshape(K,15)[:-1].sum()+(A[1]/n[1]*A[0]).reshape(K,15)[:-1].sum(); return q
def cats(ws,bad,com):
    o=[]
    for f in (lambda w:w[0],lambda w:w[-1],lambda w:min(len(w),9),lambda w:w if w in com else "other"):
        v=[None if b else str(f(w)) for w,b in zip(ws,bad)]; u={x:i for i,x in enumerate(sorted({x for x in v if x is not None}))}; o.append((np.array([len(u) if x is None else u[x] for x in v]),len(u)+1))
    return o
def demean(E,J): 
    o=[]
    for e in E: 
        m=e!=0; n=np.bincount(J,m,15); s=np.bincount(J,e,15)/np.maximum(n,1); o.append(np.where(m,e-s[J],0))
    return o
def test2(L,c,n,rng):
    u,li=grp(L,c); X=[L[a] for a in u]; E=odd(c,c["j"]>1,li,len(u)); fw=[x["w"][0] for x in X]; bad=["U" in x["why"][0] for x in X]; cc=Counter(fw); K=cats(fw,bad,{w for w in cc if cc[w]>=8})
    pg=c["pg"][np.unique(li,return_index=True)[1]]*4+np.array([x["top"] for x in X])*2+np.array(bad); H=[h[c["sh"]] for h in halves(c["sh"],L,c)]; o0=np.argsort(pg,kind="stable"); PO=[(c[q],demean(E,c[q])) for q in "je"]; S=np.zeros((n+1,16))
    for b in range(n+1):
        p=np.arange(len(u))
        if b: p[o0]=np.lexsort((rng.random(len(u)),pg))
        S[b]=[sum(fit(e,k[p][li],J,h,z) for h in H) for v in(0,1) for k,z in K for J,D in PO for e in (D[v],)]
    p,z=maxp(S); return dict(p=p,z=z.tolist())
def test3(L,c,n,rng):
    u,li=grp(L,c); nl=len(u); E=odd(c,c["j"]>0,li,nl); W=[];bad=[];gid=[]; ptr=np.full((4,nl),-1); at={a:i for i,a in enumerate(u)}
    for par in(0,1):
        s0=None
        for a,x in enumerate(L):
            if (x["top"] if par else 0) or a==0 or L[a-1]["p"]!=x["p"]: s0=len(W); W+=x["w"]; bad+=["U" in y for y in x["why"]]; gid+=[a*2+par]*len(x["w"]); m=0; nk=len(x["w"]); continue
            m+=1
            if a in at:
                for off in(0,1):
                    if m-off<nk: ptr[par*2+off,at[a]]=s0+m-off
    K=cats(W,bad,())[:3]; gid=np.array(gid); H=[h[c["sh"]] for h in halves(c["sh"],L,c)]; S=np.zeros((n+1,48)); o0=np.argsort(gid,kind="stable"); PO=[]
    for t in range(4):
        q=ptr[t][li]; m=q>=0
        for J in "je": PO.append((t,[demean([np.where(m,e,0)],c[J])[0][m] for e in E],c[J][m],q[m],[h[m] for h in H]))
    for b in range(n+1):
        p=np.arange(len(W))
        if b: p[o0]=np.lexsort((rng.random(len(W)),gid))
        S[b]=[sum(fit(D[v],k[p[q]],J,h,z) for h in hh) for v in(0,1) for k,z in K for t,D,J,q,hh in PO]
    p,z=maxp(S); return dict(p=p,z=z.tolist())
N1=[f"{s}, {t}" for s in("AI","count") for t in("steady 1/8","steady 1/6","steady 1/10","gap")]
KN=["first sign","last sign","length","whole word"]; N2=[f"{s}, {k}, from {e}" for s in("AI","count") for k in KN for e in("start","end")]
N3=[f"{s}, {k}, {q} line, word j to line {o}, from {e}" for s in("AI","count") for k in KN[:3] for q in("page's","paragraph's") for o in("j","j+1") for e in("start","end")]
def alltests(L,bits,n,seed=0):
    c=cells(L,[bits,count_bits(L)]); r=np.random.default_rng(seed); o=dict(t1=test1(L,c,n,r),t2=test2(L,c,n,r),t3=test3(L,c,n,r),cells=len(c["a"]),lines=len(set(c["a"])))
    if c["pl"].any():
        u,li=grp(L,c); m=c["pl"]; o["z"]=[float(z[m].mean()) for z in c["Z"]]; o["top"]=[]
        for z in c["Z"]: w=np.zeros(len(u))-99; np.maximum.at(w,li,z); o["top"].append(float((z[m]>=w[li[m]]).mean()))
        o["bits"]=[float(np.mean([bits[a][j]-0 for a,j in zip(c["a"][m],c["j"][m])])),float(np.mean([bits[a][j] for a,j in zip(c["a"][~m],c["j"][~m])]))]
    return o
def job(fn):
    L=json.load(open(fn,encoding="utf8")); o=alltests(L,json.load(open(fn.replace("text_","bits_"))),400,zlib.crc32(fn.encode())); return dict(name=os.path.basename(fn)[5:-5],**o)
if __name__=="__main__":
    M=sys.argv[1]
    if M=="plant":
        Z=base("ZL"); LA=latin(); wr=lambda n,L:json.dump(L,open(C_+f"text_{n}.json","w",encoding="utf8"))
        for lev in range(6):
            for how,k in(("word",12),("line",12),("random",4)):
                for s in range(k): wr(f"L{lev}_{how}_{s:02d}",plant(Z,lev,how,s,LA))
        for s in range(24): wr(f"null_{s:02d}",shuf(Z,s))
        wr("zz_ZL",Z); wr("zz_IT",base("IT"))
        for lev in range(6): x=plant(Z,lev,"word",1,LA); print(LEV[lev]," ".join(y["w"][y["plant"]] for y in x if y["plant"]>0)[:160])
    if M=="plant2":
        Z=base("ZL"); LA=latin()
        for lev in(6,7):
            for how in("word","line"):
                for q in range(8): json.dump(plant(Z,lev,how,q,LA),open(C_+f"text_L{lev}_{how}_{q:02d}.json","w",encoding="utf8"))
    if M=="retrain": retrain(sys.argv[2])
    if M=="score": score(sys.argv[2])
    if M=="known":
        from multiprocessing import Pool
        fs=[f for f in sorted(glob.glob(C_+"text_*.json")) if "zz_" not in f and os.path.exists(f.replace("text_","bits_"))]; done=set()
        if os.path.exists(C_+"known.jsonl"): done={json.loads(l)["name"] for l in open(C_+"known.jsonl")}
        with Pool(int(sys.argv[2])) as P, open(C_+"known.jsonl","a") as g:
            for o in P.imap_unordered(job,[f for f in fs if os.path.basename(f)[5:-5] not in done]): g.write(json.dumps(o)+"\n"); g.flush()
    if M=="show":
        R=[json.loads(l) for l in open(C_+"known.jsonl")]; a=.05/3; sh=lambda v:f"{sum(v):2d}/{len(v):<2d}"
        print(f"KNOWN TEXTS, {len(R)} texts. Found = p <= {a:.4f} (three tests). AI/count: planted words' oddness in standard units, and how often the planted word is the oddest candidate of its line")
        for lev in range(8):
            X=[r for r in R if r["name"].startswith(f"L{lev}_")]; f=lambda h,t,k=None:sh([r[t]["p"]<=a for r in X if h in r["name"]])
            print(f"{LEV[lev]:19s} oddness {np.mean([r['z'][0] for r in X]):+.2f} {np.mean([r['z'][1] for r in X]):+.2f}  oddest {np.mean([r['top'][0] for r in X]):.0%} {np.mean([r['top'][1] for r in X]):.0%} | test 1 all {f('_','t1')} | key in first word: test 2 {f('word','t2')} | key in first line: test 3 {f('line','t3')} | place at random: test 2 {f('random','t2')} test 3 {f('random','t3')} | mean z test1 AI 1/8 {np.mean([r['t1']['z'][0] for r in X]):+.1f} gap {np.mean([r['t1']['z'][3] for r in X]):+.1f}, count 1/8 {np.mean([r['t1']['z'][4] for r in X]):+.1f} gap {np.mean([r['t1']['z'][7] for r in X]):+.1f}")
        for r in R:
            if r["name"][0]=="R": n=r["name"]; print(f"AI RETRAINED on the coded text, {LEV[int(n[2])]}, key in first {n[4:8]}: oddness {r['z'][0]:+.2f}, oddest {r['top'][0]:.0%} | "+", ".join(f"test {t[1]} p {r[t]['p']:.3f} best z {max(r[t]['z']):+.1f}" for t in("t1","t2","t3"))+f" | AI alone, best z: test 1 {max(r['t1']['z'][:4]):+.1f}, test 2 {max(r['t2']['z'][:8]):+.1f}, test 3 {max(r['t3']['z'][:24]):+.1f}")
        X=[r for r in R if "null" in r["name"]]; print("shuffled Voynich, no plant: false alarms at .05: "+", ".join(f"test {t[1]} {sh([r[t]['p']<=.05 for r in X])}" for t in("t1","t2","t3")))
    if M=="voynich":
        for f in("ZL","IT"):
            L=json.load(open(C_+f"text_zz_{f}.json",encoding="utf8")); o=alltests(L,json.load(open(C_+f"bits_zz_{f}.json")),5000,1); json.dump(o,open(C_+f"res_{f}.json","w")); print(f"\n== {f}: {o['lines']} lines, {o['cells']} candidates")
            for t,N in(("t1",N1),("t2",N2),("t3",N3)):
                r=o[t]; z=np.array(r["z"]); i=np.argsort(-z); print(f"test {t[1]}: p {r['p']:.4f}, times three {min(1,3*r['p']):.3f} | best: "+"; ".join(f"{N[k]} z {z[k]:+.2f}" for k in i[:3])+f" | worst {N[i[-1]]} z {z[i[-1]]:+.2f}")
            print("  test 1: shuffle p %.4f, sheets p %.4f; all z: "%(o["t1"]["pshuf"],o["t1"]["psheet"])+"; ".join(f"{a} {b:+.2f}" for a,b in zip(N1,o["t1"]["z"])))
            for s,v in zip(("AI","count"),o["t1"]["info"]): print(f"  {s}: lines with 0 / 1 / 2+ odd words (top 1/8) {v[0]:.3f} {v[1]:.3f} {v[2]:.3f}, shuffled {v[3]:.3f} {v[4]:.3f} {v[5]:.3f}")
        a,b=[json.load(open(C_+f"res_{f}.json")) for f in("ZL","IT")]
        for t,N in(("t1",N1),("t2",N2),("t3",N3)): k=int(np.argmax(a[t]["z"])); print(f"best ZL variant of test {t[1]} ({N[k]}): ZL z {a[t]['z'][k]:+.2f}, IT2a z {b[t]['z'][k]:+.2f}")
