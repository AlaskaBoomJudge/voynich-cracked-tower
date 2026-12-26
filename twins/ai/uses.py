"""uses.py (exploring, added last): simple formula (logistic) for which of two shapes stands here, from groups of clues before it. Hit rate on unseen page groups, beside the AI's.
near = 2 signs before + place in word and line; word = whole start of the word so far + place; habit = last 1..3 choices on this page and the page's share so far; back = the word before (its end, its first sign, has it each shape)."""
import json,numpy as np,sys
sys.path.insert(0,"twins/ai")
import analyze_lib as al
from scipy.optimize import minimize
fo=json.load(open("twins/ai/folds.json")); PG=json.load(open("twins/ai/zl.json"))["PG"]
def rows(a,b):
    R=[]
    for n,L in PG:
        h=[]; pw=""
        for l,t,e in L:
            for wi,w in enumerate(l):
                w="".join(w)
                for i,c in enumerate(w):
                    if c in(a,b):
                        g=dict(near=["1"+(w[i-1] if i else "^"),"2"+("^^"+w)[i:i+2],"i%d"%min(i,3),"t%d"%t,"wf%d"%(wi==0),"wl%d"%(wi==len(l)-1)],word=["w"+w[:i]],habit=["h1"+"".join(h[-1:]),"h2"+"".join(h[-2:-1]),"h3"+"".join(h[-3:-2])],back=["pe"+pw[-1:],"ps"+pw[:1],"pa%d"%(a in pw),"pb%d"%(b in pw)])
                        R.append((n,c==a,g,(h.count(a)+1)/(len(h)+2))); h.append(c)
                pw=w
    return R
def fit(R,groups):
    from collections import Counter
    out=[]
    for f in range(8):
        tr=[r for r in R if fo.get(r[0]) not in(f,(f+1)%8)]; te=[r for r in R if fo.get(r[0])==f]
        C=Counter(x for r in tr for g in groups for x in r[2][g]); ix={x:i for i,x in enumerate(k for k,v in C.items() if v>=5)}; D=len(ix)+2
        def X(S):
            M=np.zeros((len(S),D),np.float32); M[:,-1]=1
            for q,r in enumerate(S):
                for g in groups:
                    for x in r[2][g]:
                        if x in ix: M[q,ix[x]]=1
                if "habit" in groups: M[q,-2]=np.log(r[3]/(1-r[3]))
            return M
        A,y=X(tr),np.array([r[1] for r in tr],float); reg=np.ones(D); reg[-1]=0
        def F(w): z=A@w; p=1/(1+np.exp(-z)); return np.logaddexp(0,z).sum()-y@z+.5*(reg*w*w).sum(),A.T@(p-y)+reg*w
        w=minimize(F,np.zeros(D),jac=True,method="L-BFGS-B",options=dict(maxiter=300)).x; s=X(te)@w; Y=np.array([r[1] for r in te]); out.append(al.auc(s[Y],s[~Y]))
    return np.nanmean(out)
print("hit rate, 8 page groups averaged"); 
for a,b,ai in(("C","S",.70),("t","k",.73),("p","f",.67),("T","K",.72),("l","r",.71)):
    R=rows(a,b); print(a,b,len(R),"AI",ai," ".join(f"{'+'.join(g)} {fit(R,g):.3f}" for g in(["near"],["near","word"],["habit"],["back"],["near","word","habit"],["near","word","back"],["near","word","habit","back"])),flush=True)
