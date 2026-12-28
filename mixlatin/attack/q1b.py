"""Follow-up to question 1: which part of spelling carries the next-word fit? ZL and IT2a, next word only. Take out the first sign and the last two signs only, or everything but those."""
import q1; from q1 import *
full=q1.spell
def edge(t):
    T=t.T[:t.K]; F=sorted({w[:1] for w in T}|{w[:2] for w in T if w[:2] in("ch","sh","qo")}); E=[x for x,k in Counter(w[-2:] for w in T).most_common(15)]+sorted({w[-1] for w in T}); return np.array([[1]+[w.startswith(a) for a in F]+[w.endswith(a) for a in E] for w in T],float)
def rest(t): T=t.T[:t.K]; al=[c for c,_ in Counter("".join(T)).most_common(20)]; return np.array([[1,len(w),len(w)**2]+[w[1:-1].count(a) for a in al] for w in T],float)
if __name__=="__main__":
    for f in("ZL","IT"):
        t=Text(mx.base(f))
        for nm,fn in(("everything",full),("first sign and last signs",edge),("inside signs and length",rest)):
            q1.spell=fn; X=fn(t); a=[resid(t,(1,),n=60,seed=s) for s in range(1,6)]; print(f"{f} next word, taken out: {nm} ({np.linalg.matrix_rank(X)} directions): z left "+", ".join(f"{k} {np.median([y[0][k] for y in a]):.1f}" for k in a[0][0])+f"; share explained {np.mean([y[1]['clean'] for y in a]):.2f}, by dealt spellings {np.mean([y[1]['yardstick'] for y in a]):.2f}",flush=True)
