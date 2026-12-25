from lib import *
def setup(ed,drop=None,only=None):
    pg=[];leaf_n=[];run=0;prev=0
    for p in load(ed):
        m=p["m"]; k=re.match(r"f(\d+)",p["n"]); f=int(k[1]) if k else 86
        if f>prev+1: run+=2*(f-prev-1)
        prev=max(prev,f); run+=1
        w=[w for t,q,top,end in p["it"] if t[0]=="P" and not top for w in q[1:-1]]
        if (m.get("H"),m.get("L")) not in (("1","A"),("2","B"),("3","B")) or len(w)<30: continue
        if drop and m["Q"]==drop: continue
        if only and m["H"] not in only: continue
        pg.append(dict(n=p["n"],h=m["H"],g=m["H"]+m["I"],q=m["Q"],b=m.get("B","0"),leaf=f,pos=run,side=p["n"][len(str(f))+1:][:1],w=w))
    for h in "123":
        P=[p for p in pg if p["h"]==h]
        for i,p in enumerate(P): p["own"]=i
        for i,p in enumerate(sorted(P,key=lambda p:(p["q"],p["b"],p["pos"]))): p["sh"]=i
    c={}
    for p in pg: c[p["g"]]=c.get(p["g"],0)+1
    for p in pg:
        if c[p["g"]]<4: p["g"]=p["h"]+"x"
    return pg
def design(pg):
    v=lambda k:[p[k] for p in pg]; S=[p["q"]+p["b"] for p in pg]; d=lag(v("pos")); nu=[eq(v("leaf")),eq(S),eq(v("q")),eq(v("side"))]+[np.exp(-d/t) for t in(3,10,30)]
    looks=[]
    for ck,rg in(("pos",range(3,41)),("leaf",range(2,21)),("own",range(3,41)),("sh",range(3,41))):
        x=v(ck); D=lag(x)
        for T in rg:
            K1=((D%T==0)&(D>0)).astype(float); K2=np.cos(2*np.pi*D/T); good=[]
            for h in sorted(set(v("h"))):
                m=np.array(v("h"))==h; sp=np.ptp(np.array(x)[m])+1
                if sp>=2*T and (K1[np.ix_(m,m)]*(eq(S)[np.ix_(m,m)]==0)).sum()>=20: good.append(h); looks+= [((ck,T,"same",h),h,K1),((ck,T,"smooth",h),h,K2)]
            if len(good)>1: 
                mm=np.isin(v("h"),good); mk=np.outer(mm,mm); looks+=[((ck,T,"same","all"),None,K1*mk),((ck,T,"smooth","all"),None,K2*mk)]
    return Design(v("g"),v("h"),nu,looks,[len(p["w"]) for p in pg])
if __name__=="__main__":
    pg=setup("ZL"); D=design(pg); print(len(pg),Counter(p["g"] for p in pg),"looks",len(D.names),"words",sum(len(p["w"]) for p in pg))
    X,Xa,Xb,N,_=feats([p["w"] for p in pg]); D.fit(X,Xa,Xb); print("level strengths leaf,sheet,quire,side,fade3,10,30,page alone"); [print(k,v.round(3)) for k,v in D.th.items()]
    B,C=books(); print({k:len(v) for k,v in {**B,**C}.items()})
