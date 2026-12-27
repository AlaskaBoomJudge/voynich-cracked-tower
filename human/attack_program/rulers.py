from al import *
if __name__=="__main__":
    o={}
    with ProcessPoolExecutor(3) as p:
        for r in DEAL: o[r]=ruler(p,info(r)[0],info(r)[1],"sheet" if r[2]=="A" else "leaf"); print(r,"real other half scores",round(float(tot(mypts(o[r],{k:v[2] for k,v in o[r].items()}))),1),flush=True)
    json.dump(o,open(HERE/"rulers.json","w"))
