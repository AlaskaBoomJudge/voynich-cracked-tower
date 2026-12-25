import sys; sys.path[:0]=["pixels","ciphers","joinfree"]
from cliff import *
import unicodedata
Q=[p for p in P if meta[p[0]].get("H","") in("2","3")]; NW=sum(len(l[0]) for _,L in Q for l in L)
R0=np.random.default_rng(7)
class Fe(dict):
    def __init__(s,T):
        al=[w for _,L in T for l in L for w in l[0][1:-1]]; c=[Counter(parts(w)[j] for w in al).most_common(20) for j in range(3)]
        s.top=[{k:i for i,(k,_) in enumerate(x)} for x in c]; s.fr=[np.array([v/len(al) for _,v in x]+[1]*(20-len(x))) for x in c]
    def __missing__(s,w):
        v=np.zeros(60)
        for j,p in enumerate(parts(w)):
            i=s.top[j].get(p)
            if i is not None: v[20*j+i]=1
        v=60*v/np.sqrt(np.concatenate(s.fr)); s[w]=v; return v
def cl(T,b=0): return score(chunks(T,c=Fe(T)),b)
# --- common words on all pages
def common(T,k=10):
    G=[Counter(w for l in L for w in l[0]) for _,L in T]; n=np.array([sum(g.values()) for g in G]); big=n>=150; tot=sum(G,Counter()); top=[w for w,_ in tot.most_common(k)]
    M=np.array([[g[w] for w in top] for g in G],float); f=M.sum(0)/n.sum(); E=n[:,None]*f; disp=((M-E)**2/(E*(1-f))).sum(0)/(len(n)-1)
    return (M[big]>0).mean(),np.median(disp),f.sum()
# --- does a common word keep its company from page to page? no-3-way-interaction model, parametric bootstrap
def ipf(O,it=25):
    M=np.ones_like(O); a,b,c=O.sum(0),O.sum(1),O.sum(2)
    for _ in range(it):
        for ax,t in((0,a),(1,b),(2,c)):
            s=M.sum(ax); r=np.divide(t,s,out=np.zeros_like(t),where=s>0); M*=np.expand_dims(r,ax)
    return M
def g2(O,M): m=O>0; return 2*(O[m]*np.log(O[m]/np.maximum(M[m],1e-12))).sum()
def keep(T,kind,B=40,k=30):
    """pages x common word x company. kinds: next = next word (30 commonest or other), prev, start = first sign of next word, place = place in line.
    returns z of page-to-page change, change per use, and strength of the constant rule per use"""
    tot=Counter(w for _,L in T for l in L for w in l[0]); W={w:i for i,(w,_) in enumerate(tot.most_common(k))}; st=Counter(w[0] for w in tot.elements()); S={s:i for i,(s,_) in enumerate(st.most_common(11))}
    t=[]
    for p,(_,L) in enumerate(T):
        for q,*_ in L:
            for i,w in enumerate(q):
                if w not in W: continue
                if kind=="place": 
                    if len(q)>=5: t.append((p,W[w],0 if i==0 else 1 if i==1 else 4 if i==len(q)-1 else 3 if i==len(q)-2 else 2))
                elif kind=="next" and i<len(q)-1: t.append((p,W[w],W.get(q[i+1],k)))
                elif kind=="prev" and i: t.append((p,W[w],W.get(q[i-1],k)))
                elif kind=="start" and i<len(q)-1: t.append((p,W[w],S.get(q[i+1][0],11)))
    t=np.array(t); O=np.zeros(t.max(0)+1); np.add.at(O,tuple(t.T),1.); M=ipf(O); g=g2(O,M); n=len(t); z=[]
    for _ in range(B): o=R0.poisson(M).astype(float); z.append(g2(o,ipf(o)))
    z=np.array(z); wc=O.sum(0); e=wc.sum(1,keepdims=True)*wc.sum(0)/n; df=(np.count_nonzero(wc.sum(1))-1)*(np.count_nonzero(wc.sum(0))-1)
    return (g-z.mean())/z.std(),(g-z.mean())/n,(g2(wc,e)-df)/n
