"""Could any page start in mid-text? Page by page. Also: do page tops only get a tall sign because they are page tops?"""
from lib import *
T=set("tkpf"); prev=None; rows=[]; pf=defaultdict(Counter)
for n,L in PG.items():
    m=M[n]
    if not re.match(r"f\d",n) or m.get("I") not in("H","S","B"): prev=None; continue
    full=np.median([len(l) for l,_,b in L if not b] or [1]); l0=L[0][0]
    rows.append((m["I"],n,l0[0][0] in T,L[0][1],len(L[-1][0])/full,L[-1][2]))
    for i,(l,a,b) in enumerate(L):
        k="page top" if i==0 else "other top" if a else "line"
        for w in l[1:]:
            for x in w:
                if x in "tkpfTKPF": pf[m["I"],k][x in"pfPF"]+=1
for k,c in pf.items(): print(k,"p,f among tall signs after the first word %.0f%% of %d"%(100*c[True]/c.total(),c.total()))
for I in "HSB":
    R=[r for r in rows if r[0]==I]; print(I,len(R),"pages; top not tall:",[r[1] for r in R if not r[2]],"| last line at least .9 full: %d"%sum(r[4]>=.9 for r in R),"| marked paragraph end at bottom %d"%sum(r[5] for r in R))
D=list(PG); ix={r[1]:r for r in rows}
print("page tops without tall sign whose page before ends in a line at least .9 full:",[(D[D.index(r[1])-1],r[1]) for r in rows if not r[2] and D.index(r[1]) and D[D.index(r[1])-1] in ix and ix[D[D.index(r[1])-1]][4]>=.9])
