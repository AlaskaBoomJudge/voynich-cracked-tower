"""Sanity: do two embeddings of the SAME language agree when the right pairing is given? And does the right pairing beat what the search finds?"""
from embmatch import *
from embmatch import one as one_
def corr(A,B,ix): a=A[np.ix_(range(len(ix)),range(len(ix)))]; b=B[np.ix_(ix,ix)]; o=~np.eye(len(ix),dtype=bool); return np.corrcoef(a[o],b[o])[0,1]
if __name__=="__main__":
    t=target(38000); C=pl(); h=lhalf=None
    for nm,s,g in (("Pliny 21-25 v other authors",t,guideset("others")),("Pliny 21-25 v other Pliny",t,pl())):
        for how in("cosine","dot product","L2 (Euclid)"):
            for d in(10,25,60,100):
                T,X=emb(s,100,d); G,Y=emb(g,160,d); gi={w:i for i,w in enumerate(G.names)}; sh=[i for i,w in enumerate(T.names) if w in gi]; ix=[gi[T.names[i]] for i in sh]; A,B=close(X,how),close(Y,how); A2=A[np.ix_(sh,sh)]; r=np.random.default_rng(0); L=linear(T,G)[sh]
                tr=corr(A2,B,ix); z=[corr(A2,B,r.permutation(ix)) for _ in range(20)]
                f=lambda c:(A2*B[np.ix_(c,c)]).sum(); 
                # climb from the truth: does the truth stay put?
                P=start(L,r,1.); c,v=solve([(A2,B)],L,P,it=40,w=1.); H=np.zeros(L.shape); H[np.arange(len(ix)),ix]=1; c2,v2=solve([(A2,B)],L,H,it=40,w=1.); lt=f(np.array(ix))+L[np.arange(len(ix)),ix].sum()
                print(f"{nm:28s} {how:12s} d {d:3d}: closeness agrees under the true pairing r {tr:.2f} (wrong pairing {np.mean(z):+.2f}, best wrong {max(z):.2f}) | score truth {lt:.0f}, one search {v:.0f}, climbed from truth {v2:.0f} keeps {np.mean(c2==np.array(ix)):.2f}",flush=True)
