"""match two skeletons: common words numbered 1..N, everything else a blank. Uses behaviour + who follows whom (next word, next but one)."""
import sys,json;sys.path.insert(0,"subject/skeleton")
from core import *
from scipy.optimize import linear_sum_assignment as lsa
def rel(P,top,lag):
    N=len(top);ix={w:i for i,w in enumerate(top)};M=np.zeros((N+1,N+1))
    for p in P:
        for l in p:
            t=[ix.get(w,N) for w in l[0]]
            for a,b in zip(t,t[lag:]): M[a,b]+=1
    E=M.sum(1,keepdims=True)*M.sum(0,keepdims=True)/M.sum(); return ((M-E)/np.sqrt(E+1))
def skel(P,r,N=50): d=behave(P,N,r,perm=False); return dict(d=d,R=[np.clip(rel(P,d["top"],k),-4,4) for k in(1,2)])
def rk(X): return (np.argsort(np.argsort(X,0),0)-(len(X)-1)/2)/len(X)*3.46
def match(a,b,r,starts=8,beh=1.):
    Z=lambda s:np.c_[rk(s["d"]["X"][:,[0,1,5,6,7,8]]),2*np.log(s["d"]["cnt"]/s["d"]["n"])]
    U=-((Z(a)[:,None]-Z(b)[None])**2).sum(2)*beh; N=len(U); best=None
    for q in range(starts):
        i,j=lsa(-(U+r.normal(0,(0 if q==0 else 2*U.std()),U.shape))); p=j.copy()
        for it in range(40):
            S=U.copy()
            for A,B in zip(a["R"],b["R"]):
                j2=np.r_[p,N]; S+=A[:N]@B[:N][:,j2].T+A[:,:N].T@B[j2][:,:N]
            np_=lsa(-S)[1]
            if (np_==p).all():break
            p=np_
        v=U[np.arange(N),p].sum()+sum((A*B[np.ix_(np.r_[p,N],np.r_[p,N])]).sum() for A,B in zip(a["R"],b["R"]))
        if best is None or v>best[0]: best=(v,p)
    return best
def score(a,b,p):
    ta,tb=a["d"]["top"],b["d"]["top"]; sh=[i for i,w in enumerate(ta) if w in tb]; return np.mean([tb[p[i]]==ta[i] for i in sh]) if sh else np.nan,len(sh)
if __name__=="__main__":
    r=np.random.default_rng(5); tag=sys.argv[1]
    D={k:v for k,v in devbooks().items() if len(v[0])>9000} if tag=="dev" else {k:(tok(v[0]),v[1]) for k,v in T12.items()}
    for s in SEC:
        K={k:skel(cut(w,SH[s],r),r) for k,(w,l) in D.items()}; F_={k:skel(seam(cut(w,SH[s],r),r,.4),r) for k,(w,l) in D.items()}
        W={};same=[];luck=[];cls=[];V={}
        for a in D:
            for b in D:
                if a==b: continue
                v,p=match(K[a],K[b],r); V[a,b]=v; la,lb=D[a][1],D[b][1]
                ya=np.array([w in FW[la] for w in K[a]["d"]["top"]]); yb=np.array([w in FW[lb] for w in K[b]["d"]["top"]])
                if la==lb: same.append(score(K[a],K[b],p)[0]); luck.append(np.mean([score(K[a],K[b],r.permutation(50))[0] for _ in range(20)]))
                else: cls.append((np.mean(yb[p]==ya),np.mean(ya)*np.mean(yb)+(1-ya.mean())*(1-yb.mean())))
        # guide language by best mean score
        hit=0;n=0;res=[]
        for a in D:
            g={}
            for b in D:
                if a!=b: g.setdefault(D[b][1],[]).append(V[a,b])
            if D[a][1] in g: n+=1; q=max(g,key=lambda l:np.mean(g[l])); hit+=q==D[a][1]; res.append(a+":"+q)
        fk=[match(F_[a],K[b],r)[0]-V[a,b] for a in D for b in D if a!=b and D[a][1]==D[b][1]]
        print(tag,s,"same language: right among shared common words",round(np.mean(same),3),"best",round(max(same),2),"luck",round(np.mean(luck),3),"| other language: right side grammar/content",np.mean(cls,0).round(2),"| language named right",hit,"of",n,"| fake fits worse than the real text in",round(np.mean(np.array(fk)<0),2),flush=True)
        print("   "," ".join(res))
