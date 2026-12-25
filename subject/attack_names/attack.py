"""attack on subject/names. parts: python attack.py A|B|C|D|E"""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+"/../names")
import core; from core import *
def vlines(h,l,kind,unit="page",comma=True,edges=False):
    """like core.voynich but keeps line starts and paragraph starts; comma=False: doubtful spaces are not spaces"""
    raw=open(Rt+"/data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace").read()
    meta={m[1]:dict(re.findall(r"\$(\w)=(\w)",m[2])) for m in re.finditer(r"(?m)^<(f[^.>,\s]+)>\s*<!([^>]*)>",raw)}
    U=[];I=[];P=[];cur=None;new=True   # P: per word flags 0 normal, 1 line start, 2 paragraph start ; 
    Ln=[]
    for x in raw.split("\n"):
        m=re.match(r"<(f[^.>,\s]+)>",x)
        if m: cur=m[1]; new=True; continue
        m=re.match(r"<f[^>]*?,[@+*=&~/!]*(P\w*)[^>]*>\s*(.*)",x); g=meta.get(cur,{})
        if not m or (g.get("H"),g.get("L"),g.get("I"))!=(h,l,kind): continue
        t=m[2]; top="<%>" in t; t=re.sub(r"<->",".",t); t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"@\d+;","?",t); t=re.sub(r"[{}']","",t)
        if not comma: t=t.replace(",","")
        q=[join(w) for w in re.split(r"[.,\s]+",t) if w and "?" not in w]
        if new or (unit=="par" and top): U.append([]); I.append(cur); Ln.append([]); new=False
        Ln[-1].append((len(U[-1]),top)); U[-1]+=q
    k=[i for i,u in enumerate(U) if len(u)>=(30 if unit=="page" else 12)]
    return [U[i] for i in k],[I[i] for i in k],[Ln[i] for i in k]
def prof(q,D,rare=.005,lo=0):
    N=Counter(q);T=len(q);c=np.zeros(T+1);at=defaultdict(list)
    for i,w in enumerate(q):
        if N[w]>1 and lo*T<N[w]<=max(4,rare*T): at[w].append(i)
    for p in at.values():
        for i,x in enumerate(p):
            for y in p[i+1:]:
                if y-x>D: break
                c[x+1:y+1]+=1
    return c
def bt(U,D,rng,rare=.005,R=4000,null="free",cand=None):
    q=[w for u in U for w in u]; n=len(q); b0=np.cumsum([len(u) for u in U])[:-1]; c=prof(q,D,rare); b=b0[(b0>=D)&(b0<=n-D)]; o=c[b].sum()
    if null=="free": r=np.array([c[rng.integers(D,n-D,len(b))].sum() for _ in range(R)])
    elif null=="slide":  # all borders move together, spacing kept
        r=np.array([c[(b0+k)%n].sum() for k in range(1,n)]); o=c[b0].sum()
    elif null=="cand":
        cand=np.array([x for x in cand if D<=x<=n-D]); r=np.array([c[rng.choice(cand,len(b),replace=False)].sum() for _ in range(R)])
    return f"{o/max(1e-9,r.mean()):.2f}({(1+(r<=o).sum())/(len(r)+1):.4f})"
