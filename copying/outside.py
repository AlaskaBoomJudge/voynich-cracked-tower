"""The outside tests. Input: his data shape (list of sheets -> pages -> (paragraph_start, words as tuples of units)). Real and made text go through the same code."""
import re,math,numpy as np
from collections import Counter,defaultdict
from functools import lru_cache
J=[("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")]
@lru_cache(None)
def S(w):
    s="".join("*" if u[0]=="@" else u.strip("{}") for u in w)
    for a,b in J: s=s.replace(a,b)
    return s
NAMES=[ # key, plain name, source, has the program any rule or memory that could make it?
("near2_5","words 2 to 5 apart are alike","joinfree 4",1),
("near6_20","words 6 to 20 apart are alike","joinfree 4",1),
("two_apart","words two apart in a line are alike","joinfree 4",1),
("next_line","next line more alike than far lines","joinfree 4, 6",1),
("page_turn","jump in spelling at the page turn","FOR_AGENTS A3",0),
("rare_page","rare words keep to one page","FOR_AGENTS A8",1),
("growth","new words keep coming","vocabulary, recut",1),
("cover_half","number of words that make half the text","vocabulary, recut",1),
("valid_once","once-only words one sign from a common word","oddwords, benford",1),
("open_changes","word start changes, rest stays","persistence",1),
("middles","tie between word middles","middles, recut",1),
("join_kind","the same joins between words","recut 3",1),
("drop_in","drop first sign: unknown words become known","undo",1),
("drop_first","extra gain for line-first words","undo, A9",1),
("second_sign","second sign of line-first words","undo, A9",1),
("bare_bench","plain ch, sh words rare at line start","undo, A9",1),
("top_pf","p, f through the paragraph's top line","undo",0),
("above","line avoids the first sign of the line above","lines",0),
("o_qo","o and qo take turns down the page","lines",0),
("order","order of first signs down the page","lines",0),
("loop_l","t rare after l, against k","FOR_AGENTS A6",1)]
KEYS=[n[0] for n in NAMES]
BIG={}
@lru_cache(None)
def vec(w):
    s="#"+w+"#"; ids=sorted({BIG.setdefault(s[i:i+2],len(BIG)) for i in range(len(s)-1)}); return ids
def gram(ws):
    V=np.zeros((len(ws),3000),np.float32)
    for i,w in enumerate(ws):
        v=vec(w); V[i,v]=1/math.sqrt(len(v))
    V=V[:,:len(BIG)+1]; return V,V@V.T
def H(c):
    v=np.array(list(c.values()),float); v/=v.sum(); return -(v*np.log2(v)).sum()
def MI(p): return H(Counter(a for a,_ in p))+H(Counter(b for _,b in p))-H(Counter(p))
def js(a,b):
    A,B=sum(a.values()),sum(b.values()); r=0
    for k in set(a)|set(b):
        p,q=a[k]/A,b[k]/B; m=(p+q)/2; r+=(p*math.log2(p/m) if p else 0)/2+(q*math.log2(q/m) if q else 0)/2
    return 100*r
STRIP=re.compile(r"^(qo|q|o|y|d)(?=..)")
def rest(w): # opening = small prefix + first sign; the remainder is what follows
    b=STRIP.sub("",w); return b[1:]
def neigh(w,known,signs):
    for i in range(len(w)):
        if w[:i]+w[i+1:] in known: return True
        for s in signs:
            if w[:i]+s+w[i+1:] in known: return True
    return any(w[:i]+s+w[i:] in known for i in range(len(w)+1) for s in signs)
def joins(lines):
    """log (observed+1)/(expected+1) of last sign -> next first sign; expected from the two margins of adjacent places"""
    o=Counter();a=Counter();b=Counter()
    for l in lines:
        for u,v in zip(l,l[1:]): o[u[-1],v[0]]+=1;a[u[-1]]+=1;b[v[0]]+=1
    n=sum(a.values()); return {(x,y):(math.log((o[x,y]+1)/(a[x]*b[y]/n+1)),a[x]*b[y]/n) for x in a for y in b}
