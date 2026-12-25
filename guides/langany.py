"""Other real languages, shuffled texts and a cipher on the medieval guides. Rule: FUZZY_PROTOCOL.md"""
from medvoy import *
def mix(s):
    r=random.Random(4); o=[]
    for a,x in [y for h in halves(s,500) for y in h]: x=list(x); r.shuffle(x); o.append((a,x))
    return sorted(o,key=lambda z:z[0])
if __name__=="__main__":
    with Pool(int(sys.argv[1])) as p:
        R=[(l+" gospels",gospel(l,21700)) for l in("Spanish","English","Hungarian","Turkish","Hebrew","Korean")]; R+=[(n.split()[0]+" shuffled",mix(s)) for n,s in R if n.split()[0] in("Spanish","Turkish","Korean")]+[("Naibbe cipher",made("data__controls__naibbe__greshko_nathist_output_ciphertext.txt",21700))]
        for g,l in(("LM","latin"),("IT","italianmed"),("CA","castilian")):
            G=S([x for v in lang(l).values() for x in v],220); print(f"\n== guide {g}",flush=True)
            for n,s in R: row(n,s,G,p)
