from plant import *
def job(t):
    n,s,kind,K,bg,i=t; r=seed(t); G=grp(n); a,b=plant(G,r,s,kind,K,bg); o=score(a,b,G.Z,G.sheets,r,cen=G.cen); return t,dict(ring=o["ring"],states=o["states"])
T=[(n,s,k,K,"real",i) for i in range(12) for n in("1A","23B","all") for s in(.7,.9) for k,K in(("w",12),("u",7)) if n!="all" or i<8]
if __name__=="__main__":
    with Pool(3) as p,open("power.jsonl","w") as f:
        for t,o in p.imap(job,T): f.write(json.dumps([t,o])+"\n"); f.flush()
