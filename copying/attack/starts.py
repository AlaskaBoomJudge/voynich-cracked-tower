"""(1) o/qo: how many steps does the test rest on? (2) line-start numbers with own code"""
from own import *; sys.path.insert(0,str(ROOT/"copying"))
import variants
h=sheets(); tr,te=h[0::2],h[1::2]; ex=T.words_of(tr[:1])
def cnt(P):
    c=Counter(); s=n=0
    for q in paras(P):
        for x in q: c["o" if x=="o" else "q" if x=="q" else "ydst" if x in "ydst" else "other"]+=1
        for a,b in zip(q,q[1:]):
            if {a,b}<={"o","q"}: n+=1; s+=a!=b
    return c,s,n
flat=lambda t:[p for b in plain(t) for p in b]
ALL=h[1:]
def ls(t):
    Sh=plain(t); ins=[Counter(w for p in b for q,l in p if not q and len(l)>2 for w in l[1:-1]) for b in Sh]; tot=sum(ins,Counter()); F=[];I=[]
    for b,o in zip(Sh,ins):
        for p in b:
            for q,l in p:
                if q or len(l)<3: continue
                if l[0][0] in "dsyt" and len(l[0])>2: F.append(tot[l[0]]==o[l[0]])
                I+=[tot[w]==o[w] for w in l[1:-1] if w[0] in "dsyt" and len(w)>2]
    return 100*np.mean(F),100*np.mean(I),len(F)
if __name__=="__main__":
  c,s,n=cnt(flat(te)); print("book first signs",{k:round(v/sum(c.values()),2) for k,v in c.items()},"o/q steps",n,"switches",s)
  A=Counter();S=N=0;E_=[]
  for i in range(100):
      c,s,n=cnt(flat(vs.Scribe(ex,HIS,random.Random(9000+i)).write(te))); A+=c;S+=s;N+=n;E_.append(n)
  print("program first signs",{k:round(v/sum(A.values()),2) for k,v in A.items()},"o/q steps per text %.2f, none in %d of 100; switches pooled %d of %d; by its own o:q mix expected %.2f"%(np.mean(E_),sum(x==0 for x in E_),S,N,2*A["o"]*A["q"]/(A["o"]+A["q"])**2))
  r=ls(ALL); J=np.array([ls(ALL[:i]+ALL[i+1:])[:2] for i in range(len(ALL))]); J=np.c_[J,J[:,0]-J[:,1]]; se=np.sqrt((len(J)-1)/len(J)*((J-J.mean(0))**2).sum(0)); print("book first unknown %.1f, inside %.1f, n %d, difference %.1f"%(*r,r[0]-r[1]),"errors",se.round(1))
  for nme,p in (("added",0),("half",.5),("existing",1)):
      X=np.array([ls(variants.V(ex,{**HIS,"prefer":p},random.Random(500+i)).write(ALL)) for i in range(40)]); X=np.c_[X[:,:2],X[:,0]-X[:,1]]; m,s=X.mean(0),X.std(0,ddof=1); print(nme,m.round(1),"z",((m-[r[0],r[1],r[0]-r[1]])/np.hypot(se,s)).round(1))
