"""AMENDED score. Plant the rival accounts in the real layout. usage: practice.py group runs"""
import sys
from base2 import *
SRC="ZL"
def weights(P,sc):
    """what words at real drawings look like: front sign by core class, end -y rate (looks only at the edges, never at pairs)"""
    g=[p for p in P if p[3]=="g" and p[2] in sc]; f=defaultdict(list)
    for p in g: a,c=split(p[9]); f[c[0]].append(a)
    e=[p[8] for p in g if endcore(p[8])[-1] in "rls"]
    return f,np.mean([endcore(x)!=x for x in e])
def paint_front(w,f,r):
    c=split(w)[1]; L=f.get(c[0])
    if not L or len(L)<4: return w
    a=L[r.integers(len(L))]; return a+c
def paint_end(w,y,r):
    c=endcore(w); return c+("y" if r.random()<y else "") if c[-1] in "rls" else w
class Chain:
    def __init__(s,P,R,sc):
        s.by=defaultdict(list);s.pg=defaultdict(list);s.all=defaultdict(list)
        for p in P:
            if p[3]!="o" or p[2] not in sc: continue
            last=p[6]==0; s.by[(p[8][-1],last)].append(p[9]); s.pg[(p[0],p[8][-1],last)].append(p[9]); s.all[last].append(p[9]); s.all[(p[0],last)].append(p[9])
        s.first=defaultdict(list)
        for x in R:
            if x["h"] in sc and x["w"][0]: s.first[x["top"]].append(x["w"][0]); s.first[(x["page"],x["top"])].append(x["w"][0])
    def pick(s,r,L,l2): 
        if l2 and r.random()<.3: L=l2
        return L[r.integers(len(L))]
    def make(s,R,r,mode,f,y):
        """mode: carry, paint, pen, half"""
        O=[];prev="";par=None
        for x in R:
            n=len(x["w"])
            for _ in range(3):
                w=s.pick(r,s.first[x["top"]],s.first.get((x["page"],x["top"])))
                if x["par"]!=par or w[0]!=prev: break
            prev=w[0];par=x["par"];W=[w]
            for i in range(n-1):
                last=i==n-2;gap=x["sep"][i]=="|"; forget=gap and (mode=="pen" or mode=="half" and r.random()<.5)
                k=(W[-1][-1],last)
                if forget or not s.by.get(k): w=s.pick(r,s.all[last],s.all.get((x["page"],last)))
                else: w=s.pick(r,s.by[k],s.pg.get((x["page"],)+k))
                if gap and mode!="carry": W[-1]=paint_end(W[-1],y,r); w=paint_front(w,f,r)
                W.append(w)
            O.append(dict(x,w=W))
        return O
def sham(R,r,P,sc,handy=False):
    """unbroken real lines with pretend drawings at the real places in line"""
    Q=[x for x in R if x["h"] in sc and "|" not in x["sep"]]; c=[]
    g=Counter((min(p[5],4),min(p[6],4)) for p in P if p[3]=="g" and p[2] in sc); fr=lambda w:(split(w)[0],split(w)[1][0]); N=sum(g.values())
    for a,x in enumerate(Q):
        for i in range(len(x["w"])-1):
            if x["w"][i] and x["w"][i+1]: c.append((a,i,(min(i,4),min(len(x["w"])-2-i,4)),fr(x["w"][i+1])))
    o=Counter(z[2] for z in c); v=np.array([g[z[2]]/o[z[2]] for z in c])
    if handy:
        G=Counter(fr(p[9]) for p in P if p[3]=="g" and p[2] in sc); O=defaultdict(float)
        for z,t in zip(c,v): O[z[3]]+=t
        v=np.array([t*G[z[3]]/O[z[3]] if O[z[3]] else 0 for z,t in zip(c,v)])
    v/=v.sum(); ch=set(r.choice(len(c),N,replace=False,p=v)); S=[dict(x,sep=list(x["sep"])) for x in Q]
    # the real drawings sit several to a page: move page labels so that pretend drawings share pages in the same way is not needed, pages are kept
    for j in ch: S[c[j][0]]["sep"][c[j][1]]="|"
    return S
if __name__=="__main__":
    sc,K=sys.argv[1],int(sys.argv[2]); R=[x for x in read(SRC) if x["h"] in sc]; P=pairs(R)
    ch={h:Chain(P,R,h) for h in sc}; W={h:weights(P,sc) for h in sc}
    def chain(mode,r): return [y for h in sc for y in ch[h].make([x for x in R if x["h"]==h],r,mode,*W[h])]
    T={"straight on, real words":lambda r:sham(R,r,P,sc),"straight on, handy stops":lambda r:sham(R,r,P,sc,True),"table carries on":lambda r:chain("carry",r),
       "table carries on, repainted":lambda r:chain("paint",r),"half forgets, repainted":lambda r:chain("half",r),"pen habit, repainted":lambda r:chain("pen",r)}
    print(f"scribe {sc}, {K} runs | main score (larger share): median (5% to 95%), runs over 0.5 | front sign taken off | raw | line ends, taken off / raw")
    for n,fn in T.items():
        A=[]
        for k in range(K):
            r=np.random.default_rng(k+1001); z=Score([p for p in pairs(fn(r)) if p[2] in sc],FN); a,b=z.calc("off"),z.calc("raw"); A.append((max(a[3],b[3]),a[3],b[3],a[4],b[4]))
        A=np.array(A); q=np.percentile(A,[50,5,95],axis=0); s=lambda j:f"{q[0,j]:.2f} ({q[1,j]:.2f} to {q[2,j]:.2f}) {100*(A[:,j]>.5).mean():.0f}%"
        print(f"{n:30s} | {s(0)} | {s(1)} | {s(2)} | {q[0,3]:.2f} / {q[0,4]:.2f}",flush=True)
