"""First unit of ordinary lines, straight from his units (no conversion): book against program"""
from own import *
h=sheets(); tr,te=h[0::2],h[1::2]; ex=T.words_of(tr[:1])
def sh(t):
    c=Counter(l[0][0] for b in t for p in b["pages"] for q,l in p["lines"] if not q); n=sum(c.values()); return {k:c[k]/n for k in ("y","d","s","t","o","q","ch","sh","k")}|{"ydst":sum(c[k] for k in "ydst")/n,"n":n}
def ins(t):
    c=Counter(w[0] for b in t for p in b["pages"] for q,l in p["lines"] if not q for w in l[1:]); return sum(c[k] for k in "ydst")/sum(c.values())
if __name__=="__main__":
  sr=[sh([b])["ydst"] for b in te]
  for n,t in (("fitting half (11)",tr[1:]),("fitting half with model sheet",tr),("test half",te)): print(n,{k:round(v,2) for k,v in sh(t).items()},"inside lines",round(ins(t),2))
  for n,lay in (("fitting",tr[1:]),("test",te)):
      X=[sh(vs.Scribe(ex,HIS,random.Random(9000+i)).write(lay)) for i in range(100)]; print("program",n,{k:round(np.mean([x[k] for x in X]),2) for k in X[0]},"ydst spread %.3f, lowest %.2f"%(np.std([x["ydst"] for x in X]),min(x["ydst"] for x in X)))
  Y=[ins(vs.Scribe(ex,HIS,random.Random(9000+i)).write(te)) for i in range(20)]; print("program inside",round(np.mean(Y),2),"book sheets ydst",[round(x,2) for x in sr])
