"""One row per page: photo facts, parchment facts, letter mix, angle after matching the letter mix, angle of a made-up page with the same words, slant, word sizes."""
import sys; sys.path[:0]=["human/attack_pen_ruler","human/pen"]
from lib import *; from scipy.optimize import minimize; from concurrent.futures import ProcessPoolExecutor
O="human/attack_sheet_causes/"; F=json.load(open("human/attack_pen_ruler/main.json")); P=[p for p in ALL if F[p].get("text") and p in BX and I[p].get("B")]
FE=[r"[tkpf]",r"ch|sh",r"(?<!c)(?<!s)e",r"d",r"y",r"o",r"a",r"i",r"l",r"r",r"s(?!h)",r"q",r"edy",r"[nm]"]
X=lambda p:np.array([[len(re.findall(r,w[0])) for r in FE]+[len(w[0])] for w in BX[p]],float)
XX={p:X(p) for p in P}; sd=np.concatenate(list(XX.values())).std(0); T0=np.mean([v.mean(0) for v in XX.values()],0)
def pts(p):
    q=z(p); t=(q["inb"]>.5)&(q["box"]>=0); return q["th"][t]-F[p]["lt"],q["ink"][t],q["box"][t],q["H"][t],q["y"][t],q["x"][t]
def balance(A,tar,lam=.003):
    Y=(A-tar)/sd
    def f(l): e=Y@l; m=e.max(); w=np.exp(e-m); s=w.sum(); return np.log(s)+m+lam*len(l)*(l@l),w@Y/s+2*lam*len(l)*l
    e=Y@minimize(f,np.zeros(Y.shape[1]),jac=True,method="L-BFGS-B").x; return np.exp(e-e.max())
def photo(p):
    im=Image.open(D1+p+".jpg"); o=im.size; a=load(D1+p+".jpg"); d,pt,k=dark(a); g=a.mean(2); lit=nd.uniform_filter(g,25)>110; e=~nd.binary_dilation((d>.10)|pt,iterations=5)&lit; e[:60]=0;e[-60:]=0;e[:,:60]=0;e[:,-60:]=0
    hp=nd.gaussian_filter(g,1)-nd.gaussian_filter(g,6); gx=nd.gaussian_filter(g,1.5,order=(0,1))[e]; gy=nd.gaussian_filter(g,1.5,order=(1,0))[e]; s=(gx*gx+gy*gy).mean(); c=((gx*gx-gy*gy).mean())/s; q=2*(gx*gy).mean()/s
    bg=a[e]; return dict(ph=o[1],br=float(bg.mean()),rb=float(np.log(bg[:,0].mean()/bg[:,2].mean())),rg=float(np.log(bg[:,0].mean()/bg[:,1].mean())),tex=float(hp[e].std()),gc=float(c),gs=float(q),leaf=float(lit.sum()/1e6),shade=float(np.log(g[e&(np.arange(1400)[None]<700)].mean()/g[e&(np.arange(1400)[None]>=700)].mean())))
def one(p):
    th,ink,b,H,y,x=pts(p); r=photo(p); w=balance(XX[p],T0); f=fitw(th,ink,w[b]); r["bal"]=f; r["ess"]=float(w.sum()**2/(w@w)/len(w)); g=np.random.default_rng(1)
    s=[fitw(th[i],ink[i],np.ones(4000),8) for i in (g.choice(len(th),4000,len(th)<4000) for _ in range(5))]; s=[v for v in s if v]; r["sub"]=[float(cm([v[0] for v in s])),float(np.mean([v[1] for v in s]))] if s else None
    m=H<21; r["low"]=fitw(th[m],ink[m],np.ones(m.sum()),8) if m.sum()>1000 else None
    t=(th+90)%180-90; st=(t+180)%180; u=(st>55)&(st<125); r["slant"]=float(st[u].mean()); 
    # no width used at all: share of stroke points by direction
    r["words"]=len(BX[p]); r["ygap"]=0; r["mix"]=XX[p].mean(0).tolist(); return p,r
def words_():
    D=defaultdict(list)
    for p in P: [D[w[0]].append((p,np.log(w[3]),np.log(w[4]))) for w in BX[p] if w[3]>0 and w[4]>0]
    # page effect after word effect, alternating
    pe={p:np.zeros(2) for p in P}
    for _ in range(15):
        we={w:np.mean([np.array(v[1:])-pe[v[0]] for v in L],0) for w,L in D.items() if len(set(v[0] for v in L))>4}; s={p:[] for p in P}; [s[v[0]].append(np.array(v[1:])-we[w]) for w,L in D.items() if w in we for v in L]; pe={p:(np.median(s[p],0) if s[p] else np.zeros(2)) for p in P}
    return pe
def fake(p):
    """every word replaced by the strokes of the same word (or nearest letters) from other sheets"""
    g=np.random.default_rng(int(re.findall(r"\d+",p)[0])); th=[];ink=[]; A=XX[p]; o=[]
    for rep in range(4):
        th=[];ink=[]
        for i,w in enumerate(BX[p]):
            c=[q for q in OCC.get(w[0],[]) if S(q[0])!=S(p)]
            if len(c)<3: j=g.integers(0,len(AL),1500); q=AX[j]; dist=np.abs((q-A[i])/sd).sum(1); jj=[AL[j[k]] for k in np.argsort(dist)[:15]]; c=[v for v in jj if S(v[0])!=S(p)] or jj
            for _ in range(3): q=c[g.integers(len(c))]; a,b=SL[q[0]]; u=slice(*b.get(q[1],(0,0))); th.append(a[0][u]); ink.append(a[1][u])
        o.append(fitw(np.concatenate(th),np.concatenate(ink),np.ones(sum(map(len,th)))))
    o=[v for v in o if v]; return p,[float(cm([v[0] for v in o])),float(np.mean([v[1] for v in o]))]
def init():
    global OCC,AL,AX,SL; OCC=defaultdict(list);AL=[];SL={}
    for p in P:
        if F[p]["text"][1]<1.25: continue
        th,ink,b,*_=pts(p); o=np.argsort(b,kind="stable"); b=b[o]; u,s=np.unique(b,return_index=True); s=list(s)+[len(b)]; SL[p]=((th[o],ink[o]/np.median(ink)),{int(k):(s[i],s[i+1]) for i,k in enumerate(u) if s[i+1]-s[i]>20}); Z.pop(p)
        for i in SL[p][1]: AL.append((p,i)); OCC[BX[p][i][0]].append((p,i))
    AX=np.array([XX[p][i] for p,i in AL])
if __name__=="__main__" and "words" in sys.argv:
    R=json.load(open(O+"feats.json")); pe=words_()
    for p in P: R[p]["ww"],R[p]["wh"]=map(float,pe[p])
    json.dump(R,open(O+"feats.json","w"),default=float)
elif __name__=="__main__":
    with ProcessPoolExecutor(3) as e: R=dict(e.map(one,P))
    pe=words_()
    for p in P: R[p]["ww"],R[p]["wh"]=map(float,pe[p])
    json.dump(R,open(O+"feats.json","w"),default=float); print("one done",flush=True)
    with ProcessPoolExecutor(3,initializer=init) as e:
        for p,f in e.map(fake,P): R[p]["fake"]=f
    json.dump(R,open(O+"feats.json","w"),default=float); print("done",len(R))
