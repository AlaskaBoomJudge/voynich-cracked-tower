"""How far apart are two signs, compared with how much one sign varies? Cut-outs of scribes 2 and 3 (labels from the transcription)."""
import pickle,sys,os,numpy as np,itertools,collections
from PIL import Image
S=40; H,W=72,64
def tile(c,dx=0,sc=1.):
    k=S*0.55/ c["p"]*1.0*sc; im=Image.fromarray(np.clip(255-c["img"]*255,0,255).astype(np.uint8)); im=im.resize((max(1,round(im.width*k)),max(1,round(im.height*k))),Image.LANCZOS)
    t=Image.new("L",(W,H),0); t.paste(im,((W-im.width)//2+dx,int(46-c["base"]*k))); a=np.asarray(t,float)/255; from scipy.ndimage import gaussian_filter; a=gaussian_filter(a,1.1); return a/np.sqrt((a**2).sum()+1e-9)
def dmat(X):
    """1 - best overlap over small shifts, stretches; symmetric"""
    base=np.stack([tile(c).ravel() for c in X]); D=np.zeros((len(X),)*2)
    for sc in(.88,1.,1.13):
        A=np.stack([tile(c,0,sc) for c in X])
        for dx in range(-5,6,1):
            for dy in range(-4,5,2): D=np.maximum(D,np.roll(A,(dy,dx),(1,2)).reshape(len(X),-1)@base.T)
    return 1-np.maximum(D,D.T)
def pairstat(D,i,j):
    """auc: chance that a between-sign distance is larger than a within-sign one; knn: share put with the right sign by 5 nearest, balanced"""
    within=np.concatenate([D[np.ix_(i,i)][np.triu_indices(len(i),1)],D[np.ix_(j,j)][np.triu_indices(len(j),1)]]); bet=D[np.ix_(i,j)].ravel(); r=np.searchsorted(np.sort(within),bet); auc=r.mean()/len(within)
    ok=[]
    n=min(len(i),len(j))
    for a,b in((i,j),(j,i)):
        s=0
        for x in a:
            y=np.array([q for q in a if q!=x]); s+=np.sort(D[x,y])[:max(1,round(3*len(y)/n))].mean()<np.sort(D[x,b])[:max(1,round(3*len(b)/n))].mean()
        ok.append(s/len(a))
    return auc,np.mean(ok),np.median(bet)/np.median(within)
if __name__=="__main__":
    C=pickle.load(open(sys.argv[1],"rb")); rng=np.random.default_rng(1)
    for name,pg in(("scribe 2 (f75 to f84)",lambda f:75<=int(f[1:-1])<=84),("scribe 3 (f103 to f116)",lambda f:int(f[1:-1])>=103)):
        X=[];L=[]
        for g,v in C.items():
            v=[c for c in v if pg(c["f"]) and .3<(c["box"][3]-c["box"][1])/c["p"]<2]; v=[v[i] for i in rng.permutation(len(v))[:45]]
            if len(v)>=10: X+=v; L+=[g]*len(v)
        D=dmat(X); L=np.array(L); G=sorted(set(L)); I={g:np.where(L==g)[0] for g in G}; print("\n",name,{g:len(I[g]) for g in G})
        P=sorted(((a,b)+pairstat(D,I[a],I[b]) for a,b in itertools.combinations(G,2)),key=lambda x:x[2])
        print("closest pairs: distance ratio between/within | chance a between-pair is further apart than a within-pair | share sorted right")
        for a,b,u,k,r in P[:16]: print(f"  {a:>3} {b:<3} {r:.2f}  {u:.2f}  {k:.0%}")
        print("  middle of all",len(P),f"pairs: {np.median([x[4] for x in P]):.2f} {np.median([x[2] for x in P]):.2f} {np.median([x[3] for x in P]):.0%}")
        print("  one sign split at random (floor):",[f"{g} "+"{0:.2f} {2:.0%}".format(*(lambda q,p:(pairstat(D,p[:q],p[q:])[2],0,pairstat(D,p[:q],p[q:])[1]))(len(I[g])//2,rng.permutation(I[g]))) for g in G if len(I[g])>=30])
