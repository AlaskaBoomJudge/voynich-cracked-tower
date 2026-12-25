"""swap test: can it fail for the right reason? and a swap on a free base"""
import sys;sys.path.insert(0,"leaf58/attack")
from lib import *
rng=np.random.default_rng(2); FR=np.linspace(0,1,11); LA=np.linspace(0,1,11)
def pt(P,x,pl,s="al"):
    def h(w):
        if pl=="any": return w.replace(s,x)
        if pl=="end": return w[:-2]+x if w.endswith(s) else w
        return w[:-2].replace(s,x)+w[-2:] if w.endswith(s) else w.replace(s,x)
    return [h(w) for w in P]
V=lambda ix,c:np.array([c.get(k,0) for k in ix],float)
def rows(M,q): # M n x k, q m x k (rows normalised) -> n x m
    M=M/M.sum(1,keepdims=True);q=q/q.sum(1,keepdims=True);hM=ent(M);hq=ent(q); return np.stack([ent((M+z)/2)-(hM+h)/2 for z,h in zip(q,hq)],1)
class Tg:
    def __init__(s,refs,lam): # refs: one or two word lists
        s.p=[pr(r) for r in refs];s.w=[Counter(r) for r in refs];s.lam=lam
        c=Counter()
        for q in s.p:
            t=sum(q.values())
            for k,v in q.items():
                if "^" not in k and "$" not in k: c[k]+=v/t
        s.X=[x for x in dict.fromkeys([k for k,_ in c.most_common(40)]+["o","a","e","y","l","","aiin","ain","air","edy","eey"]) if x!="al"]
    def q(s,ix,wh):
        a=[V(ix,c) for c in(s.p if wh=="p" else s.w)]; a=[z/z.sum() for z in a]
        return a[0][None] if len(a)==1 else np.array([l*a[0]+(1-l)*a[1] for l in s.lam])
def dist(ws,t,wh="p"):
    c=pr(ws) if wh=="p" else Counter(ws); ix=list(set(c)|{k for r in(t.p if wh=="p" else t.w) for k in r}); return rows(V(ix,c)[None],t.q(ix,wh)).min()
def fit(tr,t,Xs=None):
    has=[w for w in tr if "al" in w];no=pr([w for w in tr if "al" not in w]);b=pr(has);C=[]
    for x in(Xs or t.X):
        for pl in("any","end","mid"):
            z=pt(has,x,pl)
            C.append((x,pl,pr([w for w in z if w])))
    ix=list(set(no)|set(b)|{k for c in C for k in c[2]}|{k for r in t.p for k in r}); q=t.q(ix,"p");n0,b0=V(ix,no),V(ix,b);best={}
    for x,pl,c in C:
        v=V(ix,c); D=rows(n0+b0+(v-b0)*FR[:,None],q); i,j=np.unravel_index(D.argmin(),D.shape)
        if x not in best or D[i,j]<best[x][0]: best[x]=(D[i,j],x,pl,FR[i],j)
    return sorted(best.values(),key=lambda r:r[0])
def judge(te,r,t):
    _,x,pl,f,j=r;o=[]
    for wh in "pw":
        h=(lambda z:pr(z)) if wh=="p" else Counter; a,z=h(te),h([w for w in pt(te,x,pl) if w]); ix=list(set(a)|set(z)|{k for q in(t.p if wh=="p" else t.w) for k in q}); q=t.q(ix,wh); o.append(rows((V(ix,a)*(1-f)+V(ix,z)*f)[None],q[[j]] if len(q)>1 else q)[0,0])
    return o
def test(a,b,t,lim):
    fa,fb=fit(a,t),fit(b,t); ja,jb=judge(b,fa[0],t),judge(a,fb[0],t); ok=all(x<=l for j in(ja,jb) for x,l in zip(j,lim))
    # weaker mark: any X at all that, fitted on one side, is inside on the other, both ways
    d=[{r[1] for r in F if all(x<=l for x,l in zip(judge(te,r,t),lim))} for F,te in((fa,b),(fb,a))]
    return dict(a=fb[0][1:4],front=np.round(jb,3),b=fa[0][1:4],back=np.round(ja,3),same=fa[0][1]==fb[0][1],inside=ok,passes=ok and fa[0][1]==fb[0][1],anyX=sorted(d[0]&d[1]),fa=fa,fb=fb)
def plant(ws,x,rate):
    o=list(ws)
    for i in rng.permutation([i for i,w in enumerate(ws) if x in w]):
        if np.mean(["al" in w for w in o])>=rate: break
        o[i]=o[i].replace(x,"al")
    return o
def boost(ws,src,rate):
    al=[w for w in src if "al" in w];o=list(ws);k=int(rate*len(ws))-sum("al" in w for w in ws)
    for i in rng.permutation([i for i,w in enumerate(ws) if "al" not in w])[:max(0,k)]: o[i]=al[rng.integers(len(al))]
    return o
