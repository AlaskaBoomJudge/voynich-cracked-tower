"""Fairness: do the letter-tie books also 'explain' the word order of a real language? If yes, the test cannot separate them."""
from own2 import *
import ruler; ruler.halves=lhalves
def book1(L,seed,e,s): return book([(("x",a,b),x) for (h,a,b),x in L],seed,e,s)
if __name__=="__main__":
    J=[("Columella",fake(cut(P("columella*.tess"),20000))),("Italian gospels",fake(gospel("Italian",20000))),("German gospels",fake(gospel("German",20000)))]
    # Latin cut to short words like the Voynich: first 5 letters only
    J.append(("Columella, words cut to 5 letters",[(k,[w[:5] for w in x]) for k,x in J[0][1]])); J.append(("Columella, words scrambled inside",[(k,[(lambda q:"".join(random.Random(q).sample(q,len(q))))(w) for w in x]) for k,x in J[0][1]]))
    for n,L in J:
        a,_,c=decomp(L); print(f"{n:36s} {a:+4d} {c}",flush=True)
        for e,s in((2,2),(3,3),(99,2)): R=[decomp(book1(L,i,e,s)) for i in range(1,5)]; print(f"     tie {e} ends, {s} starts: {np.mean([r[0] for r in R]):+4.0f}  distances {np.mean([r[2] for r in R],0).round().tolist()}",flush=True)
