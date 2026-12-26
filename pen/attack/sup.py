"""Is 28-36% one-page supply special? Same count for pen rules with no page stack, and for learned words simply shuffled."""
import sys; sys.path[:0]=["pen"]
from contest import *
for r in ROUNDS:
    L,J,_,_=J_(r); b=pen.Book(pen.read(B/f"give/{r}.learn.txt"),stack=0); lay=pen.read(B/f"give/{r}.layout.txt"); w=T.words_of(L); n=len(T.words_of(J)); o=[];q=[]
    for i in range(6):
        g=random.Random(i); o.append(supply(parse(pen.dump(b.write(lay,g),0))[0],L)); q.append(supply(T.lay_out([g.choice(w) for _ in range(n)],J),L))
    print(r,"no stack %.0f, shuffled words %.0f, real %.0f"%(np.mean(o),np.mean(q),supply(J,L)),flush=True)