def passed(s): return float(s.split("(")[1][:-1])<=.008
if __name__=="__main__":
  part=sys.argv[1]; r=np.random.default_rng(11)
  if part=="A":
    print("free = the study's null; slide = whole border comb moved along; lines = only real line starts; pars = only real paragraph starts; notop = first line of every paragraph dropped")
    for sec,k in SEC.items():
      D={"page":40,"par":20}[k[3]]
      for comma in(True,False):
        U,ids,L=vlines(*k,comma=comma); off=np.cumsum([0]+[len(u) for u in U]); ls=[off[i]+a for i,z in enumerate(L) for a,_ in z]; ps=[off[i]+a for i,z in enumerate(L) for a,t in z if t]
        assert not comma or U==voynich(*k)[0]
        print(f"{sec:34s}{'' if comma else 'commas joined '} words {off[-1]}",*(f"{n} {bt(U,D,r,null=n)}" for n in("free","slide")),"lines",bt(U,D,r,null="cand",cand=ls),"pars",bt(U,D,r,null="cand",cand=ps) if k[3]=="page" and len(set(ps))>1.5*len(U) else "-",flush=True)
        if comma:
          X=[]
          for u,z in zip(U,L):
            z2=z+[(len(u),0)]; X.append([w for (a,t),(b,_) in zip(z2,z2[1:]) if not t for w in u[a:b]])
          X=[x for x in X if len(x)>=(30 if k[3]=="page" else 12)]
          print("     notop",len(X),bt(X,D,r)); Y=[u[z[1][0]:] if len(z)>1 else u for u,z in zip(U,L)]; print("     first line of page/par only dropped",bt([y for y in Y if len(y)>=12],D,r))
          print("     distance x rarity:"," ".join(f"D{d}/{100*q:g}%:{bt(U,d,r,q)}" for d in(10,20,40,80,150) for q in(.002,.005,.01)),flush=True)
  if part=="B":
    print("what does the test see in books? all / names made unique / only names kept in place, other words dealt; share of 12 draws that pass, median ratio")
    for sec,k in SEC.items():
      V,_=voynich(*k); lens=[len(u) for u in V]; D={"page":40,"par":20}[k[3]]; print("==",sec)
      for n in["egerton","macerlat","macercas","crescenzi","pozzuoli","stars"]:
        B=book(n); res=defaultdict(list); z=0
        for s in range(12):
          U,nm=shape(B,lens,np.random.default_rng([99,s])); 
          if len(U)<8: break
          z=len(U); f=n=="crescenzi"; c=[0]; M=[[isname(w,N,f) for w in u] for u,N in zip(U,nm)]
          def uq(): c[0]+=1; return f"#{c[0]}"
          A=[[uq() if m else w for w,m in zip(u,mm)] for u,mm in zip(U,M)]
          rest=[w for u,mm in zip(U,M) for w,m in zip(u,mm) if not m]; rest=iter([rest[i] for i in r.permutation(len(rest))]); O=[[w if m else next(rest) for w,m in zip(u,mm)] for u,mm in zip(U,M)]
          for a,X in(("all",U),("no names",A),("only names",O)): res[a].append(bt(X,D,r,R=1000))
        if z: print(f"  {n:10s}{z:4d} units "," ".join(f"{a}: {np.mean([passed(x) for x in v]):.2f} ({np.median([float(x.split('(')[0]) for x in v]):.2f})" for a,v in res.items()),flush=True)
  if part=="C":
    print("real name patterns (places and spellings of the name in real entries) laid on Voynich pages in place of the words there; share of 20 draws that pass; same on Voynich words dealt")
    for sec,k in SEC.items():
      V,_=voynich(*k); lens=[len(u) for u in V]; D={"page":40,"par":20}[k[3]]; print("==",sec)
      for n in["egerton","macerlat","macercas","crescenzi","pozzuoli","stars"]:
        B=book(n); a=[];b=[];cnt=[]
        for s in range(20):
          U,nm=shape(B,lens,np.random.default_rng([98,s]))
          if len(U)<8: break
          M=[[(i,w) for i,w in enumerate(u) if isname(w,N,n=="crescenzi")] for u,N in zip(U,nm)]; cnt+=[len(m) for m in M]
          for T,o in((V,a),(deal(V,r),b)):
            X=[list(u) for u in T]; pool=[M[int(i)] for i in (r.permutation(len(M)) if len(M)>=len(X) else r.integers(0,len(M),len(X)))]
            for j,(x,m) in enumerate(zip(X,pool)):
              for i,w in m:
                if i<len(x): x[i]=f"#{j}:{w}"
            o.append(bt(X,D,r,R=1000))
        if a: f=lambda v:f"{np.mean([passed(x) for x in v]):.2f} (median ratio {np.median([float(x.split('(')[0]) for x in v]):.2f})"; print(f"  {n:10s} uses 1:{np.mean(np.array(cnt)==1):.2f} 2:{np.mean(np.array(cnt)==2):.2f} 3+:{np.mean(np.array(cnt)>2):.2f}  on Voynich {f(a)}  on dealt {f(b)}",flush=True)
  if part=="D":
    print("heavier loose spelling: each word has m spellings, always one of them at random; share of 10 egerton draws passing")
    for sec,k in SEC.items():
      V,_=voynich(*k); lens=[len(u) for u in V]; D={"page":40,"par":20}[k[3]]; o=[]
      for m in(1,2,4,8,16):
        z=[]
        for s in range(10):
          U,_=shape(book("egerton") if s==0 else BK,lens,np.random.default_rng([97,s])) if s else shape(globals().setdefault("BK",book("egerton")),lens,np.random.default_rng([97,0]))
          A=[x for u in U for w in u for x in w]; W={}
          def f(w):
            if w not in W: W[w]=[w]+[edit(w,A,r) for _ in range(m-1)]
            return W[w][r.integers(m)]
          z.append(bt([[f(w) for w in u] for u in U],D,r,R=1000))
        o.append(f"m={m}: {np.mean([passed(x) for x in z]):.1f} ({np.median([float(x.split('(')[0]) for x in z]):.2f})")
      print(sec,"  ".join(o),flush=True)
  if part=="E":
    print("false alarms: dealt / near copier (Voynich words) / running books, share of 200 (books 40) with chance <=.05 and <=.008")
    for sec,k in SEC.items():
      V,_=voynich(*k); D={"page":40,"par":20}[k[3]]; o=[]; lens=[len(u) for u in V]
      p=lambda s: float(s.split("(")[1][:-1])
      for n,g in(("dealt",lambda:deal(V,r)),("near .4/40",lambda:copier(V,r,.4,40)),("near .5/15",lambda:copier(V,r,.5,15))):
        z=np.array([p(bt(g(),D,r,R=500)) for _ in range(150)]); o.append(f"{n}: {np.mean(z<=.05):.2f} {np.mean(z<=.008):.3f}")
      for n in("platearius","scot","torrella","tratados"):
        w=[x for _,b in book(n) for x in b]; h=max(1,len(w)-sum(lens)); z=[]
        for _ in range(40): a=int(r.integers(0,h)); z.append(p(bt(cut(w[a:],[[0]*l for l in lens]),D,r,R=500)))
        z=np.array(z); o.append(f"{n}: {np.mean(z<=.05):.2f} {np.mean(z<=.008):.3f}")
      print(sec," | ".join(o),flush=True)
