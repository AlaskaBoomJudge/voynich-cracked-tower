"""ADDED AFTER THE FIRST LIST CAME OUT EMPTY: habits that no program gets right everywhere, what the best two still miss, and a recount of the detective's shared clues by plain counting -> wrong2.txt"""
from wrong import *
ok={k:{i:sum(k in IX[r] and abs(V[i,r][IX[r][k]])<2 for r in RS) for i in RANKED+["REAL"]} for k in names if all(k in IX[r] for r in RS)}
full_=[k for k in ok if ok[k]["REAL"]==4]; no=[k for k in full_ if max(ok[k][i] for i in RANKED)<4]
print(f"{len(full_)} of {len(ok)} tests are passed by the real other half in all four matches.\nHow many of these each program passes in all four:",{LABEL[i]:sum(ok[k][i]==4 for k in full_) for i in sorted(RANKED,key=lambda i:-sum(ok[k][i]==4 for k in full_))}); print("\nPASSED BY NO PROGRAM IN ALL FOUR MATCHES:",len(no))
for k in sorted(no,key=lambda k:(max(ok[k][i] for i in RANKED),np.mean([ok[k][i] for i in RANKED]))):
    print(f"\n{k[0]}: {k[1]} | most matches passed: "+", ".join(f"{i} {ok[k][i]}" for i in sorted(RANKED,key=lambda i:-ok[k][i])[:4])); 
    for r in RS: q=[val(i,r,k) for i in RANKED]; print(f"   {r} book {RU[r][k][0]:.3f} (other half {RU[r][k][2]:.3f}) skribe {val('skribe',r,k):.3f} drift {val('drift',r,k):.3f}  all programs {np.nanmin(q):.3f} to {np.nanmax(q):.3f}")
for i in ("skribe","drift"):
    print(f"\nMISSED BY {i} in 3 or 4 matches, always on the same side, real half passes all four:")
    for k in full_:
        z=np.array([V[i,r][IX[r][k]] for r in RS])
        if ok[k][i]<=1 and abs(np.sign(z).sum())==4: print("  ",k[0],"|",k[1],"z",z.round(1).tolist(),"book",[round(RU[r][k][0],3) for r in RS],"fake",[round(val(i,r,k),3) for r in RS])
# ---------- plain counts
def cl(t):
    A=[l for b in t for p in b["pages"] for ps,l in p["lines"] if ps]; Z_=[l for b in t for p in b["pages"] for ps,l in p["lines"] if not ps]; W=T.words_of(t); mid=[w for l in Z_ for w in l[1:-1]]; h=lambda X,f:100*np.mean([f(w) for w in X]); s2=[l[1] for l in Z_ if len(l)>2]; le=lambda X:np.mean([len(w) for w in X]); e=[l[-1] for l in Z_ if len(l)>1]
    return {"signs in the first word of a paragraph":le([l[0] for l in A]),"same, against inner words of other lines (ratio)":le([l[0] for l in A])/le(mid),"paragraph's first word 5 signs or more, %":h([l[0] for l in A],lambda w:len(w)>=5),"line-first words that end in m, %":h([l[0] for l in Z_],lambda w:w[-1]=="m"),"m-ending inner words, %":h(mid,lambda w:w[-1]=="m"),"second words of lines with t, %":h(s2,lambda w:"t" in w),"inner words with t, %":h(mid,lambda w:"t" in w),"second words of lines that begin with sh, %":h(s2,lambda w:w[0]=="sh"),"inner words that begin with sh, %":h(mid,lambda w:w[0]=="sh"),"last words of lines with p, %":h(e,lambda w:"p" in w),"inner words with p, %":h(mid,lambda w:"p" in w),"top-line words (not first) that end in t, %":h([w for l in A for w in l[1:]],lambda w:w[-1]=="t")}
print("\nPLAIN COUNTS"); bk={r:cl(halves(*ROUNDS[r])[1]) for r in RS}; ex={g_:cl(sheets(g_)) for g_ in ("bath","s2plants")}; fk={(i,r):(lambda q:{k:np.mean([x[k] for x in q]) for k in q[0]})([cl(t) for t in get(i,r)]) for i in RANKED for r in RS}
for k in bk["A1"]:
    print("\n"+k+"\n   book "+" ".join(f"{r} {bk[r][k]:.2f}" for r in RS)+"  | pages outside the battle: scribe 2 bathing %.2f, plants %.2f"%(ex["bath"][k],ex["s2plants"][k]))
    for i in RANKED: print(f"   {i:13s}"+" ".join(f"{r} {fk[i,r][k]:.2f}" for r in RS))
