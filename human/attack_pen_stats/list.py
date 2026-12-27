from common import *
s=defaultdict(list)
for p in I:
    r=R.get(p); s[I[p].get("Q","?")+I[p].get("B","?")].append(p+":"+I[p].get("H","-")+I[p].get("I","-")+I[p].get("F","-")+(":%.0f/%.2f/%d/t%.1f"%(r["angle"],r["contrast"],r["n"],r["tilt"]) if r else ":none"))
for k in s: print(k,*s[k])
print([p for p in R if p not in I])
