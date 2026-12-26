import json,re,random,sys
from collections import Counter,defaultdict
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parent.parent
# a book = list of pages: (style, sheet, page, [ (words, top) ... ])
def enc(w):
    w=re.sub(r"@\d+;","?",w).replace("{","").replace("}","").replace("'","?")
    for a,b in (("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): w=w.replace(a,b)
    return w
def voynich():
    d=json.load(open(ROOT/"tinyai/zl.json",encoding="utf8")); m=d["meta"]
    return [(m[p]["L"],m[p]["L"]+m[p]["Q"]+m[p].get("B","-"),p,[(l[0],l[1]) for l in L]) for p,L in d["PG"] if m[p].get("L")]
def battle(files,k=0):
    """files: list of (path, style); takes text number k of each"""
    out=[]
    for f,st in files:
        t=-1;sh=None
        for r in open(f,encoding="utf8"):
            r=r.rstrip("\n")
            if r.startswith("@text"): t+=1;continue
            if t<k or not r or r[0]=="#": continue
            if t>k: break
            if r.startswith("@sheet"): sh=st+r[7:];continue
            if r.startswith("@page"): out.append((st,sh,r[6:],[]));continue
            w=[enc(x) for x in r[2:].replace("."," ").split()]
            if w: out[-1][3].append((w,r[0]=="P"))
    return out
def layout(words,seed=0):
    """pour a word list into the Voynich layout"""
    it=iter(words);out=[]
    for st,sh,p,L in voynich():
        o=[]
        for l,top in L:
            w=[x for _,x in zip(l,it)]
            if w:o.append((w,top))
        if o: out.append((st,sh,p,o))
    return out
def neighbors(V):
    D=defaultdict(list)
    for i,w in enumerate(V):
        for j in range(len(w)): D[(0,j,w[:j]+w[j+1:])].append(i)
    S=defaultdict(set);ix={w:i for i,w in enumerate(V)}
    for (_,j,_r),g in D.items():
        if len(g)>1:
            for a in g: S[a].update(g)
    for i,w in enumerate(V):
        for j in range(len(w)):
            k=ix.get(w[:j]+w[j+1:])
            if k is not None: S[i].add(k);S[k].add(i)
    for a in S:S[a].discard(a)
    return S
def change(a,b):
    """directed one-sign change a -> b"""
    if len(a)==len(b):
        i=next(i for i in range(len(a)) if a[i]!=b[i]); pl="front" if i==0 else "end" if i==len(a)-1 else "inside"; return f"{a[i]}>{b[i]} {pl}"
    if len(a)>len(b):
        return "-"+change(b,a)[1:]
    i=next((i for i in range(len(a)) if a[i]!=b[i]),len(a)); pl="front" if i==0 else "end" if i==len(a) else "inside"; return f"+{b[i]} {pl}"
CL=("same","next","2-5","6+")
class Test:
    def __init__(s,book,minlen=3,drop=(),styles=None,once=False,kinds=False):
        cs=Counter();ct=Counter()
        for st,sh,p,L in book:
            for l,_ in L:
                for w in l: cs[sh,w]+=1;ct[st,w]+=1
        V=sorted({w for _,_,_,L in book for l,_ in L for w in l if "?" not in w and len(w)>=minlen and w not in drop}); ix={w:i for i,w in enumerate(V)};N=neighbors(V)
        sheets={};ln=[];co=[];grp={};G=[];A=[];B=[];SH=[];S=[];W=[];ST=[]
        for pi,(st,sh,p,L) in enumerate(book):
            if styles and st not in styles: continue
            k=sheets.setdefault(sh,len(sheets));by=defaultdict(list)
            for li,(l,top) in enumerate(L):
                if top: continue
                n=len(l)
                for c in range(1,n-1):
                    w=l[c];t=len(ln);ln.append(li);co.append(c);G.append(grp.setdefault((pi,min(4,int(5*c/(n-1)))),len(grp)))
                    if w in ix:
                        i=ix[w]
                        for j in N.get(i,()):
                            for u in by.get(j,()): A.append(u);B.append(t);SH.append(k);d=(ct[st,V[j]]-cs[sh,V[j]],ct[st,w]-cs[sh,w]);S.append(d);W.append((V[j],w))
                        by[i].append(t)
        s.ln=np.array(ln);s.co=np.array(co);s.G=np.array(G);s.A=np.array(A,int);s.B=np.array(B,int);s.SH=np.array(SH,int);s.nsh=len(sheets);s.sheets=list(sheets);f=np.array(S,float).reshape(-1,2)
        s.sg=np.sign(f[:,0]-f[:,1]) # +1: B is the rarer
        s.strong=np.abs(np.log((f[:,0]+.5)/(f[:,1]+.5)))>=np.log(4)-1e-9
        s.f=f;s.W=W
        s.wt=np.ones(len(A))
        if once:
            c=Counter((k,min(w),max(w)) for k,w in zip(SH,W)); s.wt=np.array([1/c[k,min(w),max(w)] for k,w in zip(SH,W)])
        s.order=np.argsort(s.G,kind="stable")
        if kinds:
            lab=[];s.kn={}
            for a,b in W:
                x,y=change(a,b),change(b,a)
                key,sg=(x,1) if ((x[0]=="+") or (x[0]!="-" and x[0]<x[2])) else (y,-1)
                lab.append((s.kn.setdefault(key,len(s.kn)),sg))
            s.kl=np.array([a for a,_ in lab]);s.ks=np.array([b for _,b in lab])
    def place(s,rng=None):
        if rng is None: ln,co=s.ln,s.co
        else:
            r=np.lexsort((rng.random(len(s.G)),s.G)); q=np.empty(len(s.G),int); q[s.order]=r; ln,co=s.ln[q],s.co[q]
        d=ln[s.B]-ln[s.A]; o=np.where(d!=0,np.sign(d),np.sign(co[s.B]-co[s.A])); return np.abs(d),o
    def tab(s,rng=None):
        """per sheet: signed sums and counts, [class or main or strong main]"""
        d,o=s.place(rng);c=np.digitize(d,[1,2,6]);v=s.sg*o*s.wt;nz=(s.sg!=0)*s.wt
        R=np.zeros((2,8,s.nsh))
        for k in range(4):
            for q,m in ((k,c==k),(k+4,(c==k)&s.strong)):
                R[0,q]=np.bincount(s.SH[m],v[m],s.nsh);R[1,q]=np.bincount(s.SH[m],nz[m],s.nsh)
        return R
    def run(s,n=200,seed=1,boot=2000):
        rng=np.random.default_rng(seed);f=lambda R:np.concatenate([R,R[:,0:3].sum(1,keepdims=True),R[:,4:7].sum(1,keepdims=True)],1)
        r=f(s.tab());Z=np.array([f(s.tab(rng)) for _ in range(n)]);z=Z.mean(0)
        ex=lambda r,z:(r[0]/np.maximum(r[1],1e-9)-z[0]/np.maximum(z[1],1e-9))/2
        e=ex(r.sum(2),z.sum(2));M=rng.multinomial(s.nsh,np.ones(s.nsh)/s.nsh,boot).T
        b=ex(r@M,z@M) # q x boot
        nul=np.array([ex(x.sum(1),z.sum(2)) for x in Z.transpose(0,1,2,3).reshape(n,2,10,s.nsh).swapaxes(0,0)]) if False else np.array([ex(x.sum(2),z.sum(2)) for x in Z])
        names=list(CL)+["strong "+c for c in CL]+["MAIN","STRONG"];o={}
        for i,k in enumerate(names):
            se=b[i].std();o[k]=dict(n=float(r[1,i].sum()),share=float(.5+r[0,i].sum()/2/max(r[1,i].sum(),1e-9)),chance=float(.5+z[0,i].sum()/2/max(z[1,i].sum(),1e-9)),ex=float(e[i]),se=float(se),z=float(e[i]/max(se,1e-9)),lo=float(np.quantile(b[i],.025)),hi=float(np.quantile(b[i],.975)),shuf_sd=float(nul[:,i].std()))
        return o
def line(o,ks=("MAIN","STRONG","same","next","2-5","6+")):
    return " | ".join(f"{k} n{o[k]['n']:.0f} {100*o[k]['share']:.1f} vs {100*o[k]['chance']:.1f} ex{100*o[k]['ex']:+.1f}±{100*o[k]['se']:.1f} z{o[k]['z']:+.1f}" for k in ks)
