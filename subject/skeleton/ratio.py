import sys;sys.path.insert(0,"subject/skeleton")
from model import *
R=pickle.load(open(f"subject/skeleton/{sys.argv[1]}.pkl","rb"));G={(n,s,k):tstats(d) for n,l,s,N,k,d in R if N==50}; B=sorted({k[0] for k in G})
for s in SEC:
  for a,b in(("real","seam"),("real","seam+page"),("real","chain"),("real","copy hard"),("messy2","messy2 seam"),("messy2","messy2 seam+page")):
    print(f"{s:10s}{a:7s} vs {b:17s}"," ".join(f"{q}: above in {np.mean([G[n,s,a][q]>G[n,s,b][q] for n in B]):.2f}, {np.median([G[n,s,a][q]/G[n,s,b][q] for n in B]):.2f} times" for q in("linkN1","linkP1","sdnb","sdpb")))
