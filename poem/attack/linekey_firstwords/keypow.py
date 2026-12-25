from load import *
# generic: feature f per line (codes), items = words from the third on; three scores
def prep(P,R=8):
    L=[];G=[];g=0
    for p in P:
        run=[]
        for l in p+[None]:
            if l is None or l[1]:
                for i in range(0,len(run),R):
                    if len(run[i:i+R])>1: L+=run[i:i+R]; G+=[g]*len(run[i:i+R]); g+=1
                run=[]
            elif len(l[0])>4: run.append(l[0])
    return L,np.array(G)
def mats(L):
    n=len(L); W=[x for l in L for x in l[2:]]; own=np.repeat(np.arange(n),[len(l)-2 for l in L]); c=Counter(W)
    def M(rows,keys):
        k,nk=codes(keys); A=np.zeros((n,nk)); np.add.at(A,(rows,k),1); return A
    m=[i for i,x in enumerate(W) if c[x]>=8]; A=M(own[m],[W[i] for i in m]); s=[(o,ch) for o,x in zip(own,W) for ch in x]; B=M([o for o,_ in s],[c for _,c in s])
    b=[(o,p+q) for o,x in zip(own,W) for p,q in zip("^"+x,x+"$")]; D=M([o for o,_ in b],[c for _,c in b]); return A,B,D
def scores(F,Ms):
    # G2 of feature x item table (F one-hot)
    o=[]
    for A in Ms:
        T=F.T@A; E=T.sum(1,keepdims=True)*T.sum(0,keepdims=True)/T.sum(); m=T>0; o.append((T[m]*np.log(T[m]/E[m])).sum())
    return o
def test(L,G,feat,K=150,Ms=None):
    f,nf=codes([feat(l) for l in L]); F=np.eye(nf)[f]; Ms=mats(L) if Ms is None else Ms; t=np.array(scores(F,Ms)); N=np.array([scores(F[shuf(G,len(L))],Ms) for _ in range(K)]); return (t-N.mean(0))/N.std(0)
SW=["ktpf","oay","rlns","CS","ed"]
def lettertab(k):
    m={}
    for c in SW: p=rng.permutation(len(c)); m.update({a:c[j] for a,j in zip(c,p)})
    return m
if __name__=="__main__":
    fs=lambda l:l[0][0]; ff=lambda l:l[0]; fl=lambda l:l[0][-1]
    print("z for word / single sign / sign pair scores")
    for h in("1","2","3","23") if sys.argv[1]=="real" else ():
        for t,f in(("ZL",ZL),("IT",IT)):
            L,G=prep(voy(f,h)); Ms=mats(L); print(t,h,len(L),"first sign",test(L,G,fs,150,Ms).round(1),"last sign of first word",test(L,G,fl,150,Ms).round(1),"whole first word",test(L,G,ff,150,Ms).round(1),flush=True)
    for h in(sys.argv[1],) if sys.argv[1]!="real" else ():
        P=voy(ZL,h); src=[x for l in open(f"../recut/texts/seam_ZL_{h}_1.txt",encoding="utf8") for x in l.split()]
        print("practice scribe",h,": word tables, first sign picks one of 5; z word score (key2 type), share >4, 20 runs")
        for st in(.5,.6,.7,.8):
            r=[]
            for _ in range(20): L,G=prep(plant(P,src,st)); r.append(test(L,G,fs,60)[0])
            r=np.array(r); print("  strength",st,"median %.1f min %.1f share>4 %.2f share>3 %.2f"%(np.median(r),r.min(),(r>4).mean(),(r>3).mean()),flush=True)
        print(" SIGN tables (gallows, oay, rlns, CS, ed permuted per table), Voynich's own lines; key by first sign %5, by whole first word %5; strength = share of words")
        L,G=prep(P); base=[l for l in L]
        import zlib
        for name,kf,ft in(("first sign",lambda l:ord(l[0][0])%5,fs),("whole first word",lambda l:zlib.crc32(l[0].encode())%5,ff)):
            for st in(0,1,.5,.2):
                r=[]
                for _ in range(8):
                    tb=[lettertab(k) for k in range(5)]; o=[]
                    sh=rng.permutation(len(base))
                    for l,j in zip(base,sh): # rest taken from another random line, so nothing real is left
                        b=tb[kf(l)]; o.append(l[:2]+["".join(b.get(c,c) for c in x) if rng.random()<st else x for x in base[j][2:]])
                    r.append(test(o,G,ft,60))
                r=np.array(r); print("  ",name,"strength",st,"median",np.median(r,0).round(1),"min",r.min(0).round(1),"share>4",(r>4).mean(0),flush=True)
        print(" WORD tables, key by whole first word %5")
        for st in(1,.5):
            r=[]
            for _ in range(8):
                kinds=[w for w,_ in Counter(x for l in base for x in l).most_common()]; tab=[]
                for k in range(5):
                    m={}
                    for i in range(0,len(kinds),40): b=kinds[i:i+40]; m.update(zip(b,[b[j] for j in rng.permutation(len(b))]))
                    tab.append(m)
                sh=rng.permutation(len(base)); o=[l[:2]+[tab[zlib.crc32(l[0].encode())%5][x] if rng.random()<st else x for x in base[j][2:]] for l,j in zip(base,sh)]; r.append(test(o,G,ff,60))
            r=np.array(r); print("   strength",st,"median",np.median(r,0).round(1),"share>4",(r>4).mean(0),flush=True)
