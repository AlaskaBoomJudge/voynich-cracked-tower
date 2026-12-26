"""small checks for the report"""
from ajlib import *; b=json.load(open(B/"round3/board.json")); print("report's own share:",{n:b["ahead"][n]["kestrel>skribe"] for n in("j1","rank","det")})
for j,l in enumerate(LS): o=sorted([(b["lists"][i][j],i) for i in RK if AU.get(i)!=l])[::-1][:3]; print(l,[(i,round(v,2)) for v,i in o])
use={r:{l:np.array([j for j in USE[r][l] if KEY[r][j][1]!="line_end_enrichment"]) for l in LS} for r in RS}; O={i:lists({r:MU[i,r] for r in RS},use) for i in RK}; k=ranks(O,RK,LS); print("without line-end ratio:",[(i,round(k[i],1)) for i in sorted(k,key=k.get)])
for r in RS: j=IX[r][("lingengyuan","line_end_enrichment")]; print(r,"marks for line-end ratio",{i:round(float(MU[i,r][j]),2) for i in RK})
d2=ld("round3/judge2_main.pkl"); t=lambda o:100*np.average([x[1] for x in o],weights=[x[2] for x in o]); print("REAL on the detective",[round(t(d2["REAL",r]["plain"][0]),1) for r in RS],"sheets A1",[round(x[1],2) for x in d2["REAL","A1"]["plain"][0]])
print("REAL 34 tests: Kestrel without the 5 one-sided tests %.1f, real %.1f"%tuple(100*np.mean([np.mean([np.mean([MU[i,r][A34.index(t)] for t in T34[k] if t[1] not in ONE]) for k in KK if any(t[1] not in ONE for t in T34[k])]) for r in RS]) for i in("kestrel","REAL")))
