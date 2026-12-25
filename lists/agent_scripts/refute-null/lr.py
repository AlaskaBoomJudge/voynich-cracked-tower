"""adds one second-order knob (likeness two apart) to the held-out first-order model; also parity checks"""
from ev import *; import pickle
from scipy.optimize import minimize_scalar
D=pickle.load(open("d1.pkl","rb"))
for k in list(D)[1:3]:
    r=[];sm=[];pg=[]
    for gi in (1,2,3):
        R_,S_,P_=[],[],[]
        for w,p,per in D[k]:
            K=simof(w); n=K.shape[1]
            if n<=GAPS[gi]: continue
            R_.append(gapsum(K,np.arange(n)[None,None].repeat(len(w),0),(GAPS[gi],))[0,:,0]); S_.append(gapsum(K,per.astype(int),(GAPS[gi],))[0]); P_+=p
        R_=np.concatenate(R_); S_=np.concatenate(S_); f=lambda b:-(b*R_-np.log(np.exp(b*S_).mean(1))).sum(); o=minimize_scalar(f,bounds=(-3,3),method="bounded"); b=o.x
        sc=R_-S_.mean(1); q=np.unique(P_,return_inverse=True)[1]; t=np.bincount(q,sc); z=t.sum()/np.sqrt((t**2).sum()); print(k,f"knob on likeness {GAPS[gi]} apart: weight {b:+.2f}, log-lik gain {-o.fun:.1f} nats, score z over pages {z:+.1f}")
# parity: same line parity across different lines of a page; positions counted in the full line
S=stretches(); pages=collections.defaultdict(list)
for s in S:
    for i,w in enumerate(s.w): pages[s.page].append((w,s.pos+i,s.n))
V,ix,KK=simmat([w for s in S for w in s.w]); A=[]
for p,L in pages.items():
    w=np.array([ix[x[0]] for x in L]); po=np.array([x[1] for x in L]); n=np.array([x[2] for x in L]); K=KK[np.ix_(w,w)]; d=n[:,None]!=n[None]; near=np.abs(po[:,None]-po[None]); row=[]
    for M in (near==0,near==1,near==2,near==3,near==4): row+= [(K*(M&d)).sum(),(M&d).sum()]
    A.append(row)
A=np.array(A,float); 
def e(X):
    r=[100*X[...,2*i]/X[...,2*i+1] for i in range(5)]; return r[2]-(r[1]+r[3])/2
B=np.random.default_rng(0).multinomial(len(A),[1/len(A)]*len(A),size=4000)@A; t=A.sum(0); print("other lines of the page, likeness by difference in place 0..4:",np.round([100*t[2*i]/t[2*i+1] for i in range(5)],2),"; place+2 minus mean of place+1,+3:",fmt(e(t),e(B)))