def mixrun(a,b,p=.5): return [a[i%len(a)] if rng.random()<p else b[i%len(b)] for i in range(370)]
if __name__=="__main__":
  for f in("ZL","IT"):
    T,O=load(f);R=runs(T);fr,bk=fl(T["f58r"]),fl(T["f58v"]);A,B=R["A1"],R["S3"]; wo=lambda Q,*s:flat([b for i,b in enumerate(Q) if i not in s])
    print("=====",f)
    lim={}
    for nm,Q in(("A1",A),("S3",B)):
        D=np.array([[dist(b,Tg([wo(Q,i)],LA),wh) for wh in "pw"] for i,b in enumerate(Q)]); lim[nm]=np.percentile(D,90,axis=0)
    print("3a limits",{k:v.round(3) for k,v in lim.items()})
    H4r=[w for n in O if g(n)=="H4" for w in fl(O[n])]; H4r=[H4r[i:i+370] for i in range(0,len(H4r)-300,370)]
    TA,TB=Tg([flat(A)],LA),Tg([flat(B)],LA)
    for k,Q in list(R.items())+[("H4 rings+labels",H4r)]:
        if k in("other",): continue
        c=np.array([[dist(b,t,wh) for t in(TA,TB) for wh in "pw"] for b in Q]); inA=(c[:,0]<=lim["A1"][0])&(c[:,1]<=lim["A1"][1]);inB=(c[:,2]<=lim["S3"][0])&(c[:,3]<=lim["S3"][1]); print("   unswapped",k,len(Q),"runs; inside scribe-1 limit %d, star-list limit %d; median pair distance %.3f / %.3f"%(inA.sum(),inB.sum(),np.median(c[:,0]),np.median(c[:,2])),"(own runs are in the reference here)" if k in("A1","S3") else "")
    for nm,t in(("A1",TA),("S3",TB)):
        z=test(fr,bk,t,lim[nm]); print("   leaf v",nm,{k:v for k,v in z.items() if k not in("fa","fb")})
    if f=="ZL":
        print("3b in-between text, planted swaps, study's marks")
        for x in("none","ol","or","ar","ed","ai"):
            c=Counter();n=0;rt=[];af=[]
            for i in range(0,26,3):
                u=[mixrun(A[i+d],B[i+d]) for d in(0,1)]
                if x!="none": u=[plant(z,x,.32) for z in u]
                rt.append(np.mean(["al" in w for w in u[0]]));n+=1
                for nm,Q in(("A1",A),("S3",B)):
                    if x=="none":
                        D=[[dist(z,Tg([wo(Q,i,i+1)],LA),wh) for wh in "pw"] for z in u]; c[nm+" inside"]+=all((np.array(q)<=lim[nm]).all() for q in D); continue
                    z=test(*u,Tg([wo(Q,i,i+1)],LA),lim[nm]);c[nm+" passes"]+=z["passes"];c[nm+" right X"]+=(z["a"][0]==x)+(z["b"][0]==x);af.append(z["front"][0])
            print("   ",x,"rate %.2f"%np.mean(rt),"of",n,dict(c),"(right X out of %d) after median %.3f"%(2*n,np.median(af)) if af else "",flush=True)
    print("4 free base")
    F=Tg([flat(A),flat(B)],LA)
    D=[[dist(b,Tg([wo(A,i),flat(B)],LA),wh) for wh in "pw"] for i,b in enumerate(A)]+[[dist(b,Tg([flat(A),wo(B,i)],LA),wh) for wh in "pw"] for i,b in enumerate(B)]; L1=np.percentile(D,90,axis=0)
    M=[[dist(mixrun(A[i],B[i]),Tg([wo(A,i),wo(B,i)],LA),wh) for wh in "pw"] for i in range(len(A))]; L2=np.percentile(M,90,axis=0); print("   limits ordinary",L1.round(3),"max",np.max(D,0).round(3),"in-between",L2.round(3)); 
    print("   leaf before",[round(dist(w,F,k),3) for w in(fr,bk) for k in "pw"]); z=test(fr,bk,F,L1); print("   leaf",{k:v for k,v in z.items() if k not in("fa","fb")}); print("    fitted on back, judged on front:",[(r[1],r[2],round(float(r[3]),1),"A share %.1f"%LA[r[4]],np.round(judge(fr,r,F),3).tolist()) for r in z["fb"][:7]]); print("    fitted on front, judged on back:",[(r[1],r[2],round(float(r[3]),1),"A share %.1f"%LA[r[4]],np.round(judge(bk,r,F),3).tolist()) for r in z["fa"][:7]])
    if f=="ZL":
        for x in("no swap","ol","or","ar","ed","ai"):
            c=Counter();n=0;rt=[];af=[]
            for i in range(0,26,2):
                u=[mixrun(A[i+d],B[i+d]) for d in(0,1)]; ref=[wo(A,i,i+1),wo(B,i,i+1)]; u=[boost(z,ref[0]+ref[1],.32) if x=="no swap" else plant(z,x,.32) for z in u]; t=Tg(ref,LA); z=test(*u,t,L1); n+=1; rt.append(np.mean(["al" in w for w in u[0]])); af+=[z["front"],z["back"]]
                c["passes"]+=z["passes"];c["inside"]+=z["inside"];c["any one X works both ways"]+=bool(z["anyX"]);c["right X"]+=(z["a"][0]==x)+(z["b"][0]==x)
            print("   ",x,"rate %.2f"%np.mean(rt),"of",n,dict(c),"after median",np.median(af,0).round(3),flush=True)
