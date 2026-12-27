"""Claims 1 and 2. Own counts."""
import sys; sys.path.insert(0,"human/attack_book"); from lib import *; import numpy as np
r=np.random.default_rng(7)
SEC={"plants A":lambda p,h:h.get("I")=="H" and h.get("L")=="A","stars B":lambda p,h:h.get("I")=="S" and int(re.match(r"f(\d+)",p)[1])>=103,"bathing B":lambda p,h:h.get("I")=="B","plants B":lambda p,h:h.get("I")=="H" and h.get("L")=="B"}
bad=lambda w:any("?" in t or t[0]=="@" or t[0]=="{" or t in"*'" for t in w)
def near(a,b):
    if a==b: return True
    if abs(len(a)-len(b))>1: return False
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))==1
    if len(a)<len(b): a,b=b,a
    return any(a[:i]+a[i+1:]==b for i in range(len(a)))
def rows(P,H,f):
    o=[]
    for p,L in P.items():
        if not f(p,H.get(p,{})): continue
        n=len(L); k=0; par=-1; T=sum(len(l["w"]) for l in L)
        plen=[];
        for l in L:
            if l["top"]: plen.append(0)
            plen[-1]+=1
        c=0
        for i,l in enumerate(L):
            if l["top"]: k=0;par+=1
            m=len(l["w"])
            for j,w in enumerate(l["w"]):
                o.append((p,i/max(1,n-1),k,float(l["last"] or (i+1<n and L[i+1]["top"]) or i==n-1),j,m,l["top"],par,plen[par],len(w),bad(w),w,i)); 
            k+=1
    return o
def boot(D,fn,B=1000):
    """D page->array rows; fn(array of rows with page index)"""
    k=list(D); v=fn([D[x] for x in k]); b=np.array([fn([D[k[i]] for i in r.integers(0,len(k),len(k))]) for _ in range(B)]); return v,np.nanpercentile(b,2.5,0),np.nanpercentile(b,97.5,0)
def slope(cols):
    def f(Ds):
        X=[];Y=[]
        for d in Ds: x=d[:,cols]; X.append(x-x.mean(0)); Y.append(d[:,-1]-d[:,-1].mean())
        return np.linalg.lstsq(np.vstack(X),np.concatenate(Y),rcond=None)[0]
    return f
def fifth(Ds):
    a=[];
    for d in Ds:
        q=np.minimum(4,(5*np.arange(len(d))/len(d)).astype(int)); a.append([d[q==0,-1].mean()-d[q==4,-1].mean(),d[q==0,-1].mean()-d[q>0,-1].mean(),d[q<4,-1].mean()-d[q==4,-1].mean()])
    return np.mean(a,0)
