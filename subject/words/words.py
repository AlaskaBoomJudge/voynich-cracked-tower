"""Whole-word test: subject or shift? Rules: PROTOCOL.md. python words.py practice N | voynich"""
import re,os,sys,json,unicodedata,numpy as np
from collections import Counter,defaultdict
from functools import lru_cache
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,"..",".."); rp=lambda *p:os.path.join(R,*p)
def join(w):
    for a,b in(("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): w=w.replace(a,b)
    return w
def voy(tr="ZL"):
    raw=open(rp("data/raw/zl/ZL3b-n.txt"),encoding="utf8",errors="replace").read()
    meta={m[1]:dict(re.findall(r"\$(\w)=(\w)",m[2])) for m in re.finditer(r"(?m)^<(f[^.>,\s]+)>\s*<!([^>]*)>",raw)}
    if tr!="ZL": raw=open(rp("replication/IT2a-n.txt"),encoding="utf8",errors="replace").read()
    D=defaultdict(lambda:defaultdict(list))
    for l in raw.split("\n"):
        m=re.match(r"<(f[^.>,\s]+)\.[^>]*?,[@+*=&~/!]*(P\w*)[^>]*>\s*(.*)",l)
        if not m or m[1] not in meta: continue
        t=m[3]
        if "<%>" in t: continue
        t=re.sub(r"<->",".",t); t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"@\d+;","?",t); t=re.sub(r"[{}']","",t)
        q=[join(x) for x in re.split(r"[.,\s]+",t) if x][1:-1]; d=meta[m[1]]
        D[d.get("H"),d.get("L"),d.get("I")][d.get("Q","?")+d.get("B","?")]+=[w for w in q if "?" not in w]
    return D
BANDS=((0,10),(10,50),(50,200))
def letters(top):
    al=sorted({s for w in top for s in w}); ix={s:i for i,s in enumerate(al)}; k=len(al); X=np.zeros((len(top),3*k+1))
    for i,w in enumerate(top):
        for s in w: X[i,ix[s]]+=1
        X[i,k+ix[w[0]]]=1; X[i,2*k+ix[w[-1]]]=1; X[i,-1]=len(w)/2
    return X
def coh(X,rw,d):
    s=np.sqrt(rw); y=d/s; f=np.arange(len(y))%10; pr=np.zeros(len(y))
    for g in range(10):
        t=f!=g; mu=(X[t]*rw[t,None]).sum(0)/rw[t].sum(); Z=(X-mu)*s[:,None]; Zt=np.c_[Z[t],s[t]]; L=.03*np.eye(Zt.shape[1]); L[-1,-1]=1e-6
        pr[~t]=np.c_[Z[~t],s[~t]]@np.linalg.solve(Zt.T@Zt+L,Zt.T@y[t])
    return float(np.corrcoef(pr,y)[0,1]) if pr.std()>0 else 0.
def feats(A,B,full=False):
    """A,B: lists of sheets (lists of words)"""
    A=[a for a in A if a]; B=[b for b in B if b]; ca,cb=[[Counter(x) for x in X] for X in(A,B)]; na,nb=[np.array([len(x) for x in X],float) for X in(A,B)]
    pa,pb=sum(ca,Counter()),sum(cb,Counter()); Na,Nb=na.sum(),nb.sum()
    r={w:(pa[w]/Na+pb[w]/Nb)/2 for w in pa|pb}; top=sorted(r,key=lambda w:(-r[w],w))[:200]; rw=np.array([r[w] for w in top])
    M=np.array([[c[w] for w in top] for c in ca],float); N=np.array([[c[w] for w in top] for c in cb],float)
    aa=(M.sum(0)**2-(M**2).sum(0))/(Na**2-(na**2).sum()); bb=(N.sum(0)**2-(N**2).sum(0))/(Nb**2-(nb**2).sum()); ab=M.sum(0)*N.sum(0)/Na/Nb
    D=(aa+bb-2*ab)/rw
    # wobble: chance-free second moment inside sheets minus between sheets
    def wob(M,n,cross): return (M*(M-1)).sum(0)/(n*(n-1)).sum()-cross
    W=(wob(M,na,aa)+wob(N,nb,bb))/2/rw
    b=lambda X,i,j:X[i:j].sum()/rw[i:j].sum()
    # spelling forecast: between the sections, and between random halves of one section (its everyday level)
    X=letters(top); c0=coh(X,rw,(N.sum(0)/Nb-M.sum(0)/Na)); G,g=(M,na) if Na*(len(na)>3)>Nb*(len(nb)>3) else (N,nb); rg=np.random.default_rng(0); ins=[]
    for _ in range(4): o=rg.permutation(len(g)); u,v=o[::2],o[1::2]; ins.append(coh(X,rw,G[u].sum(0)/g[u].sum()-G[v].sum(0)/g[v].sum()))
    co=c0; y=(N.sum(0)/Nb-M.sum(0)/Na)/np.sqrt(rw); s=np.sqrt(rw)
    q=np.sort(np.maximum(D[10:],0))[::-1]; F=[b(D,*x) for x in BANDS]+[co,q[:5].sum()/max(q.sum(),1e-9),b(W,0,10),b(W,10,200),np.mean(ins)]
    F.append(b(D,0,200)); return (np.array(F),top,rw,D,y/s,M.sum(0)/Na,N.sum(0)/Nb) if full else np.array(F)
FN=["top10","r11-50","r51-200","spelling","five-word share","wobble top10","wobble rest","spelling inside","ALL"]
# ---------- books
def norm(s): return [w.replace("j","i").replace("v","u") for w in re.findall(r"[a-z]+","".join(c for c in unicodedata.normalize("NFD",s.lower().replace("ı","i").replace("ß","ss").replace("æ","ae").replace("œ","oe")) if not unicodedata.combining(c)))]
def med(f,a=0,b=None):
    L=open(rp("data/raw/medieval_books",f+".txt"),encoding="utf8",errors="replace").read().split("\n")[a:b]; t=re.sub(r"[-¬]\s*\n\s*","","\n".join(L)).replace("&"," e ")
    t=re.sub(r"\[[^\]]*\d[^\]]*\]"," ",t); t=re.sub(r"\.\s*[ivxlcjIVXLCJ]+[ao]?\s*\."," ",t); return norm(t)
def library():
    B={}
    for l in("Latin","German","Italian","Spanish","English","Finnish","Hungarian","Turkish"):
        t=open(rp("guides/texts/bible",l+".xml"),encoding="utf8",errors="replace").read(); o=defaultdict(list)
        for m in re.finditer(r'''<seg id=["']b\.([A-Z0-9]+)\.(\d+)\.\d+["'][^>]*>(.*?)</seg>''',t,re.S):
            k,c=m[1],int(m[2]); s={"GEN":"story","LEV":"law","PSA":"songs","PRO":"advice","LUK":"gospel","ROM":"letters","1CO":"letters","2CO":"letters","ISA":"prophecy"}.get(k)
            if k=="EXO" and 25<=c<=40: s="building"
            if s: o[s]+=norm(m[3])
        B["bible "+l]=dict(o)
    S="castilian_libros_saber_astronomia"
    B["Scot"]={"sky":med("latin_michael_scot_liber_introductorius",0,910),"faces":med("latin_michael_scot_liber_introductorius",911)}
    B["Bacon"]={"health":med("latin_bacon_secretum_secretorum",198,420),"state":med("latin_bacon_secretum_secretorum",422,562)}
    B["Alfonso"]={"stones":med("castilian_lapidario_alfonso_x"),"stars":med(S,0,5250),"clocks":med(S,28215)}
    B["Sevillana"]={"food":med("castilian_sevillana_medicina",1000,3700),"body":med("castilian_sevillana_medicina",5300)}
    B["Lilio"]={"fevers":med("castilian_lilio_medicina_gordonio",300,6500),"chest":med("castilian_lilio_medicina_gordonio",19000,26000),"women":med("castilian_lilio_medicina_gordonio",37000)}
    B["Chirino"]={"doctors":med("castilian_chirino_espejo_menor_dano_medicina",0,7500),"cures":med("castilian_chirino_espejo_menor_dano_medicina",8500)}
    rd=lambda f:[join(w) for w in open(rp(f),encoding="utf8").read().split() if "?" not in w]
    for s in "123": B["copier "+s]={"x":rd(f"data/raw/rt2026/data__controls__selfcitation__selfcite_seed{s}.txt")}
    for s in "123": B["joiner A"+s]={"x":rd(f"recut/texts/seam_ZL_1_{s}.txt")}; B["joiner B"+s]={"x":rd(f"recut/texts/seam_ZL_23_{s}.txt")}
    S=voy()["3","B","S"]; B["ownstars"]={"x":[w for k in S for w in S[k]]} # real Voynich, star list only: tells nothing about gaps between picture kinds
    return B
FAKE=("copier","joiner","ownstars"); fam=lambda b:"bible "+b.split()[1] if b.startswith("bible") else b.split()[0]
# ---------- one practice case
def edges(w): return "^"+w[0],w[len(w)//2],w[-1]+"$"
def tilt(rng,runs,sd):
    th={}
    def score(w):
        s=0
        for p in edges(w):
            if p not in th: th[p]=rng.normal(0,sd)
            s+=th[p]
        return s
    # runs are 3 times too long; keep a third, favouring tilted words
    o=[]
    for x in runs: n=len(x)//3; g=np.array([score(w) for w in x])+rng.gumbel(size=len(x)); o.append([x[i] for i in np.argsort(-g)[:n]])
    return o
def rules(rng,runs,p,vocab):
    c=Counter(s for w,n in vocab.items() for s in w*min(n,50)); al=[s for s,_ in c.most_common(14)]; R_=[]
    for _ in range(rng.integers(2,6)): R_.append((rng.integers(4),*rng.choice(al,2,replace=False)))
    def f(w):
        for k,a,b in R_:
            if rng.random()>p: continue
            if k==0: w=w.replace(a,b)
            elif k==1 and w[-1]==a: w=w[:-1]+b
            elif k==2 and w[0]==a: w=(w[1:] or w) if len(w)>1 else w
            elif k==3 and w[-1]==a: w+=b
        return w
    return [[f(w) for w in x[:len(x)//3]] for x in runs]
def twins(rng,al):
    a=rng.choice(al,3,replace=False); b=rng.choice(al,3,replace=False); p=rng.uniform(.1,.4)
    def f(w):
        for x,y in zip(a,b):
            if rng.random()<p: w=w.replace(x,y)
            if rng.random()<p/2: w=w.replace(x,x+x)
        return w
    return f
@lru_cache(None)
def vlex(): return [w for w,_ in Counter(join(w) for w in open(rp("recut/texts/voynich_ZL_1.txt"),encoding="utf8").read().split()+open(rp("recut/texts/voynich_ZL_23.txt"),encoding="utf8").read().split() if "?" not in w).most_common()]
def case(rng,lib,book,cls,shape):
    """returns sheets A,B"""
    na,nb=shape; S=lib[book]; subj=cls in("SUBJECT","BOTH"); sh=cls in("SHIFT","BOTH"); fake=book.startswith(FAKE); need=lambda n:3*sum(n)
    keys=[k for k in S if len(S[k])>=1500]
    def run(k,n,avoid=None):
        """sheet runs, each a stretch 3x too long; wraps if the section is short"""
        x=S[k]; m=sum(n)*3; m0=min(m,len(x)); st=rng.integers(0,len(x)); x=x[st:]+x[:st]; o=[];i=0
        for q in n: o.append([x[(i+j)%len(x)] for j in range(3*q)]); i+=3*q
        return o
    if subj and not fake: ka,kb=rng.choice(keys,2,replace=False)
    else:
        big=[k for k in keys if len(S[k])>=8000] or [max(keys,key=lambda k:len(S[k]))]; ka=kb=rng.choice(big)
    if ka!=kb: A,B=run(ka,na),run(kb,nb)
    else: # one section: neighbouring, non-overlapping stretches
        x=S[ka]; tot=sum(na)+sum(nb); f=min(3,len(x)//tot) or 1; st=rng.integers(0,len(x)); x=x[st:]+x[:st]; o=[];i=0
        for q in list(na)+list(nb):
            seg=[x[(i+j)%len(x)] for j in range(f*q)]; o.append((seg*3)[:3*q]); i+=f*q
        A,B=o[:len(na)],o[len(na):]
        if rng.random()<.5: # far apart instead of adjacent order: swap which end is A
            pass
    vocab=Counter(w for s in A+B for w in s)
    if subj and fake: # planted topic: some words of middle rank trade places in B, clumped by sheet
        V=[w for w,_ in vocab.most_common(1500)]; lo=int(rng.integers(8,25)); idx=np.arange(lo,len(V)); fr=rng.uniform(.1,.6); ch=idx[rng.random(len(idx))<fr]
        # partner of far rank
        pt=np.clip((ch*np.exp(rng.normal(0,1.2,len(ch)))).astype(int),lo,len(V)-1); mp={V[a]:V[b] for a,b in zip(ch,pt)}; cl=rng.uniform(.4,1)
        for s in range(len(B)): on={a for a in mp if rng.random()<cl}; B[s]=[mp[w] if w in on else w for w in B[s]]
    if not fake and rng.random()<.5: # rename one for one
        L=vlex(); V=[w for w,_ in vocab.most_common()]; j=np.argsort(np.arange(len(L))*np.exp(rng.normal(0,.3,len(L)))); mp={w:L[j[i]] if i<len(L) else L[j[i%len(L)]]+L[j[i//len(L)]] for i,w in enumerate(V)}; A,B=[[[mp[w] for w in s] for s in X] for X in(A,B)]
    vocab=Counter(w for s in A+B for w in s)
    if rng.random()<1/3:
        al=[s for s,_ in Counter(s for w,n in vocab.items() for s in w*min(n,50)).most_common(12)]; f=twins(rng,al); A,B=[[[f(w) for w in s] for s in X] for X in(A,B)]; vocab=Counter(w for s in A+B for w in s)
    if sh:
        if rng.random()<.5: sd=rng.uniform(.15,.8); B=tilt(rng,B,sd)
        else: B=rules(rng,B,rng.uniform(.1,.7),vocab)
    else: B=[s[:len(s)//3] for s in B]
    # no-shift sheets take first third; shift by tilt draws from the whole stretch, so give A and unshifted B the same even chance
    if rng.random()<.5: A=[[s[i] for i in np.sort(rng.permutation(len(s))[:len(s)//3])] for s in A]
    else: A=[s[:len(s)//3] for s in A]
    return A,B
CL=["NEITHER","SUBJECT","SHIFT","BOTH"]
def one(a):
    seed,book,cls,shape=a; rng=np.random.default_rng(seed); return feats(*case(rng,LIB,book,cls,shape))
def init():
    global LIB; LIB=library()
tr=lambda F:np.c_[np.sign(F[:,:3])*np.sqrt(np.abs(F[:,:3])),F[:,3:5],np.sign(F[:,5:7])*np.sqrt(np.abs(F[:,5:7])),F[:,7]]
def expand(Z): return np.c_[Z,np.stack([Z[:,i]*Z[:,j] for i in range(Z.shape[1]) for j in range(i,Z.shape[1])],1)]
class Clf:
    """softmax regression on the seven numbers and their products"""
    def __init__(s,F,y,l2=3.):
        from scipy.optimize import minimize
        Z=tr(F); s.m,s.s=Z.mean(0),Z.std(0)+1e-9; X=expand(np.clip((Z-s.m)/s.s,-4,4)); X=np.c_[X,np.ones(len(X))]; K=4; Y=np.eye(K)[y]
        def f(b):
            b=b.reshape(-1,K); e=X@b; e-=e.max(1,keepdims=True); p=np.exp(e); p/=p.sum(1,keepdims=True)
            return -np.log(p[np.arange(len(y)),y]+1e-12).sum()+l2*(b**2).sum()/2,(X.T@(p-Y)+l2*b).ravel()
        s.b=minimize(f,np.zeros(X.shape[1]*K),jac=True,method="L-BFGS-B",options=dict(maxiter=400)).x.reshape(-1,K)
    def p(s,F):
        X=expand(np.clip((tr(F)-s.m)/s.s,-4,4)); e=np.c_[X,np.ones(len(X))]@s.b; e-=e.max(1,keepdims=True); p=np.exp(e); return p/p.sum(1,keepdims=True)
ROWS={"scribe1 plants v jars":(("1","A","H"),("1","A","P")),"scribe2 plants v bathing":(("2","B","H"),("2","B","B"))}
def shapes():
    D=voy(); return {k:tuple([len(x) for x in D[g].values() if len(x)>=20] for g in v) for k,v in ROWS.items()}
if __name__=="__main__" and sys.argv[1]=="practice":
    from multiprocessing import Pool
    n=int(sys.argv[2]); init(); SH=shapes(); print({k:[(len(x),sum(x),sorted(x)[-6:]) for x in v] for k,v in SH.items()})
    for b,s in LIB.items(): print(b,{k:len(v) for k,v in s.items()})
    real=[b for b in LIB if not b.startswith(FAKE)]; fk=[b for b in LIB if b.startswith(FAKE)]; J=[];rng=np.random.default_rng(1)
    for r,(row,sh) in enumerate(SH.items()):
        for c in range(4):
            for i in range(n):
                # NEITHER/SHIFT need a long single section; books of any length allowed
                pool=real if i%2 else fk; J.append((len(J)+10,rng.choice(pool) if i%2 else rng.choice([b for b in fk if b.startswith(FAKE[i//2%3])]),CL[c],sh,row))
    with Pool(8,init) as p: F=np.array(p.map(one,[j[:4] for j in J],chunksize=20))
    json.dump(dict(F=F.tolist(),book=[j[1] for j in J],cls=[j[2] for j in J],row=[j[4] for j in J]),open(os.path.join(H,"practice.json"),"w"))
def loadp(row):
    d=json.load(open(os.path.join(H,"practice.json"))); F=np.array(d["F"]); k=np.array([r==row for r in d["row"]]); return F[k],np.array([CL.index(c) for c in d["cls"]])[k],np.array(d["book"])[k]
