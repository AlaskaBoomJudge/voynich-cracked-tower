"""Is p on paragraph top lines another sign dressed up? Frames of p there against frames of every other sign on the other lines."""
import sys; sys.path.insert(0,"twins/text")
from practice import *
def mark(T,A,B,part,dress=None,rng=None):
    """'1' = signs A on top lines (part: first word / rest / all), '2' = signs B on other lines"""
    o=[]
    for p in T:
        L=[]
        for ws,top,end in p[5]:
            q=[]
            for i,w in enumerate(ws):
                if top and (part=="all" or (part=="first")==(i==0)): w="".join("1" if c in A and (dress is None or rng.random()<dress) else c for c in w)
                elif not top: w="".join("2" if c in B else c for c in w)
                q.append(w)
            L.append((q,top,end))
        o.append(p[:5]+(L,))
    return o
def dist(T,A,B,part,rng,want=(3000,1000),**k):
    U=Uses(mark(T,A,B,part,rng=rng,**k),"2","1",want,rng)
    if U.y.sum()<40: return None
    r=dict(n=int(U.y.sum()))
    for nm,sk in(("whole",(0,1,5,6,7)),("beyond",(5,6,7))): r[nm]=float(score(U,skip=sk,page=False)["S"]) 
    b=score(U,skip=(0,1,2,3,4,5,6,7,8,9,10),page=False); r["raw"]=float(b["S"]); return r
def job(a):
    kind,tx,A,B,part,dr=a; T=text(tx); rng=np.random.default_rng(zlib.crc32(repr(a).encode())); d=dist(T,A,B,part,rng,dress=dr)
    return dict(kind=kind,text=tx,A=A,B=B,part=part,dress=dr,**(d or {}))
if __name__=="__main__":
    j=[]
    c=counts(text("ZL")); V=[x for x in c if x.isalpha() and c[x]>=850 and x not in "in"]; V2=["".join(q) for q in combinations(V,2)]
    for t in("ZL","IT"):
        for part in("rest","first","all"):
            for A in("p","f","pf") if part!="all" else("p",):
                j+=[("costume?",t,A,B,part,None) for B in V+["p"]]
                if t=="ZL" or part=="rest": j+=[("pool",t,A,B,part,None) for B in V2] if A=="p" and part!="all" else []
            j+=[("self",t,x,x,part,None) for x in V+["kt","CS","TK"]]
    c=counts(text("latin")); L=[x for x in c if c[x]>=2000]
    r=np.random.default_rng(5)
    for t in("latin","bacon"):
        for part in("rest","first"):
            j+=[("self",t,x,x,part,.5) for x in L]
            j+=[("other",t,x,y,part,.5) for x in L for y in L if x!=y] if t=="latin" else []
            for q in combinations(L[:12],2):
                j+=[("self2",t,"".join(q),"".join(q),part,.4)]
            j+=[("half2",t,"".join(q),q[0],part,.4) for q in combinations(L[:12],2)] if t=="latin" else []
    print(len(j),flush=True)
    with Pool(3) as p: R=p.map(job,j,chunksize=6)
    json.dump(R,open(D+"/costume.json","w"))
    f=lambda k,t,part,m,**w:[x[m] for x in R if x["kind"]==k and x["text"]==t and x["part"]==part and m in x and all(x[a]==b for a,b in w.items())]
    for m in("raw","whole","beyond"):
        print("=====",m)
        for t in("latin","bacon"):
            for part in("rest","first"):
                for k in("self","self2","half2","other"):
                    v=f(k,t,part,m)
                    if v: print(t,part,k,len(v),"5/50/95%",np.percentile(v,[5,50,95]).round(1))
        for t in("ZL","IT"):
            for part in("rest","first","all"):
                print(t,part,"same sign top v elsewhere:",[(x["A"],round(x[m],1),x["n"]) for x in R if x["kind"]=="self" and x["text"]==t and x["part"]==part and m in x])
                for A in("p","f","pf"):
                    for k in("costume?","pool"):
                        v=sorted([(round(x[m],1),x["B"]) for x in R if x["kind"]==k and x["text"]==t and x["part"]==part and x["A"]==A and m in x]); 
                        if v: print("   ",A,k,v[:12],"... tk rank",[i+1 for i,z in enumerate(v) if set(z[1])==set("tk")],"of",len(v))
    for t in("ZL","IT"):
        N=defaultdict(Counter)
        for p in text(t):
            for ws,top,end in p[5]:
                for w in ws:
                    for i,x in enumerate(w):
                        if x in "ptkf": N[x,top][w[i+1] if i+1<len(w) else "$"]+=1
        for k in sorted(N): s=sum(N[k].values()); print(t,k,s,[(a,round(100*b/s)) for a,b in N[k].most_common(8)])
