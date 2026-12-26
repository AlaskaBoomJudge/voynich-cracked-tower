"""Every line: finder gets the string without spaces; then the gap after every sign is read from the ink. Units of 24 strip px = 1 sign room."""
from hmm import *
from multiprocessing import Pool
def runs(on):
    "widest run of blank columns: (length, start)"
    best=(0,0);k=0
    for i,x in enumerate(on):
        if x: k=0
        else:
            k+=1
            if k>best[0]: best=(k,i-k+1)
    return best
def one(a):
    r,m=a; w="".join(x[0] for x in r["W"]); s=max(0,int(r["bx"][0]-1.5*U)); e=int(r["bx2"][-1]+1.5*U); G=r["G"][:,s:e]
    if G.shape[1]<30: return None
    X=feat(G)
    if len(X)<sum(NS.get(c,DEF) for c in w)+2: return None
    ids,kind,sc=m.vit(X,w,edge=6.); n=len(w); st=np.full(n,np.nan);en=st.copy()
    for i in range(n):
        q=np.where(kind==i)[0]
        if len(q): st[i]=q[0]*DC;en[i]=(q[-1]+1)*DC
    L=m.ll(X); sig=np.array([L[int(st[i]//DC):int(en[i]//DC)][np.arange(int((en[i]-st[i])//DC)),ids[int(st[i]//DC):int(en[i]//DC)]].mean() for i in range(n)])
    # how sure: the same stretch under the best of all signs' states
    top=np.array([L[int(st[i]//DC):int(en[i]//DC)].max(1).mean() for i in range(n)])
    c=G[UP-10:UP+10]; hi=max(np.percentile(c,92),.08); b=ni.uniform_filter(G,(3,1))[UP-7:UP+8]/hi; col=np.sort(b,0)[-2]
    cen=(st+en)/2; gap={}
    for th in(.4,.28,.55):
        gap[th]=[runs(col[int(cen[i]):int(cen[i+1])+1]>th) for i in range(n-1)]
    # local ink level around each sign (fading)
    ink=np.array([np.percentile(G[UP-9:UP+9,int(max(0,cen[i]-20)):int(cen[i]+20)],92) for i in range(n)])
    return dict(p=r["p"],line=r["line"],loc=r["loc"],kind=r["kind"],W=r["W"],w=w,s=s,st=st+s,en=en+s,sig=sig,top=top,ink=ink/hi,hi=hi,g=np.array([x[0] for x in gap[.4]])/U,gs=np.array([x[1] for x in gap[.4]])+cen[:-1].astype(int)+s,glo=np.array([x[0] for x in gap[.28]])/U,ghi=np.array([x[0] for x in gap[.55]])/U,bx=r["bx"],bx2=r["bx2"],bw=r["bw"],shift=r["shift"])
if __name__=="__main__":
    R=pickle.load(open("squeeze/strips.pkl","rb")); m=pickle.load(open("squeeze/model.pkl","rb")); 
    if len(sys.argv)>1: R=R[::int(sys.argv[1])]
    with Pool(3) as q: O=list(q.imap(one,[(r,m) for r in R],chunksize=40))
    A=[o for o in O if o]; pickle.dump(A,open("squeeze/aligned.pkl","wb")); print("lines",len(R),"aligned",len(A))
    e=[];gs=[];gi=[]
    for o in A:
        k=np.cumsum([0]+[len(x[0]) for x in o["W"]])
        if len(o["bx"])!=len(o["W"]): continue
        e+=[o["st"][k[i]]-o["bx"][i] for i in range(1,len(o["W"]))]
    e=np.array(e)/U; e0=e-np.median(e); print("word starts, finder minus rectangle (sign rooms): median %.2f, half within %.2f, off by more than one sign %.3f"%(np.median(e),np.median(abs(e0)),(abs(e0)>1).mean()),"n",len(e))
