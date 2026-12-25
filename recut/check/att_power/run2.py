from dress import *
V=T4("Voynich_ZL_23"); X=["T1","Q1","Q3","Q5","Q3r","QC2","QC1","F50","F35","F25","L50","L25","L10"]
print({k:len(GR(V,k)[0]) for k in("Q1","Q3","Q5","Q3r","QC2","QC1")}); print("sample twins",GR(V,"Q3")[0][:12]); T={}
for s in SRC: T.update(build(s,V,X))
measure(T,"B")
