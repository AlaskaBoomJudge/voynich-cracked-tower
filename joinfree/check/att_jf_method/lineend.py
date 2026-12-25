"""Does the likeness really stop at the line end? Added after seeing process_voy.txt, so exploratory. Luck = words reshuffled inside 250-word stretches among words with the SAME exact place counted from the left (1,2,3,4+) and from the right (1,2,3,4+)."""
from process import *
def exact(s,B=250):
    ll=np.array([len(x) for x in s.L for _ in x]); a=np.minimum(s.col,3); b=np.minimum(ll-1-s.col,3); s.g=(np.arange(s.n)//B)*16+a*4+b; s.o0=np.lexsort((s.g,)); return s
def go2(a):
    n,L,F=a; s=exact(M(L,VF if F=="V" else RF)); r=np.random.default_rng(2); I=np.arange(s.n); lens=np.array([len(x) for x in L]); K=(1,2,3,4,5,6)
    P={}
    for k in K: a_=I[:-k]; b=a_+k; d=s.ln[b]-s.ln[a_]; P["in",k]=(a_[d==0],b[d==0]); P["over",k]=(a_[d==1],b[d==1])
    st=np.cumsum(np.r_[0,lens])
    f=lambda p:np.array([(s.X[:,p[x]]==s.X[:,p[y]]).mean() if len(x)>50 else np.nan for x,y in P.values()]+[np.nanmean([(s.X[:,p[P[t,k][0]]]==s.X[:,p[P[t,k][1]]]).mean() for k in(2,3,4)]) for t in("in","over")])
    t=f(I); Z=np.array([f(s.shuf(r)) for _ in range(100)]); return n,100*(t-Z.mean(0)),(t-Z.mean(0))/Z.std(0)
if __name__=="__main__":
    J=[(("VOYNICH",h,e),VO[e,h],"V") for h in("23","1") for e in("ZL","IT")]+[(("no memory",k),lseam(V,870+k),"V") for k in(1,2)]+[(("process fake",k),maker(V,"process",.6,k),"V") for k in(1,2)]+[(("memory fake",k),maker(V,"memory",.28,k),"V") for k in(1,2)]
    J+=[(("manuscript",n),T4(F[n]),"R") for n in F]
    with Pool(10) as p:
        print("likeness beyond luck (z): inside the line 1..6 apart || over a line end 1..6 apart || 2-4 apart: inside, over")
        for n,d,z in p.imap(go2,J): print(f"{' '.join(map(str,n)):26s}"+" ".join(f"{a:5.1f}({b:3.0f})" for a,b in zip(d[0:12:2],z[0:12:2]))+" || "+" ".join(f"{a:5.1f}({b:3.0f})" for a,b in zip(d[1:12:2],z[1:12:2]))+f" || {d[12]:.2f} ({z[12]:.0f}), {d[13]:.2f} ({z[13]:.0f})",flush=True)
