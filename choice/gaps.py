"""After drawings: same lines, words after the drawing against other mid-line words. Added after habit.txt was seen."""
from base import *
rng=np.random.default_rng(4)
def core(w):
    if "?" in w[:3] or len(w)<2: return None
    if w[0] in "CS": return 0
    if len(w)>2 and w[0] in A and w[1] in "CS": return 1
for src in ("ZL","IT"):
    a=[];ex=[]
    for n,L in load(src):
        for l in L:
            if not l["gap"]: continue
            N=len(l["w"])
            for j,w in enumerate(l["w"]):
                c=core(w)
                if c is None or j==0: continue
                g=j in l["gap"]; k="after" if g else "2nd after" if j-1 in l["gap"] else "other"; a.append((n,l["id"],k,c,w)); 
                if g and c: ex.append(f'{l["id"]}:{w}')
    pg=sorted({x[0] for x in a}); t=lambda k,f=lambda x:1:np.array([[sum(1 for x in a if x[0]==p and x[2]==k and (x[3] or not y)) for y in (0,1)] for p in pg])
    A1,B1,C1=t("after"),t("2nd after"),t("other"); r=lambda M:"%d of %d = %.0f%%"%(M[:,1].sum(),M[:,0].sum(),100*M[:,1].sum()/M[:,0].sum())
    # shuffle places among ch/sh words within a page
    obs=A1[:,1].sum(); by={p:[(x[2]=="after",x[3]) for x in a if x[0]==p] for p in pg}; s=[]
    for _ in range(4000): s.append(sum(np.dot([y[0] for y in v],rng.permutation([y[1] for y in v])) for v in by.values()))
    print(src,"lines with a drawing in them. after the drawing",r(A1),"| next word",r(B1),"| other mid-line words",r(C1),"| within-page shuffle expects %.1f, p %.4f"%(np.mean(s),(1+np.sum(np.array(s)>=obs))/4001)); print("  ",", ".join(ex))
