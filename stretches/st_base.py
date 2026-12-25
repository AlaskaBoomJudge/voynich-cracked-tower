"""Shared pieces for the stretch study. Score and search are those of guides/match2.py; the search runs in st_solve.exe (same steps, faster)."""
import sys,os,struct,subprocess,tempfile
sys.dont_write_bytecode=True
for v in("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
OUTD=os.path.dirname(os.path.abspath(__file__)); GD=os.path.abspath(os.path.join(OUTD,"..","guides"))
sys.path.insert(0,GD); os.chdir(GD)
from medvoy import *
from own2 import book,getlines
LJ=json.load(open(os.path.join(OUTD,"longest.json"))); STAR,BATH=[x["pages"] for x in LJ if x["k"]==10][:2]
SZ={"star":9907,"bath":6957}; ST=(40,60,80,130,130,220); THREADS=5
def solvemany(jobs,islands=16,n0=40,steps=9000,threads=THREADS,batch=400):
    """jobs: list of (T,G,seed). Returns for each a list of (value, assignment), best first, like match2.full"""
    out=[]
    for z in range(0,len(jobs),batch):
        J=jobs[z:z+batch]; gi={}; gl=[]
        for T,G,s in J:
            if id(G) not in gi: gi[id(G)]=len(gl); gl.append(G)
        d=tempfile.mkdtemp(prefix="st_"); a,b=os.path.join(d,"j"),os.path.join(d,"o"); F=lambda x:np.asarray(x,np.float32).tobytes()
        with open(a,"wb") as h:
            h.write(struct.pack("i",len(gl)))
            for G in gl:
                r=[]; 
                for k in range(3): Eg=np.outer(G.f,G.f)*G.N[k]; r.append((G.C[k]+2.)/(Eg+2.))
                h.write(struct.pack("i",len(G.names))); [h.write(F(np.log(x))) for x in r]; [h.write(F(x-1)) for x in r]
            h.write(struct.pack("i",len(J)))
            for T,G,s in J:
                K,M=len(T.names),len(G.names); st=[min(x,K if i%2==0 else M) for i,x in enumerate(ST)]; h.write(struct.pack("7i",gi[id(G)],K,s,islands,n0,steps,len(st))+struct.pack(f"{len(st)}i",*st)+F(T.N)+F(T.f)); [h.write(F(c)) for c in T.C]; h.write(F(linear(T,G)))
        subprocess.run([os.path.join(OUTD,"st_solve.exe"),a,b,str(threads)],check=True)
        with open(b,"rb") as h:
            for T,G,s in J:
                K=len(T.names); out.append(sorted([(struct.unpack("d",h.read(8))[0],np.frombuffer(h.read(4*K),np.int32).astype(int)) for _ in range(islands)],key=lambda x:-x[0]))
        os.remove(a); os.remove(b); os.rmdir(d)
    return out
