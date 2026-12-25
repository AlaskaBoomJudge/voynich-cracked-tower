from plant import *
def med5(G,a,b,r,k=5): return float(np.median([score(a,b,G.Z,G.sheets,r,both=False,cen=G.cen)["ring"] for _ in range(k)]))
def job(t):
    what,n,s,kind,K,bg,i=t; r=seed(t)
    if what=="voy": 
        G=grp(n,kind); q=[p["q"] for p in G.P]; v=[score(G.CA,G.CB,G.Z,G.sheets,r,both=False,cen=G.cen)["ring"] for _ in range(40)]; return t,dict(ring=v,hole=hole(G.CA,G.CB,G.Z,G.cen),twin=twin(G.CA,G.CB,G.Z,G.sheets,q,G.cen),T=target(G))
    G=grp(n); q=[p["q"] for p in G.P]
    if what=="arc":
        w=np.radians(K); a,b=plant(G,r,s,"w",12,bg,ang=r.uniform(-w/2,w/2,G.n)); return t,dict(ring=score(a,b,G.Z,G.sheets,r,both=False,cen=G.cen)["ring"])
    if what=="uneven":
        p=r.dirichlet(np.ones(12)); a,b=plant(G,r,s,"w",12,bg,st=r.choice(12,G.n,p=p)); return t,dict(ring=score(a,b,G.Z,G.sheets,r,both=False,cen=G.cen)["ring"])
    a,b=plant(G,r,s,kind,K,bg); o=dict(twin=twin(a,b,G.Z,G.sheets,q,G.cen),hole=hole(a,b,G.Z,G.cen))
    if what=="med": o["ring"]=med5(G,a,b,r)
    return t,o
T=[("voy",n,0,w,0,"",0) for n in("1A","23B","all","1H") for w in SRC]
T+=[("med",n,s,"w",12,bg,i) for n in("1A","23B") for s,bg in((0,"real"),(0,"sheet"),(0,"page"),(.5,"sheet"),(.7,"sheet"),(.5,"real"),(.7,"real")) for i in range(24)]
T+=[(k,n,.9,"w",K,"sheet",i) for n in("1A","23B") for k,K in(("arc",270),("arc",300),("arc",330),("arc",360),("uneven",12)) for i in range(24)]
T+=[("tw",n,s,k,K,bg,i) for n in("1A","1H","23B") for s,k,K in((0,"w",12),(.3,"w",12),(.5,"w",12),(.7,"w",12),(.3,"u",7),(.5,"u",7),(.7,"u",7)) for bg in("sheet","real") for i in range(40)]
if __name__=="__main__":
    with Pool(3) as p,open("cheap.jsonl","w") as f:
        for t,o in p.imap(job,T): f.write(json.dumps([t,o])+"\n"); f.flush()
