from base import *
import sys
rng=np.random.default_rng(7); FS=np.linspace(0,1,11)
def pset(ws):
    c=Counter(a+b for w in ws for a,b in zip(w,w[1:])); return [k for k,_ in c.most_common(40)]
XT=["o","a","e","y","l","","aiin","ain","air","edy","eey"]
def rep(w,s,x,pl):
    if pl=="any": return w.replace(s,x)
    if pl=="end": return w[:-len(s)]+x if w.endswith(s) else w
    return w[:-len(s)].replace(s,x)+w[-len(s):] if w.endswith(s) else w.replace(s,x)
def vec(ix,c):
    v=np.zeros(len(ix)); 
    for k,n in c.items(): v[ix[k]]=n
    return v
H=lambda P:-(P*np.log2(np.where(P>0,P,1))).sum(-1)
def jsm(M,q): # rows vs one
    P=M/M.sum(1,keepdims=True); q=q/q.sum(); return H((P+q)/2)-(H(P)+H(q))/2
class T:
    def __init__(s,ref): s.ref=pairs(ref); s.w=Counter(ref); s.X=[x for x in pset(ref)+XT]
def search(tr,te,s,t,top=1):
    """best rule fitted on tr, judged on te (sign pairs, words)"""
    has=[w for w in tr if s in w]; no=pairs([w for w in tr if s not in w]); hc=Counter(has); base=pairs(hc); C=[]
    for x in t.X:
        if x==s: continue
        for pl in("any","end","mid"): C.append((x,pl,pairs([rep(w,s,x,pl) for w in has])))
    ix={k:i for i,k in enumerate(set(t.ref)|set(no)|set(base)|{k for c in C for k in c[2]})}; q=vec(ix,t.ref); n0=vec(ix,no); b=vec(ix,base); d0=jsm((n0+b)[None],q)[0]; R=[]
    for x,pl,c in C:
        v=vec(ix,c); d=jsm(n0+b+(v-b)*FS[:,None],q); i=int(np.argmin(d)); R.append((d[i],x,pl,FS[i]))
    R.sort(key=lambda r:r[0]); best=R[0]; per={}
    for r in R: per.setdefault(r[1],r)
    return best,d0,list(per.values())[:top],judge(te,s,best,t)
def judge(te,s,r,t):
    _,x,pl,f=r; o={}
    for nm,fn,ref in(("pairs",pairs,t.ref),("words",Counter,t.w)):
        a=fn(te); z=fn([rep(w,s,x,pl) for w in te]); K=set(a)|set(z)|set(ref); ix={k:i for i,k in enumerate(K)}
        o[nm]=(jsm(vec(ix,a)[None],vec(ix,ref))[0],jsm((vec(ix,a)*(1-f)+vec(ix,z)*f)[None],vec(ix,ref))[0])
    return o
def over(tr,t):
    c=pairs(tr); n=sum(c.values()); m=sum(t.ref.values()); z={k:(c[k]-n*t.ref[k]/m)/np.sqrt(n*t.ref[k]/m+1) for k in c if "^" not in k and "$" not in k}; return max(z,key=z.get)
def boost(ws,ref,rate): # no swap: al words used more
    al=[w for w in ref if "al" in w]; na=[w for w in ws if "al" not in w]; hv=[w for w in ws if "al" in w]; k=int(rate*len(ws))-len(hv)
    out=list(ws); idx=rng.permutation([i for i,w in enumerate(ws) if "al" not in w])[:max(0,k)]
    for i in idx: out[i]=al[rng.integers(len(al))]
    return out
def plant(ws,x,rate):
    out=list(ws); idx=rng.permutation([i for i,w in enumerate(ws) if x in w])
    for i in idx:
        if sum("al" in w for w in out)>=rate*len(ws): break
        out[i]=out[i].replace(x,"al")
    return out
if __name__=="__main__":
  for f in("ZL","IT"):
    b=Bk(f)
    for g in("A1","S3"):
        t=T(b.ref([g])); n=len(b.blocks[g]); t.X=list(dict.fromkeys(t.X))
        ref=lambda i,j:T(b.ref([g],{(g,i),(g,j)}))
        J=lambda o:"pairs %.3f->%.3f  words %.3f->%.3f"%(o["pairs"]+o["words"])
        norm={"pairs":[],"words":[]}; gains=[]; TT=[ref(i,i+1) for i in range(n-1)]
        for i in range(n):
            u=T(b.ref([g],{(g,i)})); norm["pairs"].append(js(pairs(b.blocks[g][i]),u.ref)); norm["words"].append(js(Counter(b.blocks[g][i]),u.w))
        q={k:np.percentile(v,[50,90,100]).round(3) for k,v in norm.items()}
        print(f"\n######## {f}, target {g}: ordinary blocks median, 90th pct, max: {q}")
        for nm,tr,te in(("fit back, judge front",b.v,b.r),("fit front, judge back",b.r,b.v)):
            best,d0,tp,o=search(tr,te,"al",t,6); print(nm,"| best al ->",best[1:],"fit %.3f->%.3f"%(d0,best[0]),"| judged",J(o)); print("   runners:",[(r[1],r[2],round(r[3],1),round(r[0],3)) for r in tp])
            # second rule
            tr2=[rep(w,"al",best[1],best[2]) if rng.random()<best[3] else w for w in tr]; te2=[rep(w,"al",best[1],best[2]) if rng.random()<best[3] else w for w in te]
            s2=over(tr2,t); b2,_,_,o2=search(tr2,te2,s2,t); print("   then second rule",s2,"->",b2[1:],J(o2))
        for i in range(n-1):
            s=over(b.blocks[g][i],TT[i]); _,_,_,o=search(b.blocks[g][i],b.blocks[g][i+1],s,TT[i]); gains.append(o["pairs"][0]-o["pairs"][1])
        print("ordinary neighbour blocks, own most overused pair: judged pair gain median %.4f, max %.4f, below zero %d of %d"%(np.median(gains),max(gains),sum(x<0 for x in gains),len(gains)))
        if f=="IT": continue
        rate=.32
        G=[];D=[];X=Counter()
        for i in range(n-1):
            a,c=[boost(x,b.ref([g],{(g,i),(g,i+1)}),rate) for x in b.blocks[g][i:i+2]]; bb,_,_,o=search(a,c,"al",TT[i]); G.append(o["pairs"][0]-o["pairs"][1]); D.append(o["pairs"][1]); X[bb[1]]+=1
        print("NO-SWAP fakes (al-words used more): judged gain %.4f (%.4f-%.4f), after %.3f-%.3f; named"%(np.mean(G),min(G),max(G),min(D),max(D)),X.most_common(6))
        for x in("ol","ar","or","ed","od","ai"):
            G=[];D=[];X=Counter();S=[];W=[];Q=0
            for i in range(n-1):
                a,c=[plant(z,x,rate) for z in b.blocks[g][i:i+2]]; r=np.mean(["al" in w for w in a]); S.append(r); bb,_,_,o=search(a,c,"al",TT[i]); G.append(o["pairs"][0]-o["pairs"][1]); D.append(o["pairs"][1]); W.append(o["words"][1]); X[bb[1]]+=1
            print(f"PLANT {x}->al: rate reached {np.mean(S):.2f}; right {X[x]}/{n-1}; judged gain {np.mean(G):.4f} ({min(G):.4f}-{max(G):.4f}); after {np.median(D):.3f} words {np.median(W):.3f}; named",X.most_common(4))
