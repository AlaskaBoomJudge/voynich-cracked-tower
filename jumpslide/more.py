"""Follow-ups added after seeing run.txt: block by block; is the jump more than the fade; leave one sheet out; mixtures as sizes"""
import sys; sys.path[:0]=["jumpslide"]
from run import *
rng=np.random.default_rng(5)
def rel(t,drop=None):
    W=t.pieces(5); D=defaultdict(Acc)
    for g in LONG:
        for s,q in G[g].items():
            q=[n for n in q if n in W]; u={UNIT[n]["pos"]:n for n in q if UNIT[n]["ok"]}; add=lambda k,n,i,m,j:D[g,s].add(k,float(W[n][0][i]@W[m][0][j]),W[n][1][i]*W[m][1][j])
            for n in q:
                for i in range(5):
                    for j in range(i): add(f"d{i-j}",n,i,n,j); i-j>=3 and add("ends",n,i,n,j)
            for a,c in(("af","ab"),("bf","bb")):
                if a in u and c in u:
                    for i in range(5):
                        for j in range(5):
                            d=5+j-i; d<=2 and add("turn12",u[a],i,u[c],j); d==1 and add("turn",u[a],i,u[c],j); d>=5 and i!=j and add("turnfar",u[a],i,u[c],j)
            for n in q:
                for m in q:
                    if n<m and num(n)!=num(m):
                        for i in range(5):
                            for j in range(5):
                                if i!=j: add("other leaf",n,i,m,j)
    return D
def show(nm,D):
    T=Acc(); [T.add(k,*v) for a in D.values() for k,v in a.items()]; print(f"{nm:18s}",{k:round(T.r(k)*1e3,2) for k in("d1","d2","d3","d4","turn","turn12","turnfar","other leaf")})
    for a,c in(("d1","turn"),("ends","turn"),("ends","turn12"),("d1","ends"),("ends","other leaf"),("turn12","other leaf")): x=contrast(D,a,c,rng); print(f"      {a} minus {c}: {x[0]*1e3:+.2f} p {x[1]:.4f}",end=";")
    print()
for src in("ZL","IT"):
    P=load(src); D=rel(Text(P)); show(src+" long pages",D)
    for g in LONG: show(src+" "+g[:7],{k:v for k,v in D.items() if k[0]==g})
    for g in LONG:
        o=tests(Text({n:L for n,L in P.items() if BL[n][0]==g}),1,2000); print("   T2",g,o["fade5"]["c"].round(4)*1e3,"p",round(o["fade5"]["p"],4),"T4 inside",o["t4 inside"],"border-mid",o["t4 border-mid"])
    for g in("plants A, scribe 1","plants B, scribe 2"):
        o=tests(Text({n:L for n,L in P.items() if BL[n][0]==g or BL[n][0] in LONG}),1,50,ks=(5,)) if 0 else None
    q=[]
    for g in LONG:
        for s in G[g]: o=tests(Text({n:L for n,L in P.items() if BL[n]!=(g,s)}),1,1000,ks=(5,)); q.append((g[:4],s,o["jump turn"][1],o["fade5"]["p"],o["u page"][1],o["u sheet"][1],round(o["fade5"]["const"],2)))
    print("   leave one long sheet out, largest p: jump %.4f fade %.4f page %.4f sheet %.4f; steady share"%tuple(max(x[i] for x in q) for i in(2,3,4,5)),min(x[6] for x in q),"to",max(x[6] for x in q))
    # each block alone: neighbors in a page, turn, other leaf
    for g in G:
        t=Text({n:L for n,L in P.items() if BL[n][0]==g}); t.grp={g:t.grp[g]}
        W=t.pieces(5); K=5 if g in LONG else 2; D=defaultdict(Acc)
        for s,ns in G[g].items():
            u={UNIT[n]["pos"]:n for n in ns if n in W and UNIT[n]["ok"]}
            for n in ns:
                if n in W: [D[s].add("in1",float(W[n][0][i]@W[n][0][i+1]),W[n][1][i]*W[n][1][i+1]) for i in range(K-1)]
            for a,c in(("af","ab"),("bf","bb")):
                if a in u and c in u: D[s].add("turn",float(W[u[a]][0][-1]@W[u[c]][0][0]),W[u[a]][1][-1]*W[u[c]][1][0])
        x=contrast(D,"in1","turn",rng); T=Acc(); [T.add(k,*v) for a in D.values() for k,v in a.items()]; print(f"   T1 {g:20s} inside {T.r('in1')*1e3:.2f} turn {T.r('turn')*1e3:.2f} jump {x[0]*1e3:+.2f} p {x[1]:.4f} ({len(D)} sheets)")
print("known texts, same table: ends of one page minus page turn (p<=.05 share), 10 each")
for l in("a key per sheet, matched","a key per page, weak","c copy carry, matched","c copy fresh, matched","d drift, one page","d drift, slow","g key per sheet + fast drift","g list per sheet + copying"):
    q=[rel(Text(*make(KINDS[l],k))) for k in range(10)]; z=[contrast(D,"ends","turn",rng) for D in q]; print(f"   {l:32s}{np.mean([x[0] for x in z])*1e3:+.2f}  {np.mean([x[1]<=.05 for x in z]):.1f}")
