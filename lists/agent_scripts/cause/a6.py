"""Alternation tests: two kinds of word at alternate places? zigzag? line-level tail, vocabulary, pairs of pairs. Voynich and comparisons."""
from lib import *
from a2f import start,end
import importlib,io,contextlib
R=np.random.default_rng(5)
def comp():
    sys.argv=["x"]; import texts; s=importlib.util.spec_from_file_location("lr",ROOT+"/lists/run.py");LR=importlib.util.module_from_spec(s);s.loader.exec_module(LR)
    H=HM.hand();Pl="data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess";LT=HM.wrapped(Pl,H,True)
    W={}
    for m in texts.MSS: W.update(texts.manuscript(m,True))
    N=[w for L in LT.values() for _,r in L for w,_ in r if len(w)>4];i=0;U={};Um={}
    for p in range(100):
        L=[];L2=[]
        for q in range(18):
            r=[]
            for _ in range(5): r+=[(N[i%len(N)],False),(LR.roman(LR.R.randint(1,60)),False)];i+=1
            L.append((False,r))
            # one line in ten a list, the others Latin prose in the same number of words
            L2.append((False,r if q%10==0 else [(N[(i*7+k)%len(N)],False) for k in range(10)]))
        U[p]=L;Um[p]=L2
    return [("Voynich ZL",voy()),("Voynich IT",voy("IT")),("Voynich RF",voy("RF")),("Linnaeus words",units_to(texts.linnaeus())),("Linnaeus words+numbers",units_to(texts.linnaeus(True))),("Recipes as written",units_to(W)),("Apicius",units_to(texts.apicius())),("Latin (Pliny) wrapped",units_to(LT))]+[(f"self-copying {k}",units_to(HM.native(f"data__controls__selfcitation__selfcite_seed{k}.txt"))) for k in(1,2,3)]+[("name-number list",units_to(U)),("1 line in 10 a name-number list",units_to(Um))]
def lines_stats(X,B=200):
    """per stretch: parity statistic z = sum of likeness at even distances minus its expectation, exact by permutations"""
    out=[]
    for s in X:
        n=len(s.w)
        if n<6: continue
        M=s.M; I,J=np.triu_indices(n,1);par=((J-I)%2==0);dd=J-I
        same=M[I,J][par].mean()-M[I,J][~par].mean()
        prm=np.argsort(R.random((B,n)),1); V=M[prm[:,I],prm[:,J]]; z=V[:,par].mean(1)-V[:,~par].mean(1)
        l2=M[I,J][dd==2].mean()-M[I,J].mean(); z2=V[:,dd==2].mean(1)-M[I,J].mean()
        pp=np.array([M[i,i+2]*M[i+1,i+3] for i in range(n-3)]).mean(); vp=np.mean([M[prm[:,i],prm[:,i+2]]*M[prm[:,i+1],prm[:,i+3]] for i in range(n-3)],0)
        # vocabulary: distinct words at odd and even places: smaller type/token of the two halves
        ty=np.unique(np.array(s.w),return_inverse=True)[1]
        def voc(o): a=len(set(o[::2]))/len(o[::2]);b=len(set(o[1::2]))/len(o[1::2]);return min(a,b)
        vr=voc(ty); vv=np.array([voc(ty[q]) for q in prm[:40]])
        ls=np.array([len(w) for w in s.w],float);L=abs(ls[::2].mean()-ls[1::2].mean());lp=ls[prm];Lv=abs(lp[:,::2].mean(1)-lp[:,1::2].mean(1))
        out.append((s.page,(1+(z>=same).sum())/(B+1),same,z.mean(),(1+(z2>=l2).sum())/(B+1),pp-vp.mean(),vr-vv.mean(),L-Lv.mean(),n))
    return out
if __name__=="__main__":
    print("lag profile (likeness, points in 100 above the line's own average) 1..6; ZIGZAG = mean of lags 2,4,6 minus mean of 1,3,5")
    XX=comp(); keep={}
    for t,X in XX:
        rgp=random.Random(1); pgs=sorted({s.page for s in X},key=str)
        if len(pgs)>160: ks=set(rgp.sample(pgs,160)); X=[s for s in X if s.page in ks]
        for s in X:
            n=len(s.w); s.M=np.ones((n,n))
            for i in range(n):
                for j in range(i): s.M[i,j]=s.M[j,i]=like(s.w[i],s.w[j])
        A,pg=allpairs(X);v=np.array([X[k].M[i,j] for k,i,j,_,_ in A]);E=[excess(A,v,g) for g in range(1,7)]
        W=rng.multinomial(len(pg),np.ones(len(pg))/len(pg),size=1500);b=np.array([100*(W@s)/np.maximum(W@c,1) for s,c in E]);z=b[[1,3,5]].mean(0)-b[[0,2,4]].mean(0);p=[100*s.sum()/max(1,c.sum()) for s,c in E];zz=np.mean([p[1],p[3],p[5]])-np.mean([p[0],p[2],p[4]])
        z34=b[3]-(b[2]+b[4])/2; z6=b[5]-b[4]
        print(f"{t:32s} "+" ".join(f"{x:+6.2f}" for x in p)+f" | zigzag {zz:+.2f} [{np.percentile(z,2.5):+.2f},{np.percentile(z,97.5):+.2f}] | 4 above 3 and 5: {p[3]-(p[2]+p[4])/2:+.2f} [{np.percentile(z34,2.5):+.2f},{np.percentile(z34,97.5):+.2f}] | 6 minus 5 {p[5]-p[4]:+.2f} [{np.percentile(z6,2.5):+.2f},{np.percentile(z6,97.5):+.2f}]",flush=True)
        keep[t]=X
    print("\nper line (6+ inner words): share of lines whose alternate-place likeness is in the top 5% / top 1% of their own reorderings; two-apart top 5%; pairs of pairs (product, x1000 over chance); variety gap; length gap between alternate places")
    for t,X in keep.items():
        o=lines_stats(X); a=np.array([x[1:] for x in o],float); pgn={}; q=np.array([pgn.setdefault(x[0],len(pgn)) for x in o]);n=len(pgn);c=np.bincount(q,minlength=n)
        g=lambda y,sc:fm(bs(np.bincount(q,y,n),c,scale=sc))
        print(f"{t:32s} lines {len(o):5d} | top5% {g(a[:,0]<=.05,100)}  top1% {g(a[:,0]<=.01,100)} | two-apart top5% {g(a[:,3]<=.05,100)} | pairs of pairs {g(a[:,4],1000)} | variety {g(a[:,5],100)} | length {g(a[:,6],1)}",flush=True)
