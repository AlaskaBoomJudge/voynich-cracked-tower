"""do special words begin in the first five words of the unit? books, running text, page copier, dealt; all section shapes"""
from core import *
def early(U,k=5):
    s=specials(U,"exact",2); h=sum(x[5][0]<k for x in s)
    from math import comb
    e=sum(1-comb(len(U[x[0]])-k,x[2])/comb(len(U[x[0]]),x[2]) for x in s); return h/max(1,len(s)),(h+.5)/(e+.5),h/len(U)
if __name__=="__main__":
    for si,sec in enumerate(SEC):
        lens=[len(u) for u in voynich(*SEC[sec])[0]]; print("==",sec,"  share of special words that begin in the first 5 / times luck / per unit;  page copier the same")
        for n in["egerton","macerlat","macercas","crescenzi","pozzuoli","stars","platearius","scot","torrella","tratados"]:
            r=np.random.default_rng(si); 
            if n in("platearius","scot","torrella","tratados"): w=[x for _,b in book(n) for x in b]; U=cut(w[5000:],[[0]*l for l in lens])
            else: U=shape(book(n),lens,r)[0]
            if len(U)<8: continue
            c=calibrate(U,r); Z=np.array([early(copier(U,r,c)) for _ in range(20)]); print(f"  {n:12s}",np.round(early(U),2),"  copier",Z.mean(0).round(2),"+-",Z.std(0).round(2),flush=True)
