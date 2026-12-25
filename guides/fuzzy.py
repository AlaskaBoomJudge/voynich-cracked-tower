from ruler import *
import groups as GR
LAB={"Italian":GR.IT,"German":GR.DE}
def feats(s,names,anch,wide=5):
    """neighbour counts of names against anchors: before, after, and anywhere within `wide`"""
    W=[];sec=[]
    for i,(_,x) in enumerate(s): W+=x; sec+=[i]*len(x)
    sec=np.array(sec); n1={w:i for i,w in enumerate(names)}; n2={w:i for i,w in enumerate(anch)}; a=np.array([n1.get(w,-1) for w in W]); b=np.array([n2.get(w,-1) for w in W]); A=len(anch); M=np.zeros((len(names),3*A)); T=0
    for d in range(1,wide+1):
        same=sec[:-d]==sec[d:]
        for x,y,o in((a[d:],b[:-d],0),(a[:-d],b[d:],1)):
            ok=same&(x>=0)&(y>=0); np.add.at(M,(x[ok],2*A+y[ok]),1)
            if d==1: np.add.at(M,(x[ok],o*A+y[ok]),1)
    c=collections.Counter(W); N=len(W); fn=np.array([c[w] for w in names])/N; fa=np.array([c[w] for w in anch])/N; E=np.outer(fn*N,np.r_[fa,fa,2*wide*fa]); return M,E,fn
def score_pairs(M1,E1,M2,E2,how):
    if how=="count likelihood": r=(M2+2)/(E2+2); L=np.log(r); return M1@L.T-E1@(r-1).T
    X,Y=np.log((M1+1)/(E1+1)),np.log((M2+1)/(E2+1))
    if how=="dot product": return X@Y.T
    if how=="cosine": return (X/np.linalg.norm(X,axis=1,keepdims=True))@(Y/np.linalg.norm(Y,axis=1,keepdims=True)).T
    if how=="L2 (Euclid)": return -((X[:,None]-Y[None])**2).sum(2)
    if how=="L1 (Manhattan)": return -np.abs(X[:,None]-Y[None]).sum(2)
HOW=["cosine","L1 (Manhattan)","L2 (Euclid)","dot product","count likelihood"]
def bake(l,seeds,draws=20):
    s=cut(books(bible(l),lambda b:b in NT),38000); g=old("Latin"); go=goldof(l,"Latin"); names=S(s,130).names; gn=S(g,220).names; L=LAB[l]; tr={w:[j for j,x in enumerate(gn) if (w,x) in go] for w in names}; ok=[w for w in names if tr[w]]; R=collections.defaultdict(list)
    for q in range(draws):
        r=random.Random(q); r.shuffle(ok); used=set(); sd=[]
        for w in ok:
            c=[j for j in tr[w] if j not in used]
            if c and len(sd)<seeds: sd.append((w,c[0])); used.add(c[0])
        given={w for w,_ in sd}; rest=[w for w in names if w not in given]; M1,E1,f1=feats(s,rest,[w for w,_ in sd]); M2,E2,f2=feats(g,gn,[gn[j] for _,j in sd]); fr=-(np.log(f1)[:,None]-np.log(f2)[None])**2
        for how in HOW+["frequency only"]:
            Q=fr if how=="frequency only" else score_pairs(M1,E1,M2,E2,how); Q=Q.copy(); Q[:,[j for _,j in sd]]=-1e18; o=np.argsort(-Q,1); t1=[o[i,0] in tr[w] for i,w in enumerate(rest) if tr[w]]; t5=[bool(set(o[i,:5])&set(tr[w])) for i,w in enumerate(rest) if tr[w]]; t10=[bool(set(o[i,:10])&set(tr[w])) for i,w in enumerate(rest) if tr[w]]
            gr=[bool(L[w]&GR.LA.get(gn[o[i,0]],set())) for i,w in enumerate(rest) if w in L]; R[how].append([np.mean(t1),np.mean(t5),np.mean(t10),np.mean(gr)])
    print(f"\n{l} from Latin, {seeds} words given: exact | in best 5 | in best 10 | right meaning group")
    for how in HOW+["frequency only"]: print(f"   {how:18s}"," | ".join(f"{100*x:3.0f}%" for x in np.mean(R[how],0)),flush=True)
def groupscore(l,names,ch,reps=2000):
    L=LAB[l]; ix=[i for i,w in enumerate(names) if w in L]; f=lambda c,co:np.mean([bool(({GR.COARSE[x] for x in L[names[i]]} if co else L[names[i]])&({GR.COARSE[x] for x in GR.LA.get(c[i],())} if co else GR.LA.get(c[i],set()))) for i in ix]); r=np.random.default_rng(0); out=[]
    for co in(0,1):
        z=[f([ch[j] for j in np.concatenate([r.permutation(np.arange(k,min(k+15,len(ch)))) for k in range(0,len(ch),15)])],co) for _ in range(reps)]; v=f(ch,co); out.append((round(100*v),round(100*np.mean(z)),round(100*np.quantile(z,.99))))
    return out
if __name__=="__main__":
    for l in("Italian","German"):
        for k in(10,30,60): bake(l,k)
