"""Fair pass mark: each program text is scored as if it were the book (own jackknife); where does the book's |z| fall among them? Study's 21 tests, their code."""
from own import *; sys.path.insert(0,str(ROOT/"copying"))
from outside import outside,reference,jack,KEYS
import pickle
from base import sheets as SH
h=SH("home"); tr,te=h[0::2],h[1::2]; ex=T.words_of(tr[:1]); ref=reference(tr)
d=pickle.load(open(ROOT/"copying/home.pkl","rb")); m={k:np.nanmean([x[k] for x in d["P"]]) for k in KEYS}; sd={k:np.nanstd([x[k] for x in d["P"]],ddof=1) for k in KEYS}
z=lambda f,e:np.array([(m[k]-f[k])/math.sqrt(e[k]**2+sd[k]**2) for k in KEYS])
rz=z(d["real"],d["err"]); Q=[]; import time; t=time.time()
for i in range(200):
    if time.time()-t>540: break
    f,e=jack(vs.Scribe(ex,HIS,random.Random(80000+i)).write(te),ref); Q.append(z(f,e))
Q=np.array(Q); np.save("calib.npy",Q); print(len(Q),"program texts"); lim=np.percentile(np.abs(Q),95,axis=0)
for j,k in enumerate(KEYS): print(f"{k:14s} book z {rz[j]:+5.1f} | 95% of program texts within {lim[j]:.1f} | as far as the book {(np.abs(Q[:,j])>=abs(rz[j])).mean():.3f}")
print("outside their own 95% range:",int((np.abs(rz)>lim).sum()),"of 21"); print("sum z2 book %.0f, program texts 95%% below %.0f, max %.0f"%((rz**2).sum(),np.percentile((Q**2).sum(1),95),(Q**2).sum(1).max()))
