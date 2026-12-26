"""Sort every place into its group (only here do the spaces come back in)."""
from hmm import *
def inner(w):
    "last y that is neither first nor last, or n that is not last"
    k=[i for i,c in enumerate(w) if i<len(w)-1 and (c=="y" and i>0 or c=="n")]; return k[-1] if k else None
def places(A):
    P=[]
    for li,o in enumerate(A):
        W=o["W"]; k=np.cumsum([0]+[len(x[0]) for x in W]); n=len(W); R=o["en"][-1]; L=o["st"][0]
        for q,(w,raw,a,b) in enumerate(W):
            last=q==n-1; pos="last" if last else "first" if q==0 else "mid"; ip=inner(w)
            for i in range(len(w)):
                j=k[q]+i
                if j>=len(o["w"])-1: continue
                d=dict(li=li,j=j,p=o["p"],loc=o["loc"],q=q,n=n,c=o["w"][j],nx=o["w"][j+1],word=w,g=o["g"][j],glo=o["glo"][j],ghi=o["ghi"][j],x=(R-(o["gs"][j]))/U,xl=(o["gs"][j]-L)/U,
                    sure=min(o["sig"][j]-o["top"][j],o["sig"][j+1]-o["top"][j+1]),ink=o["ink"][j],kind=o["kind"],i=i,grp=None)
                if i==len(w)-1:   # between words
                    if b=="|": d["grp"]="draw"
                    elif b==",": d["grp"]="f"
                    elif d["c"] in "yn": d["grp"]="c" if q==n-2 else "b0" if q==0 else "b"
                    else: d["grp"]="sp_last" if q==n-2 else "sp"
                    d["cut"]=1
                else:
                    d["cut"]=0
                    if i==ip:
                        d["grp"]="a" if last and q>0 else "d" if pos=="mid" and b!="|" else "adraw" if b=="|" else "d_first"
                        d["tail"]=w[i+1:]; d["head"]=w[:i+1]
                    elif i==0 and d["c"]=="y": d["grp"]="d2" if pos=="mid" else "d2_last" if last else "d2_first"
                    elif d["c"] in "yn": d["grp"]="other_yn"
                    else: d["grp"]="e_last" if last else "e"
                P.append(d)
    return P
def load():
    A=pickle.load(open("squeeze/aligned.pkl","rb")); return A,places(A)
