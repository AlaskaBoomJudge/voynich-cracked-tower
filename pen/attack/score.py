"""Other seeds, other settings, simplified books. Same scorer as contest.py. usage: score.py part(0/1); one process each."""
import sys; sys.path[:0]=["pen"]
from contest import *
class NoFit(pen.Book):
    def __init__(s,T,**o): super().__init__(T,**o); s.cf={};s.ec={}
class Flat(pen.Book):   # no weighted draws: every list entry equally likely, fit tables off
    def __init__(s,T,**o):
        super().__init__(T,**o); s.cf={};s.ec={}
        for n in("F","F1","F2","C","E","EL","S","SL","S1"): setattr(s,n,Counter({k:1 for k in getattr(s,n)}))
S={"frozen, seeds 5000+":(pen.Book,{},5000,40),"frozen, seeds 9000+":(pen.Book,{},9000,40)}
for k,o in {"2 tries":dict(m=2),"4 tries":dict(m=4),"10 tries":dict(m=10),"stack 40/125":dict(np=40,ns=125),"stack 160/500":dict(np=160,ns=500),"look back .2":dict(reuse=.2),"look back .6":dict(reuse=.6),"change .6":dict(change=.6),"join weight 1.5":dict(pw=1.5),"back 20":dict(back=20)}.items(): S[k]=(pen.Book,o,700,12)
S["no part-fit tables"]=(NoFit,{},700,12); S["equal chances, no part-fit tables"]=(Flat,{},700,12); S["2 tries, no fit tables, small stack"]=(NoFit,dict(m=2,np=40,ns=125),700,12)
def run(a):
    n,r,i=a; c,o,s,_=S[n]; L,J,rj,kn=J_(r); t=parse(pen.dump(c(pen.read(B/f"give/{r}.learn.txt"),**o).write(pen.read(B/f"give/{r}.layout.txt"),random.Random(s+i)),i))[0]
    return measure(t,rj,kn,9000+i),supply(t,L)
if __name__=="__main__":
    if 1:
        for n in list(S)[int(sys.argv[1])::2]:
            q={r:[run((n,r,i)) for i in range(S[n][3])] for r in ROUNDS}; b=[board(D_["ruler"][r],[x[0] for x in q[r]])["total"] for r in ROUNDS]
            print(f"{n:38s} {np.mean(b):.1f} {[round(x,1) for x in b]} supply {[round(np.mean([x[1] for x in q[r]])) for r in ROUNDS]}",flush=True)
