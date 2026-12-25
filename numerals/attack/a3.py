"""Attack 3: shape numbers for things that ARE numbers but are used as a book code or written with several forms; same scorer as the study"""
import sys; sys.path[:0]=["numerals","pixels","numerals/attack"]
from a1 import *; from part1 import score,show,first
rng=np.random.default_rng(3)
U={4:["iiij","iv","iiii"],9:["ix","viiij","viiii"],1:["i","j"],2:["ii","ij"],3:["iii","iij"],5:["v","u"],6:["vi","vj"],7:["vii","vij"],8:["viii","viij","iix"],0:[""]}
T={0:[""],1:["x"],2:["xx"],3:["xxx"],4:["xl","xxxx"],5:["l"],6:["lx","iijs"],7:["lxx","iijsx"],8:["lxxx","iiijs","xxc"],9:["xc","lxxxx","iiijsx"]}
C={0:[""],1:["c"],2:["cc","ijc"],3:["ccc","iijc"],4:["cd","cccc","iiijc"],5:["d","vc"],6:["dc","vjc"],7:["dcc","vijc"],8:["dccc","viijc"],9:["cm","dcccc","ixc"]}
def var(n):
    p=lambda D,d:D[d][rng.integers(len(D[d]))]; return ("m"*(n//1000) if n<5000 else p(U,min(9,n//10000))*(n>=10000)+p(U,n//1000%10)+"M")+p(C,n//100%10)+p(T,n//10%10)+p(U,n%10)
def dmg(w,s,q):
    if rng.random()<q: j=rng.integers(len(w)); w=w[:j]+str(rng.choice(list(s)))+w[j+rng.integers(2):]
    return w
def flw(x): # folio, side, line, word in one written word: roman folio + a/b + letter column... line in roman, word as i-count letter
    x-=1; return roman(x//640+1,"med")+"ab"[x%640//320]+roman(x%320//8+1,"med").upper()+"stuvwxyz"[x%8]
if __name__=="__main__":
    N=22606; J=[]; o1=encode("c1","latin",[N])[0]; o2=reuse("latin",N,.8,rng); z=1/np.arange(1,5001)**1.0; z/=z.sum(); perm=rng.permutation(4999)+1
    J.append(("Roman 1-4999, variant forms",first([var(int(i)) for i in rng.permutation(np.arange(1,5000))]),1))
    J.append(("same, 20% words damaged",first([dmg(var(int(i)),"mdclxvij",.2) for i in rng.permutation(np.arange(1,5000))]),1))
    J.append(("book position, Roman",first([roman(x,"med") for x in o1]),1))
    J.append(("book position re-used, Roman",first([roman(x,"med") for x in o2]),1))
    J.append(("book position re-used, variants",first([var(x) for x in o2]),1))
    J.append(("folio+side+line+word in one word",first([flw(x) for x in o2]),1))
    J.append(("same, 20% damaged",first([dmg(flw(x),"clxvijabCLXVIJstuvwxyz",.2) for x in o2]),1))
    for n in (3000,40000): # numbers without a list: how full can the fill be at all
        J.append((f"true max fill 2400 of {n}",first([roman(int(i),"med") for i in rng.permutation(np.arange(1,n))]),1))
    with Pool(4) as p:
        for r in p.imap(score,J): show(r)
