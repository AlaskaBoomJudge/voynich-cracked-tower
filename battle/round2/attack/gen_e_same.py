"""The battle's own measures 'two_apart' and 'next_line' for gen_e, everything in the short alphabet: does it pass where 'all 11' fail? Also skribe and echo wheel, shortened."""
from cfg import *; sys.path.insert(0,str(R2/"adapters/syllable_gen_e")); import gen_e_side as GS
sh=lambda t:parse(GS.short_text(dump([t])))[0]; KK=("two_apart","near2_5","next_line","near repeat ×")
def one(a): t,r,j=a; L,J=map(sh,halves(*STD[r])); return measure(t,ref(J),set(T.words_of(L)),j)
if __name__=="__main__":
    with ProcessPoolExecutor(1) as p:
        for r in ("B1","B2"):
            L,J=map(sh,halves(*STD[r])); R=ruler(p,L,J,"leaf"); print(r,"book",{k:tuple(round(x,2) for x in R[k]) for k in KK},"(value, error width, other half)")
            for n,f in (("gen_e_as_published",R2/f"texts/side_match_short_alphabet/gen_e_as_published.{r}.txt"),("gen_e_refitted",R2/f"texts/side_match_short_alphabet/gen_e_refitted.{r}.txt"),("skribe",R2/f"texts/skribe_as_published.{r}.txt"),("echo",FILE("echo",r))):
                X=[t if n[:3]=="gen" else sh(t) for t in parse(f.read_text(encoding="utf8"))[:8]]; ms=list(p.map(one,[(t,r,j) for j,t in enumerate(X)])); print("  ",n,{k:f"{np.mean([m[k] for m in ms]):.2f} ({np.mean([zed(R,m,k) for m in ms]):+.1f} errors)" for k in KK})
