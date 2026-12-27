"""runs.py 1|2|3 : fresh-seed runs"""
from al import *
B=FZ["both"]; Mm=FZ["memory"]; Ey=FZ["eyes"]; No=FZ["none"]; V4=dict(both=B,memory=Mm,eyes=Ey,none=No); fx=lambda o:{**o,"FIX":1}; dr=lambda o,k:{**o,"DROP":k}
def gap(a,b,name):
    d=(tot(a)-tot(b)).mean(1); se=float(np.sqrt((tot(a).var(1)+tot(b).var(1)).sum()/a.shape[1])/len(d)); print(f"   GAP {name}: {d.mean():+.1f} per match {np.round(d,1)} seed error {se:.2f}, error between matches {d.std(ddof=1)/len(d)**.5:.2f}",flush=True)
if __name__=="__main__":
    w=sys.argv[1]
    with ProcessPoolExecutor(3) as p:
        if w=="1":
            print("== practice pages, fresh seeds"); o=play(p,{**V4,"both, no ruts":{**B,"rut":0},"both, look 0":{**B,"look":0},"memory, no ruts":{**Mm,"rut":0}},PR,24,50000); [gap(o[k],o["none"],k+" - none") for k in o if k!="none"]; gap(o["both, no ruts"],o["both"],"no ruts - both")
            print("== contest matches, fresh seeds"); o=play(p,{**V4,"both, no ruts":{**B,"rut":0},"both, no ruts, look 0":{**B,"rut":0,"look":0},"both, no ruts, look 0, other 0":{**B,"rut":0,"look":0,"other":0},"memory, no ruts":{**Mm,"rut":0},"none + look and other of eyes":{**No,**{k:Ey[k] for k in("look","eye","sx","sy","pull","twin","other","start")}},"eyes, look 0, other 0":{**Ey,"look":0,"other":0}},MAIN,30,60000); pickle.dump(o,open(HERE/"r1.pkl","wb"))
            [gap(o[a],o[b],a+" - "+b) for a,b in (("both","none"),("memory","none"),("eyes","none"),("eyes","both"),("eyes","memory"),("both, no ruts","both"),("both, no ruts","none"),("both, no ruts","both, no ruts, look 0, other 0"),("memory, no ruts","memory"),("none + look and other of eyes","none"),("eyes","eyes, look 0, other 0"))]
        if w=="2":
            print("== same sheets dealt at random"); o=play(p,{**V4,"both, no ruts":{**B,"rut":0}},DEAL,10,70000); [gap(o[a],o[b],a+" - "+b) for a,b in (("both","none"),("memory","none"),("eyes","none"),("eyes","both"),("both, no ruts","both"),("both, no ruts","none"))]
            print("== drawer repaired"); o=play(p,{k+", repaired":fx(v) for k,v in V4.items()}|{"both, repaired, no flow":{**fx(B),"flow":0},"both, repaired, no ruts":{**fx(B),"rut":0}},MAIN,24,60000)
            print("== rare entries dropped"); o=play(p,{f"{n}, seen {k} times or less dropped":dr(v,k) for k in (1,2,4,9) for n,v in (("both",B),("eyes",Ey),("none",No))},MAIN,16,60000)
        if w=="3":
            X={f"copy exactly, look {l}, start {s}, other {o_}":{**B,"pull":1e6,"look":l,"start":s,"other":o_} for l,s,o_ in ((B["look"],B["start"],B["other"]),(B["look"],0,B["other"]),(.3,B["start"],0),(.15,B["start"],0),(.15,0,0),(.07,B["start"],0),(.03,B["start"],0),(0,0,0))}
            print("== exact copying, practice"); play(p,X,PR,16,50000); print("== exact copying, contest"); play(p,X,MAIN,16,60000)
