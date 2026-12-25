import os,sys,re,random,math,collections
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,"..",x) for x in("spellings","assumptions","oddwords","lists")]
import controls,odd
from multiprocessing import Pool
class T:
    """words with line, piece, page, place in line, and whether the line runs on from the one before"""
    def __init__(s,rows):  # rows: (page, runs_on, [word | None (unreadable) | '|' (drawing)])
        W=[];s.line=[];s.piece=[];s.page=[];s.pos=[];s.end=[];s.pp=[];s.run=[];pc=0;cnt=collections.Counter()
        for li,(pg,ro,ws) in enumerate(rows):
            pc+=1; s.run.append(ro); n=sum(w!="|" for w in ws); k=0
            for w in ws:
                if w=="|": pc+=1; continue
                if w is None: pc+=1
                else: W.append(w);s.line.append(li);s.piece.append(pc);s.page.append(pg);s.pos.append(k);s.end.append(n-1-k);s.pp.append(cnt[pg])
                k+=1; cnt[pg]+=1
        s.types,s.w=np.unique(np.array(W,dtype=object).astype(str),return_inverse=True); s.words=W
        for a in("line","piece","pos","end","pp"): setattr(s,a,np.array(getattr(s,a)))
        s.freq=np.bincount(s.w); s.bin=np.minimum(np.ceil(np.log2(s.freq)).astype(int),9)
def save(w,piece,line,learn=None):
    """learn: optional (a,b) pairs etc. are not needed; two folds by blocks of 5 lines"""
    V=int(w.max())+1; f=line//5%2; a,b=w[:-1],w[1:]; ok=piece[:-1]==piece[1:]; s=m=0
    for t in(0,1):
        tr=ok&(f[:-1]==t); te=ok&(f[:-1]!=t); s0,m0=score(w[f==t],a[tr],b[tr],a[te],b[te],V); s+=s0.sum(); m+=len(s0)
    return s/m
