from lib import *
from a2f import start,end
X=voy();A,pg=allpairs(X);d=A[:,2]-A[:,1];v=simv(X,A);names=list(pg); K=len(X)
mu=(np.bincount(A[:,0],v,K)/np.bincount(A[:,0],minlength=K))[A[:,0]]
P=A[:,3].max()+1
def cell(q,B=2000):
    s=np.bincount(A[q,3],(v-mu)[q],P);c=np.bincount(A[q,3],minlength=P);return bs(s,c,B)
def rep(t,groups):
    print("\n"+t+": lag1 | lag2 | lag3 | (pairs at 2)   and heterogeneity at lag 2")
    ch=0;ws=[]
    for g,m in groups:
        r=[cell(m&(d==h)) for h in(1,2,3)]; print(f"  {g:34s} "+" | ".join(fm(x) for x in r),(m&(d==2)).sum()); ws.append((r[1][0],r[1][3]))
    w=np.array([1/max(b,.05)**2 for a,b in ws]);x=np.array([a for a,b in ws]);m=(w*x).sum()/w.sum();Q=(w*(x-m)**2).sum()
    from scipy.stats import chi2; print(f"  heterogeneity Q {Q:.1f} on {len(ws)-1} df p {chi2.sf(Q,len(ws)-1):.3f}")
M=[META[names[p]] for p in range(P)]
I=np.array([M[p].get("I","?") for p in A[:,3]]);H=np.array([M[p].get("H","?") for p in A[:,3]]);L=np.array([M[p].get("L","?") for p in A[:,3]])
rep("SECTION",[(k,I==k) for k in sorted(set(I))]); rep("SCRIBE",[(k,H==k) for k in sorted(set(H))]); rep("DIALECT",[(k,L==k) for k in sorted(set(L))])
first=np.array([X[k].first for k in A[:,0]]);last=np.array([X[k].last for k in A[:,0]])
rep("LINE",[("paragraph opening line",first),("paragraph closing line",last&~first),("other",~first&~last)])
n=A[:,4]; rep("STRETCH LENGTH",[(str(k),n==k) for k in range(3,12)]+[("12+",n>=12)])
pos=np.array([X[k].st+i for k,i in A[:,:2]]) # 0=second word of line
rem=np.array([X[k].N-3-(X[k].st+j) for k,j in A[:,[0,2]]]) # words between j and last inner
# position: place of the first word of the pair. baseline mu is the whole stretch, so any position drift shows here
rep("PLACE OF FIRST WORD OF PAIR (word number in line)",[(str(k+2),pos==k) for k in range(8)])
rep("SPLIT: pair touches stretch edge?",[("touches first or last word of stretch",(A[:,1]==0)|(A[:,2]==n-1)),("inside",(A[:,1]>0)&(A[:,2]<n-1))])
# middle word
q2=d==2; mid=np.array([X[k].w[i+1] for k,i,j,_,_ in A[q2]]); r=(v-mu)[q2]; pp=A[q2,3]; od=np.array([leaf(names[p])%2 for p in pp])
def mt(t,f,top=14,mn=80):
    F=np.array([f(w) for w in mid]); print("\nMIDDLE "+t+"  excess lag2 [95%] n | odd leaves, even leaves")
    for k,c in collections.Counter(F).most_common(top):
        if c<mn: continue
        m=F==k; b=bs(np.bincount(pp[m],r[m],P),np.bincount(pp[m],minlength=P)); print(f"  {k:12s} {fm(b)} n {c:5d} z(vs overall) {(b[0]-1.22)/b[3]:+.1f} | {100*r[m&(od==1)].mean():+.2f} {100*r[m&(od==0)].mean():+.2f}")
mt("start",start);mt("end",end);mt("length",lambda w:str(min(len(w),9)));mt("word",lambda w:w,25,90)
# position-only expectation: replace partner by a word at the same place of another stretch on the same page / same dialect
print("\nPOSITION-ONLY expectation (each word swapped for one at the same place from the start AND the same line length class, same dialect)")
rg=random.Random(3)
def posnull(key):
    D=collections.defaultdict(list)
    for s in X:
        for i,w in enumerate(s.w): D[key(s,i)].append(w)
    R=[]
    for _ in range(12):
        vv=np.empty(len(A)); 
        for t,(k,i,j,_,_) in enumerate(A): 
            s=X[k]; vv[t]=like(rg.choice(D[key(s,i)]),rg.choice(D[key(s,j)]))
        R.append([100*excess(A,vv,g)[0].sum()/(d==g).sum() for g in range(1,7)])
    return np.mean(R,0),np.std(R,0)/12**.5
for t,k in(("dialect, place from start, line length",lambda s,i:(META[s.page].get("L"),s.st+i,min(s.N,13))),("dialect, fifth of line",lambda s,i:(META[s.page].get("L"),int(5*(s.st+i)/max(1,s.N-2))))):
    a,b=posnull(k); print("  "+t+": "+" ".join(f"{g+1}:{a[g]:+.2f}±{b[g]:.2f}" for g in range(6)))
