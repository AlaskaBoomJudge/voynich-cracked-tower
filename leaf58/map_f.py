import numpy as np
def mix(x,A,B):
    K=list(set(A)|set(B)|set(x)); f=lambda c:np.array([c.get(k,0) for k in K],float); p=f(x);p/=p.sum();a=f(A);a/=a.sum();b=f(B);b/=b.sum()
    H=lambda P:-(P*np.log2(np.where(P>0,P,1))).sum(); r=[]
    for l in np.linspace(0,1,21): q=l*a+(1-l)*b; r.append((H((p+q)/2)-(H(p)+H(q))/2,l))
    return min(r)