def outside(text,ref,seed=0):
    """ref = join table of the group's fitting sheets"""
    rng=np.random.default_rng(seed); R={}
    LF=[[re.match(r"f\d+",p["name"])[0] for p in b["pages"]] for b in text]
    Sh=[[[(t,[S(w) for w in l]) for t,l in p["lines"]] for p in b["pages"]] for b in text]
    P=[p for b in Sh for p in b]; L=[l for p in P for _,l in p]; W=[w for l in L for w in l]
    # likeness
    s25=n25=s620=n620=0.; e25=e620=0.; l2=e2=0.; nx=nxn=far=farn=0.; ch=[]; wi=[]
    for bi,b in enumerate(Sh):
        prev=None
        for pi,p in enumerate(b):
            if pi and LF[bi][pi]!=LF[bi][pi-1]: prev=None # only front to back of one leaf is a page turn
            ws=[w for _,l in p for w in l]; V,G=gram(ws); n=len(ws); lid=np.concatenate([[i]*len(l) for i,(_,l) in enumerate(p)])
            if n>=30:
                m=(G.sum()-np.trace(G))/(n*(n-1))
                for d in range(2,21):
                    x=np.diagonal(G,d); q=x.sum()
                    if d<6: s25+=q; e25+=m*len(x)
                    else: s620+=q; e620+=m*len(x)
            i=0; Lv=[]
            for _,l in p:
                k=len(l); g=G[i:i+k,i:i+k]
                if k>=4: l2+=np.diagonal(g,2).sum(); e2+=(k-2)*(g.sum()-np.trace(g))/(k*(k-1))
                Lv.append((V[i:i+k].sum(0),k)); i+=k
            M=np.array([v for v,_ in Lv]); K=np.array([k for _,k in Lv]); D=M@M.T/np.outer(K,K); N=len(K)
            ii,jj=np.triu_indices(N,1); d=jj-ii; w=np.outer(K,K)[ii,jj]
            nx+=(D[ii,jj]*w)[d==1].sum(); nxn+=w[d==1].sum()
            # far lines of this page, weighted so every page counts as in the near set
            if (d>=5).any():
                far+=np.average(D[ii,jj][d>=5],weights=w[d>=5])*w[d==1].sum(); farn+=w[d==1].sum(); ch.append((np.average(D[ii,jj][d==1],weights=w[d==1]),np.average(D[ii,jj][d>=5],weights=w[d>=5]),w[d==1].sum()))
            C=lambda a,z:M[a:z].sum(0)
            wi+= [("in",C(a-4,a),C(a,a+4)) for a in range(4,N-3)]
            if prev is not None and N>=4 and len(prev)>=4: wi.append(("turn",prev[-4:].sum(0),C(0,4)))
            prev=M
        # vectors grow with the sign list; pad later
    R["near2_5"]=100*(s25/e25-1); R["near6_20"]=100*(s620/e620-1); R["two_apart"]=100*(l2/e2-1)
    c=np.array(ch); R["next_line"]=100*(np.average(c[:,0],weights=c[:,2])/np.average(c[:,1],weights=c[:,2])-1)
    D=len(BIG)+1; pad=lambda v:np.pad(v,(0,max(0,D-len(v))))[:D]; A=np.array([pad(x[1]) for x in wi]); B=np.array([pad(x[2]) for x in wi]); k=np.array([x[0]=="turn" for x in wi])
    A/=A.sum(1,keepdims=True); B/=B.sum(1,keepdims=True); mu=(A.mean(0)+B.mean(0))/2; A=A-mu; B=B-mu; cs=(A*B).sum(1)/np.sqrt((A**2).sum(1)*(B**2).sum(1))
    R["page_turn"]=100*(cs[~k].mean()-cs[k].mean()) if k.any() else np.nan
    # vocabulary
    c=Counter(W); N=len(W); pg=defaultdict(list)
    for i,p in enumerate(P):
        for _,l in p:
            for w in l:
                if 2<=c[w]<=5: pg[w].append(i)
    sz=np.array([sum(len(l) for _,l in p) for p in P],float); ex=((sz/sz.sum())**2).sum(); sm=al=0
    for v in pg.values():
        for i in range(len(v)):
            for j in range(i): al+=1; sm+=v[i]==v[j]
    R["rare_page"]=math.log2((sm+.5)/(al*ex+.5))
    hw=[[w for b in Sh[q::2] for p in b for _,l in p for w in l] for q in(0,1)]
    # words of one half of the sheets that the other half does not have, both ways (alternate sheets)
    sets=[set(x) for x in hw]; R["growth"]=100*np.mean([np.mean([w not in sets[1-q] for w in hw[q]]) for q in(0,1)]) if len(Sh)>1 else np.nan
    cum=np.cumsum([v for _,v in c.most_common()]); R["cover_half"]=math.log2(np.searchsorted(cum,N/2)+1)
    signs=[s for s,_ in Counter("".join(W)).most_common(20)]; com={w for w,v in c.items() if v>=5 and len(w)>1}; one=[w for w,v in c.items() if v==1 and len(w)>1]
    R["valid_once"]=100*np.mean([neigh(w,com,signs) for w in one])
    # neighbours
    o=e=0.
    for l in L:
        q=[(w,rest(w)) for w in l]; k=len(q)
        if k<3: continue
        f=lambda a,b:a[0]!=b[0] and a[1]==b[1] and len(a[1])>=2
        o+=sum(f(a,b) for a,b in zip(q,q[1:])); e+=sum(f(q[i],q[j]) for i in range(k) for j in range(i))*2/k
    R["open_changes"]=math.log2((o+1)/(e+1))
    mid=lambda w:w[1:-1]; tm={m for m,_ in Counter(mid(w) for w in W).most_common(25)}; ml=[[mid(w) if mid(w) in tm else "~" for w in l] for l in L]
    f=lambda X:MI([(a,b) for l in X for a,b in zip(l,l[1:])]); R["middles"]=100*(f(ml)-np.mean([f([[l[i] for i in rng.permutation(len(l))] for l in ml]) for _ in range(6)]))
    t=joins(L); ks=[k for k,(v,x) in ref.items() if x>=5]; a=np.array([ref[k][0] for k in ks]); b=np.array([t.get(k,(0,0))[0] for k in ks]); w=np.array([ref[k][1] for k in ks])**.5
    am,bm=np.average(a,weights=w),np.average(b,weights=w); R["join_kind"]=(w*(a-am)*(b-bm)).sum()/math.sqrt((w*(a-am)**2).sum()*(w*(b-bm)**2).sum()+1e-12)
    # line starts: known = seen inside a line on another sheet
    ins=[Counter(w for p in b for t_,l in p if len(l)>2 and not t_ for w in l[1:-1]) for b in Sh]; tot=sum(ins,Counter())
    X=[];Y=[]
    for b,own in zip(Sh,ins):
        kn=lambda w:tot[w]-own[w]>0
        for p in b:
            for t_,l in p:
                if t_ or len(l)<3: continue
                for j,w in enumerate(l[:-1]):
                    if len(w)>2 and not kn(w): (Y if j else X).append((w[0],kn(w[1:])))
    ys=defaultdict(list); [ys[k].append(v) for k,v in Y]; R["drop_in"]=100*np.mean([v for _,v in Y])
    g=[(k,v) for k,v in X if len(ys[k])>=3]; R["drop_first"]=100*(np.mean([v for _,v in g])-np.mean([np.mean(ys[k]) for k,_ in g])) if g else np.nan
    F=[l[0] for p in P for t_,l in p if not t_ and len(l)>2]; I=[w for p in P for t_,l in p if not t_ and len(l)>2 for w in l[1:-1]]
    a=Counter(w[1] for w in F if len(w)>1); I2=[w[1] for w in I if len(w)>1]; b=Counter(I2); n=sum(a.values()); R["second_sign"]=js(a,b)-np.mean([js(Counter(I2[i] for i in rng.integers(len(I2),size=n)),b) for _ in range(6)])
    R["bare_bench"]=100*(np.mean([w[0] in "CS" for w in F])-np.mean([w[0] in "CS" for w in I]))
    tp=[w for p in P for t_,l in p if t_ for w in l[1:]]; r=lambda Z:100*np.mean([any(s in "pfPF" for s in w) for w in Z]); R["top_pf"]=r(tp)-r(I)
    # first signs down the page
    par=[];cur=None
    for p in P:
        cur=None
        for t_,l in p:
            if t_: cur=[]; par.append(cur); continue
            if cur is None: cur=[]; par.append(cur)
            cur.append(l[0])
    fs=lambda w:"Q" if w[:2]=="qo" or w[0]=="q" else "B" if w[0] in "CS" else "G" if w[0] in "ktpfTKPF" else w[0]
    o=e=0.; sw=ns=0; fw=bw=0; good={("o","Q"),("d","Q"),("Q","B")}
    for q in par:
        x=[fs(w) for w in q]; k=len(x)
        if k<2: continue
        o+=sum(a==b for a,b in zip(x,x[1:])); e+=sum(x[i]==x[j] for i in range(k) for j in range(i))*2/k
        for a,b in zip(x,x[1:]):
            if {a,b}<={"o","Q"}: ns+=1; sw+=a!=b
            fw+=(a,b) in good; bw+=(b,a) in good
    R["above"]=math.log2((o+1)/(e+1)); R["o_qo"]=100*(sw+.5)/(ns+1); R["order"]=(fw-bw)/(fw+bw+1)
    x=Counter(m for w in W for m in re.findall(r"(?=([lo][tk]))",w)); R["loop_l"]=math.log2((x["lt"]+.5)*(x["ok"]+.5)/((x["lk"]+.5)*(x["ot"]+.5)))
    return {k:float(R[k]) for k in KEYS}
def reference(text): return joins([[S(w) for w in l] for b in text for p in b["pages"] for _,l in p["lines"]])
def jack(text,ref):
    f=outside(text,ref); n=len(text); o=[outside(text[:i]+text[i+1:],ref) for i in range(n)]
    return f,{k:math.sqrt((n-1)/n*sum((x[k]-np.mean([y[k] for y in o]))**2 for x in o)) for k in KEYS}