def joins(T):
    """joining rule (last sign x first sign): gain on a page of the table learned on the OTHER pages, bits per join, minus shuffled within page; and share of pages with positive gain"""
    A=sorted({s for _,L in T for l in L for w in l[0] for s in(w[0],w[-1])}); ix={s:i for i,s in enumerate(A)}; K=len(A); C=np.zeros((len(T),K,K)); pr=[]
    for p,(_,L) in enumerate(T):
        q=[(ix[a[-1]],ix[b[0]]) for l in L for a,b in zip(l[0],l[0][1:])]; pr.append(np.array(q)); np.add.at(C[p],tuple(pr[-1].T),1)
    tot=C.sum(0); g=[]; own=[]
    for p,q in enumerate(pr):
        r=tot-C[p]; n=r.sum(); e=r.sum(1,keepdims=True)*r.sum(0)/n; I=np.log2((r+5*e/n*K+.01)/(e+5*e/n*K+.01)); t=I[q[:,0],q[:,1]].mean(); s=np.mean([I[q[:,0],R0.permutation(q[:,1])].mean() for _ in range(20)]); g.append(t-s); own.append(len(q))
    g=np.array(g); own=np.array(own); return (g*own).sum()/own.sum(),(g[own>=100]>0).mean()
# --- real books cut at chapters
D="data/raw/medieval_books/"; norm=lambda s:[x for x in ("".join(c for c in w if c.isalpha()) for w in unicodedata.normalize("NFC",s.lower()).split()) if x]
RX={"latin_herbarium_egerton747":r"^(DE|ITEM DE) [A-Z ,<>\.]+$","italianmed_libro_di_cucina_sec14_frati_casanatense":r"^[XVILC]+\. [A-Z]","latin_macer_floridus":r"^[XVILC]+\. [A-Z]{4,}","italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento":r"^[CG]AP\.? ","castilian_macer_herbolario_ms":r"^/? ?[Cc]apitulo","latin_trotula":r"^<(De|Ad|Contra|Si) ","castilian_lapidario_alfonso_x":r"(?i)^de la piedra|^dela piedra","castilian_lilio_medicina_gordonio":r"(?i)^¶? ?capitulo|^¶? ?capi\.","castilian_sevillana_medicina":r"(?i)^¶? ?capitulo"}
def book(f):
    w=[];st=[]
    for l in open(D+f+".txt",encoding="utf8",errors="replace"):
        if re.search(RX[f],l.strip()): st.append(len(w))
        w+=norm(l)
    return w,st
def pour2(T,w,st=None,at=0):
    """pages filled in turn; with st, each page begins at the next chapter start"""
    o=[];i=at;n=len(w); st=np.array(st) if st is not None else None
    for nm,L in T:
        if st is not None: j=np.searchsorted(st,i%n); i=st[j] if j<len(st) else st[0]
        q=[]
        for l in L: q.append(([w[(i+j)%n] for j in range(len(l[0]))],)+l[1:]); i+=len(l[0])
        o.append((nm,q))
    return o
def pour1(T,w,st,at=0):
    """one subject per page: each page gets the next chapter that is long enough; if none, the longest left"""
    st=list(st)+[len(w)]; ch=[(a,b-a) for a,b in zip(st,st[1:]) if b-a>30]; ch=ch[at%len(ch):]+ch[:at%len(ch)]; o=[]
    for nm,L in T:
        N=sum(len(l[0]) for l in L); c=next((x for x in ch if x[1]>=.8*N),max(ch,key=lambda x:x[1])); ch.remove(c); i=c[0]; q=[]
        for l in L: q.append(([w[(i+j)%len(w)] for j in range(len(l[0]))],)+l[1:]); i+=len(l[0])
        o.append((nm,q))
    return o
def row(n,Ts,full=True):
    r=np.array([cl(T) for T in Ts]); c=np.mean([common(T) for T in Ts],0); j=np.mean([joins(T) for T in Ts[:3]],0)
    s=f"{n:42s} S {1000*np.median(r[:,0]):5.0f} | cliff {np.median(r[:,2]):5.2f} [{r[:,2].min():5.2f},{r[:,2].max():5.2f}] fade {np.median(r[:,3]):5.2f} [{r[:,3].min():5.2f},{r[:,3].max():5.2f}] | top10 on page {c[0]:.2f} uneven {c[1]:4.1f} share {c[2]:.2f} | join {j[0]:.3f} pages {j[1]:.2f}"
    if full:
        for k in("next","prev","start","place"): x=np.mean([keep(T,k) for T in Ts[:3]],0); s+=f" | {k} z {x[0]:4.1f} chg {x[1]:.3f} rule {x[2]:.3f}"
    print(s,flush=True)
