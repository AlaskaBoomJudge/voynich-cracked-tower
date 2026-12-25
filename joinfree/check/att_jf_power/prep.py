import time; t0=time.time()
from habit import *
import pickle
R="PROJECT/"
T={}
for f in sorted(glob.glob(P+"texts4/*~0~0.txt")): T[os.path.basename(f)[:-8]]=rd(f)
G={os.path.basename(f)[:-4]:rd(f) for f in sorted(glob.glob(P+"texts/*_clean.txt"))}
G["naibbe"]=TX("naibbe")
M={}
for f in sorted(glob.glob(R+"data/raw/medieval_books/*.txt")):
    n=os.path.basename(f)[:-4]
    if n=="SOURCE": continue
    try:
        w=[x for x in re.findall(r"[^\W\d_]+",U.normalize("NFC",open(f,encoding="utf-8").read().lower()))]
        if len(w)>23000: M[n]=w[len(w)//2-10850:len(w)//2+10850]
    except Exception as e: print(f,e)
pickle.dump((T,G,M),open(W+"/t.pkl","wb")); print(time.time()-t0,len(T),{k:sum(map(len,v)) for k,v in G.items()},list(M))
for k,v in M.items(): print(k," ".join(v[3000:3018]))
for k,v in T.items(): print(k," ".join(fl(v)[3000:3012]))
