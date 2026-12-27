"""Practice on scribe 2's pages only: random search, then small steps from the best. tune.py out.json n1 n2 [fixed key=value ...]"""
import sys; sys.path[:0]=["human"]
from dev import *; import functools,time
SP=dict(look=(0,.7),eye=(0,1),sx=(3,25),sy=(.7,8),tau=(2,60),pull=(3,300),twin=(1,60),other=(0,.15),rut=(0,.6),half=(20,500),carry=(0,1),above=(0,.8),k0=(.2,8),kp=(.2,30),start=(0,1),tire=(0,.4),room=(0,.3),slip=(0,.02)); LOG={"sx","sy","tau","pull","twin","half","k0","kp"}
@functools.lru_cache(None)
def src(r): return pen.read(GV/f"{r}.learn.txt"),pen.read(GV/f"{r}.layout.txt"),rul()[r]
_b={}
def ev(a):
    o,r,i=a; T_,lay,R=src(r)
    if r not in _b: _b[r]=scribe.Scribe(T_)
    b=_b[r]; b.o={**scribe.D,**o}; b.memo={}; t=parse(pen.dump(b.write(lay,random.Random(i)),0))[0]; return measure(t,R[1],R[2],i)
def score(p,sets,n,base):
    J=[(o,r,base+i) for o in sets for r in RS for i in range(n)]; M=list(p.map(ev,J,chunksize=1)); q=[]
    for k in range(len(sets)): q.append(float(np.mean([board(src(r)[2][0],M[k*2*n+j*n:k*2*n+(j+1)*n])["total"] for j,r in enumerate(RS)])))
    return q
def draw(g): return {k:(math.exp(g.uniform(math.log(a),math.log(b))) if k in LOG else g.uniform(a,b)) for k,(a,b) in SP.items()}
def step(o,g):
    o=dict(o)
    for k in g.sample([k for k in SP if k not in FIX],4): a,b=SP[k]; o[k]=min(b,max(a,o[k]*math.exp(g.gauss(0,.35)) if k in LOG else o[k]+g.gauss(0,.15*(b-a))))
    return o
FIX={}
if __name__=="__main__":
    n1,n2=int(sys.argv[2]),int(sys.argv[3]); FIX.update({k:float(v) for k,v in(x.split("=") for x in sys.argv[4:])}); g=random.Random(7); rul(); t0=time.time(); H_=[]
    with ProcessPoolExecutor(9) as p:
        S=[{**draw(g),**FIX} for _ in range(n1)]; H_=sorted(zip(score(p,S,1,100),S),key=lambda x:-x[0]); print("random",[round(x) for x,_ in H_[:8]],round(time.time()-t0),flush=True)
        top=H_[:12]; top=sorted(zip(score(p,[o for _,o in top],4,200),[o for _,o in top]),key=lambda x:-x[0])
        for q in range(n2):
            S=[{**step(top[g.randrange(min(6,len(top)))][1],g),**FIX} for _ in range(18)]; v=score(p,S,2,300+10*q); c=sorted(zip(v,S),key=lambda x:-x[0])[:4]; c=list(zip(score(p,[o for _,o in c],4,200),[o for _,o in c])); top=sorted(top+c,key=lambda x:-x[0])[:12]; print(q,[round(x,1) for x,_ in top[:5]],round(time.time()-t0),flush=True)
        fin=sorted(zip(score(p,[o for _,o in top[:6]],10,900),[o for _,o in top[:6]]),key=lambda x:-x[0])
    print("fresh seeds",[round(x,1) for x,_ in fin]); print({k:round(v,3) for k,v in fin[0][1].items()}); json.dump(fin,open(sys.argv[1],"w"))
