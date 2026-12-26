"""Neighboring words: does the shape carry over, and more so when the word is the same?"""
from recur import *
def go2(a):
    t,x,y_=a; u=U(text(t),x,y_); e=base(u,u.y); p=sg(e); z=(u.y-p)/np.sqrt(p*(1-p)); r=np.random.default_rng(0)
    P=defaultdict(list)
    for i in range(u.n):
        for j in range(i+1,min(i+8,u.n)):
            a,b=u.R[i],u.R[j]
            if a[5]!=b[5] or a[10]!=b[10] or a[11]==b[11]: continue
            P[min(b[11]-a[11],4),"same" if a[8]==b[8] else "other"].append((i,j))
    o=[f"{t} {nm(x,y_)}"]
    for k in sorted(P): q=np.array(P[k]); v=z[q[:,0]]*z[q[:,1]]; sh=np.std([np.mean(z[q[:,0]]*z[r.permutation(q[:,1])]) for _ in range(200)]); o.append(f"{k[1]} word {k[0]} apart {v.mean():+.2f} (+-{2*sh:.2f}, n {len(q)})")
    return "; ".join(o)
if __name__=="__main__":
    for t in("ZL","IT"):
        for a,b in PAIRS[:3]: print(go2((t,a,b)),flush=True)
