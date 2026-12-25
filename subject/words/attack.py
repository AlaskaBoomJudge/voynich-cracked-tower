"""Added after the result: does real Voynich text fool the classifier into 'shift'? Real sheets, false sections, with and without planted topic words / planted shift."""
from words import *; from score import report
D=voy(); rng=np.random.default_rng(5)
def topic(A,B,fr):
    V=[w for w,_ in Counter(w for s in A+B for w in s).most_common(1500)]; lo=int(rng.integers(3,20)); ch=np.arange(lo,len(V)); ch=ch[rng.random(len(ch))<fr]; pt=np.clip((ch*np.exp(rng.normal(0,1.2,len(ch)))).astype(int),lo,len(V)-1); mp={V[a]:V[b] for a,b in zip(ch,pt)}; return A,[[mp.get(w,w) for w in s] for s in B]
for row,(a,b) in ROWS.items():
    F,y,bk=loadp(row); C=Clf(F,y); C2=Clf(F[[x.startswith(FAKE) for x in bk]],y[[x.startswith(FAKE) for x in bk]]); C3=Clf(F[[not x.startswith(FAKE) for x in bk]],y[[not x.startswith(FAKE) for x in bk]])
    A,B=[[x for x in D[g].values() if len(x)>=20] for g in(a,b)]; ob=feats(A,B)
    print("\n##",row,"| trained on all, on Voynich-like only, on real books only: shift",[round(float(c.p(ob[None])[0][[2,3]].sum()),2) for c in(C,C2,C3)],"subject",[round(float(c.p(ob[None])[0][[1,3]].sum()),2) for c in(C,C2,C3)])
    F0,y0,b0,P,k=report(row,quiet=True); m=b0=="ownstars"; S=P[:,2]+P[:,3]
    for c in range(4): q=m&(y0==c); print(f"  star list base, truth {CL[c]:8s}: 'shift present' at .8 in {np.mean(S[q]>=.8):.2f}, 'subject present' at .8 in {np.mean((P[:,1]+P[:,3])[q]>=.8):.2f} (n {q.sum()})")
    al=A+B; n=min(len(A),len(B)); swap=len(A)>len(B)
    for nm in("nothing planted","topic words planted","topic words planted, size like the Voynich's","shift planted"):
        R=[];t=0
        while len(R)<300 and t<4000:
            t+=1; s=set(rng.permutation(len(al))[:n]); u=[al[i] for i in s]; v=[al[i] for i in range(len(al)) if i not in s]; x,z=(v,u) if swap else (u,v)
            if nm[:5]=="topic": x,z=topic(x,z,rng.uniform(.2,.9))
            if nm[:5]=="shift": z=tilt(rng,[q*3 for q in z],rng.uniform(.3,1)) 
            f=feats(x,z)
            if nm.endswith("'s") and not ob[8]/2<=f[8]<=ob[8]*2: continue
            R.append(f)
        R=np.array(R); p=C.p(R); print(f"  real sheets of this row shuffled, {nm}: n {len(R)}, 'shift present' at .8 in {np.mean(p[:,2]+p[:,3]>=.8):.2f}, 'subject present' at .8 in {np.mean(p[:,1]+p[:,3]>=.8):.2f}; spelling middle {np.median(R[:,3]):.2f}, 95% {np.quantile(R[:,3],.95):.2f} (Voynich {ob[3]:.2f}); movement {np.median(R[:,8]):.2f}")
