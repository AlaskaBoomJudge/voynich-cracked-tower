"""How many single fake texts reach the book's value? And gen_e (short alphabet) on the same habits."""
from recount import *
D=json.load(open(A/"recount.json")); K={"first word of a paragraph / inner words, length in signs":1,"second words starting sh, %":1,"second words with t, %":-1,"words two apart alike, % above same page":1,"next line alike, % above lines 5 to 7 down":1,"one-off words, % of different words":1}
for k,s in K.items():
    print(k); 
    for i in R11: print(f"   {i:13s}"+"  ".join(f"{r} {100*np.mean([s*x[k]>=s*D['book'][r][k] for x in D['fake'][f'{i}.{r}']]):3.0f}%" for r in RS))
print("gen_e, star list, short alphabet")
for r in ("B1","B2"):
    b=count(read(A/f"w/short_{SWAP[r]}.txt")[0]); 
    for v in ("as_published","refitted"):
        X=[count(t,j) for j,t in enumerate(read(R2/f"texts/side_match_short_alphabet/gen_e_{v}.{r}.txt")[:12])]
        print(r,v,{k:(round(b[k],2),round(float(np.mean([x[k] for x in X])),2)) for k in ("first word of a paragraph / inner words, length in signs","words two apart alike, % above same page","next line alike, % above lines 5 to 7 down")},"(book, gen_e)")
