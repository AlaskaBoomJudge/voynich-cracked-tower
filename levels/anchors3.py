import sys; sys.argv=["x"]; exec(open("levels/anchors.py",encoding="utf8").read().split('print("shared words')[0])
# pretend half of the shared words were respelled: right partner, and same partner from two separate halves
def go(n,PA,PB,reps=20):
    fa,fb=[Counter(w for p in P for w in p) for P in(PA,PB)]; na,nb=sum(fa.values()),sum(fb.values())
    sh=sorted([w for w in fa if fa[w]>=8 and fb[w]>=8],key=lambda w:-min(fa[w]/na,fb[w]/nb))[:120]; r=[]
    for _ in range(reps):
        q=rng.permutation(len(sh)); h=[sh[i] for i in q[:len(q)//2]]; a=[sh[i] for i in q[len(q)//2:]]
        f=lambda x,y:(counts(x,h,a)@counts(y,h,a).T).argmax(1); t=np.arange(len(h)); s1,s2=f(PA[::2],PB[::2]),f(PA[1::2],PB[1::2]); r.append(((f(PA,PB)==t).mean(),(s1==s2).mean()))
    print(f"{n:32s} words {len(sh)}, hidden {len(h)}: right {100*np.mean([x[0] for x in r]):.0f}%, same partner from two halves {100*np.mean([x[1] for x in r]):.0f}%, luck {100/len(h):.0f}%",flush=True)
for n,a,b in J[:4]: go(n,book(a,NA),book(b,NB))
go("Voynich A / B",voy("1"),voy("23")); go("Voynich scribe 2 / scribe 3",voy("2"),voy("3"))
