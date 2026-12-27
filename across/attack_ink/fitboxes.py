"""Word boxes for every non-star page (and f58) placed with starink/refit.py's fitter (ink yes/no only). -> fit.json"""
import sys,json; sys.path[:0]=["starink","human/pen"]
import refit; from concurrent.futures import ProcessPoolExecutor
if __name__=="__main__":
    have=json.load(open("starink/maps.json")); P=[p for p in refit.BX if p in refit.MP and p not in have]
    out=dict(have); q={}
    with ProcessPoolExecutor(3) as ex:
        for i,r in enumerate(ex.map(refit.one,P)): out[r[0]]=r[3]; q[r[0]]=(round(float(r[1]),4),round(float(r[2]),4)); i%20 or print(i,r[0],q[r[0]],flush=True)
    json.dump(out,open("across/attack_ink/fit.json","w")); json.dump(q,open("across/attack_ink/fit_score.json","w")); print("done",len(P))
