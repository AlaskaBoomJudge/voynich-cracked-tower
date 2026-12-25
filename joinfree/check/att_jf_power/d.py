"""settings sweep. Voynich ZL, IT, scribe 1; look-alikes (join+page) 6 ZL 4 IT; memory fakes 3+2 (process.maker 'memory' beta .28, half forgetting at a line end not included); hidden books as yardstick"""
from core import *
from multiprocessing import Pool
S0={}
S0["base"]={}
for s in(2,3,4): S0[f"seed {s}"]=dict(seed=s)
for s in(500,1000,4000,99999): S0[f"span {s}"]=dict(span=s,B=min(500,s//2))
for b in(100,250,1000,3000): S0[f"halves {b}"]=dict(B=b)
for m in(4,16,30): S0[f"min {m}"]=dict(mn=m,Kmax=800 if m==4 else 400)
S0["words 100"]=dict(Kmax=100)
S0["scale ca"]=dict(scale="ca")
S0["place exact"]=dict(place=2); S0["place free"]=dict(place=0)
S0["join 1-1"]=dict(e=(1,1)); S0["join 1-2"]=dict(e=(1,2)); S0["join 2-1"]=dict(e=(2,1)); S0["join 3-3"]=dict(e=(3,3)); S0["join 1-1 span all"]=dict(e=(1,1),span=99999)
S0["no twins"]=dict(nonear=True)
S0["2 apart, none held"]=dict(dist=(2,),e=(0,0)); S0["2 apart, 2-2"]=dict(dist=(2,)); S0["2 apart, 1-1"]=dict(dist=(2,),e=(1,1)); S0["3 apart, none"]=dict(dist=(3,),e=(0,0)); S0["2-4 apart, 1-1"]=dict(dist=(2,3,4),e=(1,1)); S0["2-4 apart, none, no twins"]=dict(dist=(2,3,4),e=(0,0),nonear=True); S0["1-3 apart, 2-2"]=dict(dist=(1,2,3)); S0["1-3 apart, 2-2, no twins"]=dict(dist=(1,2,3),nonear=True)
def job(a):
    n,L,s=a; r=run(L,ks=(2,4,8,16,32),perms=40,**S0[s]); return n,s,r["K"],r["var"],r["z"]
def mem(a):
    """no language: words of the same 500-word stretch, own join, half-remembering a recent word, weaker over a line end, line favourites"""
    e,k=a; L=V if e=="ZL" else IT; w=fl(L); i=[0]; B=[w[j:j+500] for j in range(0,len(w),500)]
    def get(_,r): g=r.sample(B[min(len(B)-1,i[0]//500)],k=200) if len(B[min(len(B)-1,i[0]//500)])>=200 else B[-2]; i[0]+=1; return g
    X=write(["x"]*len(w),get,k,1,mem=.33,pos=1,frame=L); print(e,k,carry(X),carry(L),flush=True); return ("memory",f"{e}{k}"),X
if __name__=="__main__":
    from ab import make
    X={("VOY","ZL"):V,("VOY","IT"):IT}
    for k in range(5): X["look",f"ZL{k}"]=lseam(V,850+k)
    for k in range(3): X["look",f"IT{k}"]=lseam(IT,850+k)
    for n in("german167","salamanca","vienna2875"): X["hidden stock5 habits",n]=make("stock5 habits",n,1)
    with Pool(5) as p:
        for n,L in p.map(mem,[("ZL",1),("ZL",2),("ZL",3),("IT",1),("IT",2)]): X[n]=L
        J=[(n,L,s) for s in S0 for n,L in X.items()]; R=[]; f=open("d.pkl","wb")
        for r in p.imap_unordered(job,J): pickle.dump(r,f); f.flush()
    f.close()