s=lambda t:" ".join(f"{a:+.2f} [{b:+.2f},{c:+.2f}]" for a,b,c in zip(*map(np.atleast_1d,t)))
if __name__=="__main__":
  for name,comma,tok in (("ZL",True,TOK),("ZL",False,TOK),("ZL",True,FINE),("IT",True,TOK),("RF",True,TOK)):
    P,H=read(name,comma,tok); H=read()[1]; print("\n=====",name,"commas split" if comma else "commas joined","letters" if tok is FINE else "signs")
    for n,f in SEC.items():
        R=[x for x in rows(P,H,f)]; D=collections.defaultdict(list)
        for x in R:
            if x[6] or x[4]==0 or x[4]==x[5]-1 or x[10]: continue
            #        0 pagepos 1 1/k(second line) 2 log k 3 last 4 wordpos 5 linelen 6 paragraph no 7 k==1, len
            D[x[0]].append((x[1],x[2],np.log(x[2]),x[3],x[4]/(x[5]-1),x[5],x[7],float(x[2]==1),x[9]))
        D={p:np.array(v,float) for p,v in D.items() if len(v)>=40 and len({q[0] for q in v})>=6}
        print(f"{n:10s} {len(D)} pages | fifth 1 minus 5, 1 minus rest, rest minus 5: {s(boot(D,fifth))}")
        print("    top-to-bottom drop: plain",s(tuple(-z for z in (lambda t:(t[0],t[2],t[1]))(boot(D,slope([0]),500)))))
        for lab,c in (("+ line number in paragraph, last line, place in line, words in line",[0,1,3,4,5,7]),("+ log line number instead",[0,2,3,4,5])):
            v,l,h=boot(D,slope(c),500); print("    "+lab,"| page",s((-v[0],-h[0],-l[0])),"| per step in paragraph %+.3f [%+.3f,%+.3f]"%(v[1],l[1],h[1]),"| last line",s((v[2],l[2],h[2])))
        if name=="ZL" and comma and tok is TOK:
            D3={p:d[d[:,3]==0] for p,d in D.items()}; D3={p:d for p,d in D3.items() if len(d)>=40}; print("    fifths without last lines of paragraphs",s(boot(D3,fifth)))
            # only later in paragraphs: compare same line-number words in first and last paragraph halves
            E={p:d[d[:,1]<=3] for p,d in D.items()}; E={p:d for p,d in E.items() if len(set(d[:,6]))>=3}
            if len(E)>5: print("    lines 2-4 of a paragraph only, page drop (3+ paragraphs)",len(E),"pages",s(tuple(-z for z in (lambda t:(t[0],t[2],t[1]))(boot(E,slope([0,1]),500)))))
            # slow start on the true first line: page top line vs later paragraph top lines, words 2..
            known=collections.defaultdict(set); lang="A" if "A" in n else "B"
            for x in rows(P,H,lambda p,h:h.get("L")==lang): known[x[11]].add(re.match(r"f\d*",x[0])[0])
            G=collections.defaultdict(lambda:([],[])); by=collections.defaultdict(list); [by[x[0]].append(x) for x in R]
            for p,v in by.items():
                fo=re.match(r"f\d*",p)[0]; ws=[x[11] for x in v]
                for i,x in enumerate(v):
                    if not x[6] or x[4]==0 or x[4]==x[5]-1 or x[10]: continue
                    G[p][0 if x[12]==0 else 1].append((x[9],100*(known[x[11]]<={fo}),100*any(near(x[11],u) for u in ws[max(0,i-10):i]) if x[12] else np.nan))
            G={p:v for p,v in G.items() if v[0] and len(v[1])>=5}
            def g(V): return np.mean([np.array(a)[:,:2].mean(0)-np.array(b)[:,:2].mean(0) for a,b in V],0)
            v,l,h=boot(G,g); print("    PAGE's first line against later paragraph top lines:",len(G),"pages, length",s((v[0],l[0],h[0])),"| words on no other leaf, points",s((v[1],l[1],h[1])))
            # claim 2 on non-top lines
            K={}
            for p,v in by.items():
                fo=re.match(r"f\d*",p)[0]; X=[x for x in v if not x[6] and 0<x[4]<x[5]-1 and not x[10]]
                if len(X)<40 or p not in D: continue
                a=np.array([100*(known[x[11]]<={fo}) for x in X]); ws=[x[11] for x in X]; e=lambda W:np.array([100.*(len(w)>2 and any(near(w,u) for u in W[max(0,i-10):i])) for i,w in enumerate(W)]); z=np.mean([e([ws[i] for i in r.permutation(len(ws))]) for _ in range(20)],0); K[p]=np.c_[a,e(ws)-z,[100*(ws[i] not in ws[:i]) for i in range(len(ws))]-np.mean([[100*(W[i] not in W[:i]) for i in range(len(W))] for W in ([ws[j] for j in r.permutation(len(ws))] for _ in range(20))],0)]
            for q,t in enumerate(("on no other leaf","echo over chance","new on page, over chance")): print("    non-top lines, first fifth minus fifth fifth; minus rest;",t,s(tuple(z[:2] for z in boot({p:k[:,[q]] for p,k in K.items()},fifth,500))))
