"""Parts 1 and 2"""
from lib import *
T=set("tkpf"); rows=defaultdict(Counter); last=defaultdict(list)
for n,L in PG.items():
    if not re.match(r"f\d",n): continue
    g="stars" if M[n].get("I")=="S" else "plants" if M[n].get("I")=="H" else "bathing" if M[n].get("I")=="B" else None
    if not g: continue
    full=np.median([len(l) for l,_,_ in L])
    for i,(l,a,b) in enumerate(L):
        k="page top" if i==0 else "other paragraph top" if a else "ordinary line"; rows[g,k][l[0][0] in T]+=1
        last[g,"page bottom" if i==len(L)-1 else "other paragraph end" if b else "ordinary line"].append(len(l)/full)
for k,c in rows.items(): print(k,"tall first sign %.0f%% of %d"%(100*c[True]/c.total(),c.total()))
for k,c in last.items(): print(k,"words against a usual line %.2f"%np.mean(c))
print()
G=groups(); rng=np.random.default_rng(1)
for kind in("words","pairs","threes"):
    Q=defaultdict(list)
    for g,s in G.items():
        P=[(sh,n,L) for sh,ps in s.items() for n,L in ps if re.fullmatch(r"f\d+[rv]",n)]; S=matrix([L for _,_,L in P],kind); ix=defaultdict(dict)
        base=S[np.triu_indices(len(S),1)].mean()
        for i,(sh,n,_) in enumerate(P): ix[sh][n]=i
        for sh,d in ix.items():
            lv=sorted({key(n)[0] for n in d})
            if len(d)!=4 or len(lv)!=2: continue
            a,b,c,e=[d[f"f{lv[x]}{y}"] for x in(0,1) for y in"rv"]
            Q["1r 1v (one leaf)"].append(S[a,b]-base);Q["2r 2v (one leaf)"].append(S[c,e]-base);Q["1v 2r (inside, flat side by side)"].append(S[b,c]-base);Q["1r 2v (outside, flat side by side)"].append(S[a,e]-base);Q["1r 2r"].append(S[a,c]-base);Q["1v 2v"].append(S[b,e]-base)
    print(kind,"sheets",len(Q["1r 2r"])); [print("   %-36s %+.3f"%(k,np.mean(v))) for k,v in Q.items()]
    i,o,x,y=[np.array(Q[k]) for k in("1v 2r (inside, flat side by side)","1r 2v (outside, flat side by side)","1r 2r","1v 2v")]
    def p(d): f=rng.choice([-1,1],(20000,len(d))); return float(((f*d).mean(1)>=d.mean()-1e-12).mean())
    print("   flat pairs minus crossed pairs %+.3f, chance %.4f"%(((i+o)/2-(x+y)/2).mean(),p((i+o)/2-(x+y)/2)),"| inside minus outside %+.3f, chance (two-sided) %.4f"%((i-o).mean(),2*min(p(i-o),p(o-i))))
