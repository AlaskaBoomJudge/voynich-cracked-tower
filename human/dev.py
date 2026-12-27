"""Practice on scribe 2's bathing pages only. dev.py n key=value ... ; several sets separated by /"""
import os,sys; os.environ["VAR"]="s2"; sys.path[:0]=["human","pen","battle/round2/attack"]
from cfg import *; import pen,scribe,pickle,random
from pathlib import Path
GV=Path("battle/round2/kestrel_attack/pages/w/s2/give"); C=Path("pen/s2.pkl")
def rul():
    if C.exists(): return pickle.load(open(C,"rb"))
    o={}
    with ProcessPoolExecutor(4) as p:
        for r in RS: L,J=halves(*STD[r]); o[r]=(ruler(p,L,J,"leaf"),ref(J),set(T.words_of(L)))
    pickle.dump(o,open(C,"wb")); return o
def go(a):
    r,o,i=a; R=rul()[r]; b=scribe.Scribe(pen.read(GV/f"{r}.learn.txt"),**o); t=parse(pen.dump(b.write(pen.read(GV/f"{r}.layout.txt"),random.Random(100+i)),0))[0]; return measure(t,R[1],R[2],100+i),b.size
if __name__=="__main__":
    R=rul(); n=int(sys.argv[1]); sets=[{k:float(v) for k,v in(x.split("=") for x in q.split())} for q in " ".join(sys.argv[2:]).split("/")]
    if len(sets)==1: print("REAL half",*["%s %.0f %s"%(r,(b:=board(R[r][0],[{k:v[2] for k,v in R[r][0].items()}]))["total"],[round(x) for x in b["kinds"].values()]) for r in RS])
    with ProcessPoolExecutor(6) as p:
        for o in sets:
            tot=[];Z={}
            for r in RS:
                q=list(p.map(go,[(r,o,i) for i in range(n)])); b=board(R[r][0],[m for m,_ in q]); tot.append(b); Z[r]=b["z"]
            print(o,"| %.1f"%np.mean([b["total"] for b in tot]),[round(b["total"]) for b in tot],"kinds",[round(np.mean([b["kinds"][k] for b in tot])) for k in range(1,8)],"entries",q[0][1],flush=True)
            if len(sets)==1: print("  "+"  ".join(f"{k}:{Z['B1'][k]:.1f}/{Z['B2'][k]:.1f}" for k in Z["B1"]))
