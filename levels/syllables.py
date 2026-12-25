"""Do Voynich chunks behave like true syllables or letters? Descriptive, run after levels.py."""
from levels import *
Y=re.compile(r"[^aeiouyäöüàèéìòù]*[aeiouyäöüàèéìòù]+(?:[^aeiouyäöüàèéìòù]+$|[^aeiouyäöüàèéìòù](?=[^aeiouyäöüàèéìòù]))?|[^aeiouyäöüàèéìòù]+")
def across(U):
    """bits the last unit of a word saves on the first unit of the next (unseen text, less a shuffle inside blocks of 9 words)"""
    K=[U[i:i+9] for i in range(0,len(U)-9,9)]; rng=random.Random(2)
    def f(K):
        s=m=0
        for a in (0,1):
            tr=[b for i,b in enumerate(K) if i//20%2==a]; te=[b for i,b in enumerate(K) if i//20%2!=a]; u=collections.Counter(w[0] for b in tr for w in b); T=sum(u.values()); q=collections.defaultdict(collections.Counter)
            for b in tr:
                for x,y in zip(b,b[1:]): q[x[-1]][y[0]]+=1
            for b in te:
                for x,y in zip(b,b[1:]):
                    p=(u[y[0]]+.5)/(T+.5*len(u)); d=q.get(x[-1])
                    if d: s+=math.log2((d[y[0]]+len(d)*p)/(sum(d.values())+len(d))/p)
                    m+=1
        return s/m
    return f(K)-st.mean(f([rng.sample(b,len(b)) for b in K]) for _ in range(3))
def line(n,U):
    a=units(U); c=collections.Counter(x for w in U for x in w); t=sum(c.values()); top=sum(v for _,v in c.most_common(20))/t
    print(f"{n:34s} kinds used 3+ {2**a[0]:5.0f}  info {a[1]:.2f}  left after previous {a[2]:.2f}  per word {2**a[3]:.2f}  20 commonest cover {top:.0%}  doubled {2**a[5]:.2f}x  across spaces {across(U):+.2f} bits",flush=True)
W=controls.words
for n,f in (("Pliny","data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess"),("Italian","data__voynich-units__italian__26166.txt"),("German","lm_german.txt")):
    w=W(f)[:N]; line(n+", letters",[tuple(x) for x in w]); line(n+", syllables",[tuple(Y.findall(x)) for x in w])
w=[odd.sq(x) for x in W("data__controls__naibbe__greshko_nathist_output_ciphertext.txt")][:N]; line("Naibbe cipher, chunks",chunks(w))
w=[odd.sq(x) for x in W("data__controls__selfcitation__selfcite_seed1.txt")][:N]; line("self-copying program, chunks",chunks(w))
for n,w in ((n,w[:N]) for _,n,w in voy()): line("Voynich "+n,chunks(w))
