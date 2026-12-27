"""Same frozen settings, old program against repaired one. Seen after the contest: not a contest score."""
import sys; sys.path[:0]=["human/v2" if "new" in sys.argv else "human"]+["human","pen","battle/round3","battle","battle/round2"]
import scribe,importlib.util; sp=importlib.util.spec_from_file_location("contest","human/contest.py"); c=importlib.util.module_from_spec(sp); sys.modules["contest"]=c; sys.argv[1:]=[a for a in sys.argv[1:]]; sp.loader.exec_module(c)
if __name__=="__main__":
    print(scribe.__file__)
    def y(R): 
        n=k=0
        for _,q in R.values():
            for x in q:
                for l in x[1].splitlines():
                    for w in l.replace("."," ").split():
                        if len(w)>1 and w[0]=="y": n+=1; k+=w[1] in "qo"
        return "words y+q/o %.0f%% of y- words (%d)"%(100*k/max(n,1),n)
    with c.ProcessPoolExecutor(5) as p:
        for n,o in [("both",c.Z["both"]),("memory",c.Z["memory"]),("eyes",c.Z["eyes"]),("none",c.Z["none"]),("both, no ruts",{**c.Z["both"],"rut":0}),("both, no ruts, no looking",{**c.Z["both"],"rut":0,"look":0})]: R=c.play(p,o,24); print(c.line(n,R),"|",y(R),flush=True)
