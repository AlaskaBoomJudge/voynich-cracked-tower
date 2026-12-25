"""steady core: which of A's 50 commonest words keep their rate in B, and are they the evenly spread ones inside A?"""
import sys,json;sys.path.insert(0,"subject/skeleton")
from model import *
TRD=pickle.load(open('subject/skeleton/dev.pkl','rb'));NF=list(range(9));MM={l:train(TRD,NF,50,l) for l in('LA','CA','IT',None)}
SH=json.load(open("subject/skeleton/shapes.json"))
def pair(A,Bx,r,dA=None,N=50,l=None):
    d=dA or behave(A,N,r,perm=False);CB=Counter(flat(Bx));nB=sum(CB.values());f=d["cnt"]/d["n"];g=np.array([CB[w]/nB for w in d["top"]])
    tb={w for w,_ in CB.most_common(N)}; y=g>=f/2; s=pred(MM[l],d['X'][:,NF])
    return dict(shared=np.mean([w in tb for w in d["top"]]),steady=y.mean(),coverB=g.sum(),keep=np.minimum(f,g).sum()/f.sum(),auc=auc(s,y),aucf=auc_f(s,y,d["cnt"]),y=y,s=s,d=d,g=g)
def show(n,L):
    print(f"{n:34s} n={len(L):3d} "+" ".join(f"{k} {np.nanmedian([p[k] for p in L]):.2f} [{np.nanpercentile([p[k] for p in L],10):.2f},{np.nanpercentile([p[k] for p in L],90):.2f}]" for k in("shared","steady","coverB","keep","auc","aucf")),flush=True)
def cut(w,S,r): m=nw(S);st=int(r.integers(max(1,len(w)-m+1)));return pour(S,w[st:st+m])
PAIRS=[("1A plants","2B baths"),("1A plants","2B plants"),("1A plants","3B stars"),("2B baths","2B plants"),("2B baths","3B stars"),("2B plants","3B stars")]
def books(D,r,tag,cond=lambda a,b:True):
    for sa,sb in PAIRS:
        for x,z in((sa,sb),(sb,sa)):
            L=[];Q=[];H=[];S1=[]
            for a,(w,l,*s) in D.items():
                A=cut(w,SH[x],r);d=behave(A,50,r,perm=False); G=seam(A,r,.4);dg=behave(G,50,r,perm=False)
                for b,(v,l2,*s2) in D.items():
                    if a!=b and l==l2 and cond(a,b):
                        Bx=cut(v,SH[z],r);p=pair(A,Bx,r,d,l=l);L.append(p);Q.append(pair(G,Bx,r,dg,l=l));yy=np.array([t in FW[l] for t in d["top"]]);H.append(auc(p["y"].astype(float),yy))
            show(f"{tag} {x}>{z}",L);show("   its seam+page fakes",Q);print("   steady words are grammar words, AUC",round(np.nanmedian(H),2),flush=True)
if __name__=="__main__":
    r=np.random.default_rng(3)
    if sys.argv[1]=="dev": books({k:v for k,v in devbooks().items() if len(v[0])>9000},r,"dev")
    if sys.argv[1]=="test":
        G={k:v[2] for k,v in T12.items()}
        books({k:(tok(v[0]),v[1]) for k,v in T12.items()},r,"12",lambda a,b:G[a]!=G[b])
