import time; from core import *
P,_=load("ZL"); rng=np.random.default_rng(5); size=np.array([sum(len(l[0]) for l in x) for _,x in P]); t=time.time(); R=60
mx={"whole":[],"peers":[]}; rho=[]
B0=[]
for b in range(8):
    D=drift(P,rng); B=Book(D)
    r=[]
    for m in mx: M,_,par=final(B.score(m,R,b)); S=tot(M); mx[m].append(S.max()); r.append(spear(S,size)); B0.append((b,m,S))
    rho.append(r)
    if b==0: print("secs per book",time.time()-t,flush=True)
print("M1 length correlation whole/peers",np.round(rho,2).tolist(),"mean",np.mean(rho,0).round(3))
print("highest S per drift book",{m:np.round(v,2).tolist() for m,v in mx.items()})
cut={m:np.quantile(v,.95) for m,v in mx.items()}; print("cut",cut)
for m,v in mx.items(): print("M3 leave-one-out false alarms",m,sum(v[i]>np.quantile(np.delete(v,i),.95) for i in range(8)),"of 8")
for frac in(.1,.2,.4,.7,1):
    h=[];c=[];w=[];sm=[]
    for b in range(4):
        D,T=plant(drift(P,rng),rng,frac); B=Book(D); M,_,_=final(B.score("peers",R,b)); S=tot(M); rk=np.argsort(np.argsort(-S)); h+=list(rk[T]<10); c+=list(S[T]>cut["peers"]); w+=list(S[T]); sm+=list(size[T])
    print("planted",frac,"top ten",np.mean(h),"above cut",np.mean(c),"mean S",np.mean(w).round(2),"| under 150 words:",np.mean(np.array(h)[np.array(sm)<150]).round(2),"over:",np.mean(np.array(h)[np.array(sm)>=150]).round(2),"n",len(h),flush=True)
