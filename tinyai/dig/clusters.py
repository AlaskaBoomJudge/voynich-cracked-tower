from base import *
rng=np.random.default_rng(1); iso=np.load("tinyai/dig/iso.npy"); ri=fit(XD,iso); rq=fit(np.c_[XR,iso[:,None]],y)
con=json.load(open("tinyai/dig/contagion.json"))
ix={(d["n"],d["i"],d["q"]):r for r,d in enumerate(D)}
ln=np.unique([d["n"]+"|"+str(d["i"]) for d in D],return_inverse=True)[1]
# horizontal spot of a word: character span
span=np.zeros((len(D),2)); cur=None
for r,d in enumerate(D):
    if d["q"]==0: x=0
    w=len(un(d["w"])); span[r]=(x,x+w); x+=w+1
def pairs(kind):
    P=[]
    for r,d in enumerate(D):
        n,i,q=d["n"],d["i"],d["q"]
        if kind[0]=="next":
            s=ix.get((n,i,q+kind[1])); 
            if s is not None: P.append((r,s))
        elif kind[0]=="wrap":
            if d["last"] and (n,i+1,0) in ix: P.append((r,ix[n,i+1,0]))
        elif kind[0]=="above":
            k=kind[1]; q2=0; best=(0,None)
            while (n,i+k,q2) in ix:
                s=ix[n,i+k,q2]; o=min(span[r][1],span[s][1])-max(span[r][0],span[s][0])
                if o>best[0]: best=(o,s)
                q2+=1
            if best[1] is not None: P.append((r,best[1]))
    return np.array(P)
def center(v,g): m=np.bincount(g,v)/np.bincount(g); return v-m[g]
def shuffler(g):
    o=np.argsort(g,kind="stable")
    def f(v): k=np.lexsort((rng.random(len(v)),g)); u=np.empty_like(v); u[o]=v[k]; return u
    return f
SP,SL=shuffler(pid),shuffler(ln)
def z(v,P,S,N=400):
    c=lambda v:np.mean(v[P[:,0]]*v[P[:,1]])/v.var(); a=c(v); s=np.array([c(S(v)) for _ in range(N)]); return a,s.mean(),(a-s.mean())/s.std()
K=[("next",k) for k in(1,2,3,4)]+[("wrap",)]+[("above",k) for k in(1,2,3)]
PP={k:pairs(k) for k in K}
if __name__=="__main__":
    print("link between residual surprise of two words (0 = none). 'over' = z against shuffling inside page | inside line")
    for name,v in(("Jackdaw, dull reasons out",r1),("Jackdaw, dull + rarity out",r2),("Jackdaw, dull + rarity + chain out",rq),("context-free chain, dull out",ri)):
        v=center(np.clip(v,-3,4),pid); print(name)
        for k in K:
            a,m,zp=z(v,PP[k],SP); _,ml,zl=z(v,PP[k],SL); print(f"   {str(k):14s} n={len(PP[k]):6d} link {a:+.3f}  page-shuffle {m:+.3f} z {zp:5.1f} | line-shuffle {ml:+.3f} z {zl:5.1f}")
        # same-line: variance of line means
        a=lambda v:np.var((np.bincount(ln,v)/np.bincount(ln))[np.bincount(ln)>=4]); t=a(v); s=[a(SP(v)) for _ in range(300)]; print(f"   line averages spread {t:.4f} shuffled {np.mean(s):.4f} z {(t-np.mean(s))/np.std(s):.1f}")
    # contagion: how much does a planted (ordinary, same length) word change the next ones?
    e=defaultdict(list)
    for n,L in con.items():
        for q,(i,_,p,b,b2) in enumerate(L):
            if p:
                for k in range(0,9):
                    if q+k<len(L): e[k].append((b2-L[q][3],L[q+k][4]-L[q+k][3],L[q+k][0]==i))
    print("contagion: a real word of the same length planted at 0; mean change of the word k later; and link with how much more surprising the plant is")
    for k,v in e.items(): v=np.array(v,float); print("  ",k,len(v),"mean change %.3f +- %.3f"%(v[:,1].mean(),v[:,1].std()/len(v)**.5),"")
    # slope of next-word change on plant surprise change
    for k in(1,2,5):
        a=[];
        for n,L in con.items():
            for q in range(len(L)-k):
                if L[q][2]: a.append((L[q][4]-L[q][3],L[q+k][4]-L[q+k][3],L[q][0]==L[q+k][0]))
        a=np.array(a,float); a=a[a[:,2]==1]; print("   slope k",k,round(np.polyfit(a[:,0],a[:,1],1)[0],3),"corr",round(np.corrcoef(a[:,0],a[:,1])[0,1],3))
