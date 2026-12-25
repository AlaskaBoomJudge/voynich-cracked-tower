from comp import *
F={"Pliny":"data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess","Italian":"data__voynich-units__italian__26166.txt","German":"lm_german.txt","Naibbe":"data__controls__naibbe__greshko_nathist_output_ciphertext.txt"}
def job(a):
    n,N,s=a; w=controls.words(F[n])[:N]
    if n=="Naibbe": w=[odd.sq(x) for x in w]
    rng=np.random.default_rng(s); r=random.Random(s); top={x for x,_ in collections.Counter(w).most_common(300)}
    v=[f"{x}~{r.randrange(s)}" if s>1 and x in top else x for x in w]; t=T([(i//225,True,v[i:i+9]) for i in range(0,len(v),9)])
    ids={}; true=np.array([ids.setdefault(x.split("~")[0],len(ids)) if "~" in x else -1 for x in t.types])
    return (n,len(w),s)+run(t,rng,true if s>1 else None)
if __name__=="__main__":
    J=[(n,N,s) for N in(10500,36000) for n in("Pliny","Italian","German") for s in(1,2,4,8)]+[("Naibbe",N,1) for N in(10500,36000)]
    with Pool(5) as p:
        for n,N,s,b,r in p.imap(job,J):
            print(f"{n} {N} words, spellings per common word {s}: unseen half, own order {b:.3f}",flush=True)
            for x in r: print("     ",x,flush=True)
