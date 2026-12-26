"""t against k (and other either-or choices) in neighboring lines of ONE paragraph, shuffling only inside that paragraph; odd/even sheets apart."""
import json,numpy as np,sys,re
r=np.random.default_rng(7)
def paras(t):
    j=json.load(open(f"tinyai/{t}.json")); O=[]; m=j["meta"]
    for n,L in j["PG"]:
        c=[]
        for l,a,e in L:
            if a: c=[]
            elif not e: c.append(l[:-1])
            if e or l is L[-1][0]:
                if len(c)>=3: O.append((n,(m[n].get("Q"),m[n].get("B")),m[n].get("L"),c))
                c=[]
    return O
def test(O,num,den,lag=1,R=2000):
    """score = mean over neighbor pairs of residual*residual, residual = num - paragraph share * den"""
    A=[]
    for *_,c in O:
        a=np.array([sum(len(re.findall(num,w)) for w in l) for l in c],float); b=np.array([sum(len(re.findall(den,w)) for w in l) if den else len(l) for l in c],float)
        if b.sum()==0: continue
        e=a-a.sum()/b.sum()*b; A.append(e)
    A=[e for e in A if len(e)>lag]; v=np.concatenate(A).var(); s=lambda Q:sum((e[lag:]*e[:-lag]).sum() for e in Q)/sum(len(e)-lag for e in Q)/v
    o=s(A); N=np.array([s([r.permutation(e) for e in A]) for _ in range(R)]); return o-N.mean(),(o-N.mean())/N.std(),((N>=o).sum()+1)/(R+1),sum(len(e)-lag for e in A)
if __name__=="__main__":
    O=paras("zl"); sh=sorted({str(s) for _,s,_,_ in O}); H=[("all",O),("sheets 1",[o for o in O if sh.index(str(o[1]))%2]),("sheets 2",[o for o in O if not sh.index(str(o[1]))%2]),("style A",[o for o in O if o[2]=="A"]),("style B",[o for o in O if o[2]=="B"])]
    for nm,a,b in(("t among t+k","t","[tk]"),("t per word","t",None),("k per word","k",None),("t or k per word","[tk]",None),("d per word","d",None),("sh among ch+sh","S","[CS]"),("cth ckh per word","[TK]",None),("ed per word","ed",None),("a among a+o","a","[ao]"),("q per word","q",None)):
        print(nm,"|",end=" ")
        for h,P in H: e,z,p,n=test(P,a,b); print(f"{h}: {e:+.3f} z {z:.1f} p {p:.4f} ({n})",end="; ")
        print(" by distance 1-5:",[round(test(O,a,b,g,300)[0],3) for g in(1,2,3,4,5)],flush=True)
    L=paras("latin")
    for c in "tdsnm": e,z,p,n=test(L,c,None); print("Latin",c,f"{e:+.3f} z {z:.1f} p {p:.4f}")