def score(tok,a,b,x,y,V):
    u=np.bincount(tok,minlength=V); N=u.sum(); D=(u>0).sum(); k,c=np.unique(a.astype(np.int64)*V+b,return_counts=True); n=np.bincount(a,minlength=V); d=np.bincount(k//V,minlength=V)
    q=x.astype(np.int64)*V+y; i=np.minimum(np.searchsorted(k,q),len(k)-1); h=np.where(k[i]==q,c[i],0); p=(u[y]+.5)/(N+.5*(D+1))
    with np.errstate(divide="ignore",invalid="ignore"): r=np.where(n[x]>0,np.log2((h+d[x]*p)/(n[x]+d[x])/p),0.)
    return r,len(r)
def order(w,piece,line,rng,n=6):
    base=save(w,piece,line); z=[]
    for _ in range(n): i=np.lexsort((rng.random(len(w)),piece)); z.append(save(w[i],piece,line))
    return base-np.mean(z)
def lev1(a,b):
    if a==b: return True
    if abs(len(a)-len(b))>1: return False
    i=0
    while i<min(len(a),len(b)) and a[i]==b[i]: i+=1
    j=0
    while j<min(len(a),len(b))-i and a[-1-j]==b[-1-j]: j+=1
    return max(len(a),len(b))-i-j==1
TALL=set("ktpfKTPF")
def rules(t,voy):
    """name -> (kind, mask over tokens to drop) or ('merge', label per type)"""
    R={}; n=len(t.w); ty=t.types; c=collections.Counter(x for w in t.words for x in w); S=[x for x,k in c.most_common() if k>.006*sum(c.values())]
    R["line first"]=t.pos==0; R["line last"]=t.end==0; R["line first+last"]=(t.pos==0)|(t.end==0)
    for nm,p in(("line",t.pos),("page",t.pp)):
        for k in(0,1): R[f"every 2nd, {nm}, {k}"]=p%2==k
        for k in(0,1,2): R[f"1 in 3, {nm}, {k}"]=p%3==k; R[f"2 in 3, {nm}, {k}"]=p%3!=k
    pr=[None]+[t.words[i-1] if t.piece[i]==t.piece[i-1] else None for i in range(1,n)]
    R["like the word before"]=np.array([p is not None and len(p)>1 and len(w)>1 and lev1(p,w) for p,w in zip(pr,t.words)])
    R["same first sign as before"]=np.array([p is not None and p[0]==w[0] for p,w in zip(pr,t.words)]); R["same last sign as before"]=np.array([p is not None and p[-1]==w[-1] for p,w in zip(pr,t.words)])
    K={k:("token",v) for k,v in R.items()}
    def ty_rule(k,f):
        m=np.array([bool(f(x)) for x in ty]); s=m[t.w].mean()
        if .01<s<.9: K[k]=("type",m)
    for x in S:
        ty_rule("begins "+x,lambda w:w[0]==x); ty_rule("ends "+x,lambda w:w[-1]==x); ty_rule("has "+x,lambda w:x in w); ty_rule("lacks "+x,lambda w:x not in w)
    for k,f in(("1 sign",lambda w:len(w)==1),("up to 2 signs",lambda w:len(w)<3),("up to 3 signs",lambda w:len(w)<4),("6 signs or more",lambda w:len(w)>5)): ty_rule(k,f)
    if voy: ty_rule("has a tall sign",lambda w:TALL&set(w)); ty_rule("no tall sign",lambda w:not TALL&set(w))
    top=np.argsort(-t.freq)
    for i in top[:20]: m=np.zeros(len(ty),bool); m[i]=1; K["word "+ty[i]]=("type",m)
    for k in(5,10): m=np.zeros(len(ty),bool); m[top[:k]]=1; K[f"{k} commonest"]=("type",m)
    K["used once"]=("type",t.freq==1)
    for k,f in(("drop first sign",lambda w:w[1:]),("drop last sign",lambda w:w[:-1]),("drop first two",lambda w:w[2:]),("drop last two",lambda w:w[:-2]),("keep signs 1,3,5",lambda w:w[::2]),("keep signs 2,4,6",lambda w:w[1::2])):
        K[k]=("merge",np.unique(np.array([f(x) or "_" for x in ty]).astype(str),return_inverse=True)[1])
    return K
def permbin(bins,rng):
    i=np.lexsort((rng.random(len(bins)),bins)); j=np.argsort(bins,kind="stable"); p=np.empty(len(bins),int); p[j]=i; return p
def gain(t,r,keep,rng,nc=6,np_=4,sel=None):
    """order after applying the rule to kept tokens, and the same for chance versions"""
    kind,m=r; K=keep if sel is None else keep&sel
    def o(mask,w=t.w): g=K&mask; return order(w[g],t.piece[g],t.line[g],rng,np_)
    if kind=="merge": f=lambda lab:o(np.ones(len(t.w),bool),lab[t.w]); return f(m),[f(m[permbin(t.bin,rng)]) for _ in range(nc)]
    if kind=="type": return o(~m[t.w]),[o(~m[permbin(t.bin,rng)][t.w]) for _ in range(nc)]
    z=[]; idx=np.where(K)[0]; b=t.bin[t.w[idx]]
    for _ in range(nc): q=np.ones(len(t.w),bool); q[idx]=~m[idx][permbin(b,rng)]; z.append(o(q))
    return o(~m),z
def table(t,voy,rng,nc=6):
    A=np.ones(len(t.w),bool); base=np.mean([order(t.w,t.piece,t.line,rng,6) for _ in range(3)]); out={}
    for k,r in rules(t,voy).items():
        g,z=gain(t,r,A,rng,nc)
        out[k]=(g-np.mean(z),g)
    return base,out
def greedy(t,voy,rng,steps=6):
    half=t.line//20%2; A=half==0; B=half==1; K=rules(t,voy); K={k:v for k,v in K.items() if v[0]!="merge"}; keep=np.ones(len(t.w),bool); got=[]
    o=lambda S,k:np.mean([order(t.w[S&k],t.piece[S&k],t.line[S&k],rng,6) for _ in range(2)]); b0=o(B,keep); a0=o(A,keep)
    while len(got)<steps:
        cur=o(A,keep); best=(cur+max(.01,.05*cur),None)
        for k,r in K.items():
            if k in got: continue
            m=r[1] if r[0]=="token" else r[1][t.w]
            if (keep&~m).sum()<.25*len(keep): continue
            v=o(A,keep&~m)
            if v>best[0]: best=(v,k,m)
        if best[1] is None: break
        got.append(best[1]); keep=keep&~best[2]
    d=~keep; b=t.bin[t.w]; z=[]
    for _ in range(6): q=~d[permbin(b,rng)]; z.append(o(B,q))
    return a0,o(A,keep),b0,o(B,keep),np.mean(z),got,keep
def bridge(t,rng,first,last):
    """last kept word of a line -> first kept word of the next, learned inside lines"""
    k=(t.pos>=first)&(t.end>=last); ls={}
    for i in np.where(k)[0]: ls.setdefault(t.line[i],[]).append(i)
    P=[(ls[l-1][-1],ls[l][0]) for l in ls if l-1 in ls and t.run[l]]
    P=[(a,b) for a,b in P if t.end[a]==last and t.pos[b]==first]; a=np.array([x for x,_ in P]); b=np.array([y for _,y in P])
    f=t.line//5%2; V=int(t.w.max())+1; ok=(t.piece[:-1]==t.piece[1:]); g=f[b]; r=np.zeros(len(P)); z=np.zeros(len(P))
    for h in(0,1):
        tr=ok&(f[:-1]==h); te=np.where(g!=h)[0]; q=lambda x,y:score(t.w[f==h],t.w[:-1][tr],t.w[1:][tr],t.w[x],t.w[y],V)[0]
        r[te]=q(a[te],b[te]); z[te]=np.mean([q(a[te],rng.permutation(b[te])) for _ in range(20)],0)
    d=r-z; return d.mean(),d.std()/math.sqrt(len(d)),len(d)
def voy(path,h):
    rows=[];d={};prevend=True;pg=None;ln=-1
    for l in open(os.path.join(odd.ROOT,path),encoding="latin-1"):
        m=re.match(r"<(f\w+)>\s*<!(.*?)>",l)
        if m: d=dict(re.findall(r"\$(\w)=(\w)",m[2])); prevend=True; continue
        m=re.match(r"<(f\w+)\.\d+\w*,(.)P\w>\s+(.*)",l)
        if not m or d.get("H")!=h or (h=="1")!=(d.get("L")=="A"): prevend=True; continue
        x=m[3]; on=m[2]=="+" and not prevend and "<%>" not in x and pg==m[1]; prevend="<$>" in x; pg=m[1]; ws=[]
        for j,s in enumerate(x.split("<->")):
            if j: ws.append("|")
            s=re.sub(r"<.*?>","",s); s=re.sub(r"\[(.*?):.*?\]",r"\1",s); s=re.sub(r"@\d+;","*",s); s=re.sub(r"[{}']","",s)
            for y in re.split(r"[.,\s]+",s.strip()):
                if y: ws.append(odd.sq(y) if re.fullmatch(r"[a-z]+",y) else None)
        if ws: rows.append((pg,on,ws))
    return T(rows)
def seambook(t,rng):
    """same lines and words, each next word depends only on the last two and first two signs"""
    r=random.Random(int(rng.integers(1e9))); q=collections.defaultdict(collections.Counter); by=collections.defaultdict(list); n=len(t.words); F=[t.words[i] for i in range(n) if i==0 or t.piece[i]!=t.piece[i-1]]; X=[]
    for i in range(1,n):
        by[t.words[i][:2]].append(t.words[i])
        if t.piece[i]==t.piece[i-1]: q[t.words[i-1][-2:]][t.words[i][:2]]+=1
    for i in range(n):
        c=q.get(X[-1][-2:]) if i and t.piece[i]==t.piece[i-1] else None
        X.append(r.choice(by[r.choices(list(c),list(c.values()))[0]]) if c else r.choice(F))
    import copy; s=copy.copy(t); s.words=X; s.types,s.w=np.unique(np.array(X,dtype=object).astype(str),return_inverse=True); s.freq=np.bincount(s.w); s.bin=np.minimum(np.ceil(np.log2(s.freq)).astype(int),9); return s
