import sys
from multiprocessing import Pool
from practice import *
def learned(E,K=150,seed=0,top=60,steps=3,keep=8):
    rng=np.random.default_rng(seed); O=strip(E); n=len(O); sh=sorted({o[1] for o in O}); six=np.array([sh.index(o[1]) for o in O]); nn=np.array([len(o[2]) for o in O])
    tok=[w for o in O for w in o[2]]; V=[w for w,_ in Counter(tok).most_common(top)]; ix={w:i for i,w in enumerate(V)}
    t=np.array([ix.get(w,-1) for w in tok]); ent=np.repeat(np.arange(n),nn); tp=np.array([x for o in O for x in o[3]]); blk=np.zeros(n,int); b=-1; P={}
    for i,o in enumerate(O): P.setdefault(o[0],[]).append(i)
    for I in P.values():
        for q in np.array_split(I,max(1,round(len(I)/3))): b+=1; blk[q]=b
    key=blk[ent]*2+tp; base=np.argsort(key,kind="stable")
    bn=np.bincount(blk,weights=nn); share=nn/bn[blk]
    def z(c,u): # c: entries x cand ; expected from its own block totals
        B=np.zeros((b+1,c.shape[1]),np.float32); np.add.at(B,blk[u],c); s=share[u][:,None]; m=B[blk[u]]; e=np.where(m>0,m*s*(1-s)**np.maximum(m-1,0),0)
        return ((c==1).sum(0)-e.sum(0))/np.sqrt((e*(1-e)).sum(0)+.5)
    res=[];who=[]
    for k in range(K+1):
        q=t
        if k: r=np.lexsort((rng.random(len(t)),key)); q=np.empty_like(t); q[base]=t[r]
        c=np.zeros((n,len(V)),np.float32); g=q>=0; np.add.at(c,(ent[g],q[g]),1); hs=[]
        for S in SPL:
            a=np.isin(six,S); ua,ub=np.where(a)[0],np.where(~a)[0]; ca=c[ua]
            Z=z(ca,ua); beam=[((i,),Z[i]) for i in range(len(V))]; best=max((x for x in beam if .4<=ca[:,x[0][0]].mean()<=1.6),key=lambda x:x[1],default=((0,),-9))
            for st in range(steps):
                new={}
                for F,_ in beam:
                    cs=ca[:,F].sum(1,keepdims=True)+ca; zz=z(cs,ua); zz[list(F)]=-9; m=cs.mean(0); zz[m>1.6]=-9
                    for j in np.argsort(-zz)[:3]: new[tuple(sorted(F+(int(j),)))]=(zz[j],m[j])
                L=sorted(new.items(),key=lambda x:-x[1][0]); beam=[(F,v[0]) for F,v in L[:keep]]
                for F,v in L:
                    if v[1]>=.4 and v[0]>best[1]: best=(F,v[0])
                    if v[1]>=.4: break
            hs.append(z(c[ub][:,best[0]].sum(1,keepdims=True),ub)[0])
            if k==0: who.append(" ".join(V[i] for i in best[0]))
        res.append(np.mean(hs))
    s=np.array(res); return dict(n=n,words=len(tok),score=s[0],z=(s[0]-s[1:].mean())/s[1:].std(),p=(1+(s[1:]>=s[0]).sum())/(K+1),chosen=Counter(who).most_common(3))
def lj(a):
    kind,name,i=a
    if kind=="none": E=chain(i) if name=="chain" else pour(tokens("recut/texts/"+name+".txt"))
    elif kind=="plantB": 
        r=random.Random(i); E=plant(chain(100+i),.8,.2,i); D={}
        # planted family of 3 unlike words
        W3=["dairal","okSody","lkol"]; E=[(p,s,[[W3[hash_(w)%3] if w and w.endswith("Z") else w for w in l] for l in L]) for p,s,L in E]
    else:
        X=BOOKS[name]() if name!="small_pooled" else sum([BOOKS["corema_"+m]() for m in "b1 h3 h4 m10 sb3 br1".split()],[]); E=lay(disguise(X,"B",i) if kind=="B" else X)
    return a,learned(E,K=60 if kind!="none" else 40,seed=i)
def hash_(w): return sum(map(ord,w))
if __name__=="__main__":
    J=[("B",t,0) for t in TEN+EXTRA]+[("plantB","",i) for i in range(4)]+[("none","seam_ZL_23_1",0),("none","selfcopy_1",0),("none","naibbe",0)]+[("none","chain",i) for i in range(17)]
    G={}
    with Pool(2) as P:
        for a,r in P.imap(lj,J): G.setdefault(a[0],[]).append(r["p"]<.05); print(a,r["n"],"score %.2f z %.2f p %.3f"%(r["score"],r["z"],r["p"]),r["chosen"],flush=True)
    for k,v in G.items(): print("==",k,sum(v),"of",len(v))
