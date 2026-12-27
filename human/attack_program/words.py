"""Impossible-looking joins made by the shared drawer: words starting y + (q, o, ch...) in the real judged pages and in the stored texts. And how often habits act."""
from al import *
def rate(X,f): n=c=0
for r in MAIN:
    J=info(r)[1]; W=["".join(w) for w in T.words_of(J)]; q=lambda W,p:100*sum(w.startswith(p) for w in W)/len(W)
    print(r,"% of words starting yq/yo/yy, oo, lq, rq, nX, ss | real","%.2f"%q(W,("yq","yo","yy","rq","rr","nq","nn","sq","ss","oo")),"| starting with n: real %.2f"%q(W,"n"),end=" ")
    for n in ("both","memory","eyes","none"):
        X=parse(Path(f"human/texts/{n}.{r}.txt").read_text(encoding="utf8")); Y=["".join(w) for t in X for w in T.words_of(t)]; known=set("".join(w) for w in T.words_of(info(r)[0])); print(f"| {n} %.2f"%q(Y,("yq","yo","yy","rq","rr","nq","nn","sq","ss","oo")),"y-words %.1f (of them yq,yo %.0f%%)"%(q(Y,"y"),100*sum(w[:2] in("yq","yo") for w in Y)/max(1,sum(w[0]=="y" for w in Y))),end=" ")
    print("| real y-words %.1f (yq,yo %.0f%%)"%(q(W,"y"),100*sum(w[:2] in("yq","yo") for w in W)/max(1,sum(w[0]=="y" for w in W))))
