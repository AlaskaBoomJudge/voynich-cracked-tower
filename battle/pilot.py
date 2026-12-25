"""Chooses the tests by the fixed rule in PROTOCOL.md, on scribe 2's pages only (not in the battle). Writes tests.json"""
from kit import *
import controls as K
def toks(name): return [word(w) for l in K._eva_lines(K._read(name)) for w in l]
def fakes(learn,lay,s):
    r=random.Random(s); W=T.words_of(learn); n=len(T.words_of(lay))
    bag=r.choices(W,k=n); al=[u for w in W for u in w]; r.shuffle(al); it=iter(al); sal=[tuple(next(it) for _ in w) for w in W]; sal=r.choices(sal,k=n)
    c=defaultdict(Counter)
    for w in W:
        q=("#",)+w+("#",)
        for a,b in zip(q,q[1:]): c[a][b]+=1
    c={k:(list(v),list(v.values())) for k,v in c.items()}; ch=[]
    while len(ch)<n:
        w=[];a="#"
        while True:
            a=r.choices(*c[a])[0]
            if a=="#": break
            w.append(a)
        ch.append(tuple(w))
    nb=toks("data__controls__naibbe__naibbe_caesar_ciphertext_lines.txt"); sc=toks("data__controls__selfcitation__selfcite_seed2.txt")
    return {k:normal(T.lay_out(v,lay)) for k,v in dict(shuffled=bag,scrambled=sal,chain1=ch,naibbe=nb[s*n:],selfcite=sc[s*n:]).items()}
if __name__=="__main__":
    N=4; F=["shuffled","scrambled","chain1","naibbe","selfcite"]; Z={}
    with ProcessPoolExecutor(3) as pool:
        for g in ("bath","s2plants"):
            learn,judged=halves(g,0); R=ruler(pool,learn,judged,"leaf"); rj=ref(judged); v=set(T.words_of(learn)); J=[];K_=[]
            for s in range(N):
                for n,t in fakes(learn,judged,s).items(): J.append((t,rj,v,s,6)); K_.append(n)
            M=list(pool.map(mm,J))
            for k in R: Z[g,k]=[float(np.mean([zed(R,m,k) for m,n in zip(M,K_) if n==f])) for f in F]+[zed(R,{k:R[k][2]},k)]
    keep={}
    for kd,ks in KIND.items():
        sc=[]
        for k in ks:
            ok=False; best=0
            for g in ("bath","s2plants"):
                z=Z[g,k]; off=sum(math.isnan(x) or abs(x)>=2 for x in z[:5]); ok|=off>=2 and abs(z[5])<2
                best=max(best,sorted([0 if math.isnan(x) else abs(x) for x in z[:5]])[-2] if abs(z[5])<2 else 0)
                print(f"{KN[kd][:14]:15s}{k:30s}{g:9s}"+"".join(f"{x:8.1f}" for x in z)+("  *" if off>=2 and abs(z[5])<2 else ""))
            sc.append((best,k,ok))
        kk=[k for _,k,o in sc if o]
        if len(kk)<2: kk=[k for _,k,_ in sorted(sc,reverse=True)[:2]]; print("   !! fewer than two, sharpest two taken")
        keep[kd]=kk; print("==>",KN[kd],kk)
    json.dump(keep,open(B/"tests.json","w",encoding="utf8"),indent=1,ensure_ascii=False)
