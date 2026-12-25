from run import *
R=[json.loads(l) for l in open(OUT,encoding="utf-8")]
for d in R:
    if d["n"][:2]!="H:": continue
    G=LG(d["g"],d["n"][2:]); H,K=disguise(text(d["n"]),7)
    for k,q in enumerate(halves(H,500)):
        T=S(q,130); T.names=[K[w] for w in T.names]; sh,f,c=truth(T,G); s=np.array(d["sol"][k][0][1]); print(d["g"],d["n"][2:26],"seed",d["seed"],"half",k+1,f"truth {f(c):.0f} found (same words) {f(s):.0f} | right {sum(s[sh]==c[sh])} of {len(sh)}",flush=True)
def fr(s,G): W=[w for _,x in s for w in x]; g=set(G); return sum(w in g for w in W)/len(W)
ch=book("castilian_chirino_espejo_menor_dano_medicina"); sp=gospel("Spanish",32000); print("glue shrinks tokens: Chirino",round(size(glue(ch,MILD))/size(ch),2),"Spanish",round(size(glue(sp))/size(sp),2)); print([x[:14] for _,x in glue(sp)[:2]],glue(ch,MILD)[60][1][:14])
