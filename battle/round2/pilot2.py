"""Sets the detective's two free choices (strength of the brake lam, size of chunks) on scribe 2's pages only, which are not in the battle, with throwaway fakes."""
from detective import *; import sys,time
from score import Chain
def mk(n,lay,src,r):
    if n=="chain": return Chain(src).write(lay,r)
    w=T.words_of(src); x=[r.choice(w) for _ in range(len(T.words_of(lay)))]
    if n=="scrambled": x=[tuple(r.sample(u,len(u))) if r.random()<.1 else u for u in x]   # one word in ten has its signs scrambled
    return T.lay_out(x,lay)
def job(a):
    g,deal,size=a; s=sheets(g); r=random.Random(deal); i=list(range(len(s))); r.shuffle(i); k=len(s)//2; A=[s[j] for j in sorted(i[:k])]; B_=[s[j] for j in sorted(i[k:2*k])]
    C={"REAL":A,**{n:mk(n,B_,A,r) for n in ("chain","shuffled","scrambled")}}; R=chunks_(B_,size); Fr=[feats(c) for _,c in R]; gr=np.array([x for x,_ in R]); o=[]
    for n,t in C.items():
        F=chunks_(t,size); Ff=[feats(c) for _,c in F]; gf=np.array([x for x,_ in F]); S=Space(Fr+Ff); X,Y=S(Fr),S(Ff)
        for lam in (.003,.03,.3,3.): o.append((g,size,n,lam,total(loso(X,gr,Y,gf,S.fam,lam))))
        for fm in range(7): o.append((g,size,n,"only "+FAM[fm],total(loso(X,gr,Y,gf,S.fam,.3,keep=S.fam==fm))))
    return o,len(R)
if __name__=="__main__":
    t0=time.time(); D=defaultdict(list)
    print({g:(len(sheets(g)),len(T.words_of(sheets(g)))) for g in ("bath","s2plants")})
    with ProcessPoolExecutor(3) as p:
        for o,n in p.map(job,[(g,d,z) for g in ("bath","s2plants") for z in (100,150,250) for d in range(12)]):
            for g,z,k,l,v in o: D[g,z,l,k].append(v)
    for g in ("bath","s2plants"):
        for z in (100,150,250):
            for l in [.003,.03,.3,3.]+["only "+f for f in FAM]: print(f"{g:9s}{z:4d} {str(l):30s}"+"  ".join(f"{k} {np.mean(D[g,z,l,k]):.3f} ({np.std(D[g,z,l,k]):.2f})" for k in ("REAL","chain","shuffled","scrambled")))
    print(round(time.time()-t0),"s")
