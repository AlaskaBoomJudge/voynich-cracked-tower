"""Sharpest ink step on every star page: eight lines above against eight lines below (at least 5 lines from each end)."""
import numpy as np; from stars import H,O,F
for t,D in(("own 2014",H),("own 2004",O),("starink",F)):
    R=[]
    for p in D:
        if not p.startswith("f1"): continue
        L=sorted({r["L"] for r in D[p]}); v=np.array([np.median([r["dark"] for r in D[p] if r["L"]==l]) for l in L]); b=max(((np.median(v[i:i+8])-np.median(v[max(0,i-8):i])) for i in range(5,len(v)-5)),key=abs); i=max(range(5,len(v)-5),key=lambda i:abs(np.median(v[i:i+8])-np.median(v[max(0,i-8):i]))); R.append((round(float(b),2),p,f"line {i+1} of {len(v)}"))
    print(t,sorted(R,key=lambda q:-abs(q[0]))[:7])
