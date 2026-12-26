"""All rival stories, priced alike. Usage: rivals.py ZL|IT|LAT|PSEUDO|SKRIBE [part]"""
import sys; sys.path.insert(0,"reduced/attack")
from ptlib import *
from scipy.stats import rankdata
NH=10
def signs(W): c=Counter(x for l in W.L for w in l for x in w); return [x for x,n in c.most_common(20) if n>=100 and x!="?"]
def cands(W,V=True):
    s=signs(W); pr=Counter(w[i:i+2] for l in W.L for w in l for i in range(len(w)-1))
    if V: B=["","<~","<"]+s+["~"]+[x+"~" for x in s if x not in "CS"]+["ke","te","kee","tee","lk","lt","ok","ot","oke","ote","qok","de","le","ko","to","ka","ta","ky","ty","ey","l~"]; A=["","<"]+s+["ke","te","kee","tee","lk","lt","ok","ot","kC","tC","ko","to","qok","ld","od","ol"]
    else: B=[""]+s+["~"]+[x+"~" for x in s]+[x for x,_ in pr.most_common(40)]; A=[""]+s+[x for x,_ in pr.most_common(30)]
    return list(dict.fromkeys(B)),list(dict.fromkeys(A))
nm=lambda z,p:("whole front p/op/qop added" if z=="<~" or p=="A" else "front and ch both added") if z[:1]=="<" else ("nothing (p, ch both added)" if p=="B" else "nothing (p added)") if z=="" else ("p added before ch" if z=="~" else sh(z.replace("~","C"))+(" [p+ch]" if p=="B" else ""))
def rate_shape(W,z,part):
    n,s,C=W.rates(z,part,np.ones(len(W.P))); a=defaultdict(lambda:[0,0])
    for x,y,c in zip(n,s,C): a[c[0]][0]+=x; a[c[0]][1]+=y
    return " ".join(f"{k}:{v[0]:.0f}/{v[1]:.0f}" for k,v in a.items())
def table(W,name,V=True,top=9,must=(),quiet=False,splits=60):
    Bc,Ac=cands(W,V); out={}; I=np.ones(len(W.P),bool); rg=np.random.default_rng(7); H=[]
    for _ in range(splits): h=np.isin(W.psheet,rg.permutation(len(W.sheets))[:len(W.sheets)//2]); H.append(h)
    for part,cs in(("B",Bc),("A",Ac)):
        L={};S={};X={}
        for z in cs:
            L[z]=W.look(z,part); X[z]=W.look(z,part,strict=True); a=np.zeros((len(W.P),2)); 
            for h in H[:NH]: a+=W.short([(z,part,1)],h,~h)+W.short([(z,part,1)],~h,h)
            S[z]=a/NH
        n=L[cs[0]].sum(0)[0]; avg=lambda T:{z:T[z].sum(0)[1]/n for z in cs}; l=avg(L); x=avg(X); s_={z:S[z].sum(0)[1] for z in cs}; tot={z:l[z]*n+s_[z] for z in cs}
        win=Counter();jd=[]
        for h in H:
            z=max(cs,key=lambda z:L[z][h,1].sum()+S[z][h,1].sum()); win[z]+=1
        bz=max(cs,key=lambda z:tot[z]); order=sorted(cs,key=lambda z:-tot[z]); out[part]=dict(n=n,l=l,x=x,s=s_,tot=tot,win=win,order=order)
        if quiet: continue
        print(f"\n== {name}: p "+("before ch/sh" if part=="B" else "before anything else")+f", {n:.0f} words, {len(cs)} stories. look (one rate per setting | one rate for all), bits a p word; shortfall, bits in all [95% by sheets]; behind the best in total, bits [95%]; sites offered on first lines")
        for z in order[:top]+[m for m in must[part] if m in cs and m not in order[:top]]:
            b=W.boot(S[z]); d=W.boot(L[bz]+S[bz]-L[z]-S[z])[:,1]; nn,sup,C=W.rates(z,part,I)
            over=np.maximum(nn-sup,0).sum()
            print(f"  {nm(z,part):28s} rank {order.index(z)+1:2d}  look {l[z]:6.2f} | {x[z]:6.2f}  shortfall {s_[z]:+7.1f} [{np.quantile(b[:,1],.025):+.0f},{np.quantile(b[:,1],.975):+.0f}]  behind {tot[bz]-tot[z]:5.0f} [{np.quantile(d,.025):+.0f},{np.quantile(d,.975):+.0f}]  sites {sup.sum():6.0f}, p words with no plain word left to come from {over:.0f}  chosen on {win[z]}/{len(H)} halves",flush=True)
        print("     best three by shortfall:"," ".join(f"{nm(z,part)} {s_[z]:+.0f}" for z in sorted(cs,key=lambda z:-s_[z])[:3]),"| by look:"," ".join(f"{nm(z,part)} {l[z]:.2f}" for z in sorted(cs,key=lambda z:-l[z])[:3]),"| by strict look:"," ".join(f"{nm(z,part)} {x[z]:.2f}" for z in sorted(cs,key=lambda z:-x[z])[:4]))
    return out
MUST=dict(B=["ke","kee","k","k~","t~","te","t","~","<~","","K","T"],A=["k","t","","<","ke","l"])
def skribe(which,texts):
    P=[]
    for f in("A1","A2","B1","B2"):
        cur=None;t=None;sheet=None
        for l in open(f"battle/round2/texts/{which}.{f}.txt",encoding="utf8"):
            q=l.split()
            if not q or q[0]=="#": continue
            if q[0]=="@text": t=int(q[1])
            elif q[0]=="@sheet": sheet=q[1]
            elif q[0]=="@page":
                cur=dict(id=q[1]+f,s=sheet,H=f[0],Lg=f[0],st=f[0],T=[],L=[],T0=[],F0=[],lines=[])
                if t in texts: P.append(cur)
            elif q[0] in "PL":
                w=[U.join(x).translate(FOLD) for x in q[1:]]; cur["T" if q[0]=="P" else "L"].extend(w[1:-1]); cur["lines"].append((q[0]=="P",w))
    return [g for g in P if len(g["L"])>=15 and g["T"]]
def pseudo(P,rg):
    """stand-in first lines: a random lower line of the page for each paragraph, p words of it left out; true first lines dropped"""
    o=[]
    for g in P:
        n=sum(t for t,_ in g["lines"]); low=[w for t,w in g["lines"] if not t]
        if len(low)<n+3: continue
        k=set(rg.choice(len(low),n,replace=False).tolist()); f=lambda Q:[x for w in Q for x in w[1:-1] if "?" not in x and not set(x)&set("98")]
        h=dict(g,T=f([w for i,w in enumerate(low) if i in k]),L=f([w for i,w in enumerate(low) if i not in k]))
        if h["T"] and len(h["L"])>=15: o.append(h)
    return o
def plantV(P,case,rg):
    """Voynich plants at the book's own amounts: about 10.5% of first-line words p+ch, 5% p+other"""
    N=sum(len(g["T"]) for g in P); SRC=dict(pair_k=("ke","k"),pair_kee=("kee","k"),pair_t=("te","t"),plain_k=("kC","k"),plain_t=("tC","t"),mark=("C",""),drop=("k","k"),same=("",""))[case]; o=[dict(g,T=list(g["T"])) for g in P]
    for part,z,want in(("B",SRC[0],.105*N),("A",SRC[1],.05*N)):
        S=[]
        for gi,g in enumerate(o):
            for wi,w in enumerate(g["T"]):
                if "9" in w: continue
                for i in range(len(w)+1-max(len(z),1)):
                    if w.startswith(z,i) and (part=="B" or w[i+len(z):i+len(z)+1] not in("C","S","")): 
                        if z=="" and i>1: continue
                        S.append((gi,wi,i))
        rg.shuffle(S); done=set()
        for gi,wi,i in S:
            if len(done)>=want: break
            if (gi,wi) in done: continue
            w=o[gi]["T"][wi]
            if "9" in w: continue
            o[gi]["T"][wi]=w[:i]+"9"+("C" if part=="B" else "")+w[i+len(z):]; done.add((gi,wi))
    return o
if __name__=="__main__":
    k=sys.argv[1]
    if k in("ZL","IT"):
        P=pages(k); W=World(P); table(W,k,must=MUST); 
        print("\nrates by what stands before (p words / places offered). A plain dressed letter should have about one rate:")
        for z,p in(("ke","B"),("k","B"),("k~","B"),("te","B"),("~","B"),("k","A"),("t","A")): print("  ",nm(z,p),rate_shape(W,z,p))
        for st in("1A","2B","3B"):
            Q=[g for g in P if g["st"]==st]; table(World(Q),f"{k} scribe+style {st}",must=dict(B=["ke","kee","k","~","k~","t~"],A=["k","t",""]),top=4,splits=20)
    if k=="LAT":
        P=latin(); rg=np.random.default_rng(3)
        for case,a in(("letter",dict(letter="t",rate=.45)),("pair",dict(letter="t",neigh=("e","r"),rate=.45)),("mark",dict(rate2=.16))):
            Q=plant(P,case,rg,**a); W=World(Q,comp="r"); table(W,"LATIN planted "+case+{"letter":": t -> p","pair":": te -> pr, other t -> p","mark":": p added in front"}[case],V=False,must=dict(B=["te","t~","~",""],A=["t","","c"]),top=4,splits=20)
    if k=="PSEUDO":
        NH=2
        P=pages("ZL"); print("Voynich plants in stand-in first lines. True story first; how often each story wins, 5 draws"); 
        for case in("pair_k","pair_kee","pair_t","drop","plain_k","mark","same"):
            r=[]
            for s in range(5):
                rg=np.random.default_rng(100+s); Q=plantV(pseudo(P,rg),case,rg); W=World(Q,seed=s,ns=6000); t=table(W,"",quiet=True,splits=10); r.append(t)
            tz=dict(pair_k=("ke","k"),pair_kee=("kee","k"),pair_t=("te","t"),plain_k=("k~","k"),mark=("~",""),drop=("k","k"),same=("",""))[case]
            for part,z in zip("BA",tz):
                print(f"  {case:9s} {'p+ch' if part=='B' else 'p+other':8s} true '{nm(z,part)}': n {np.mean([t[part]['n'] for t in r]):.0f} | wins:",dict(Counter(nm(t[part]['order'][0],part) for t in r)),"| best by shortfall:",dict(Counter(nm(max(t[part]['s'],key=t[part]['s'].get),part) for t in r)),"| shortfall of the truth"," ".join(f"{t[part]['s'][z]:+.0f}" for t in r),"| look of the truth"," ".join(f"{t[part]['l'][z]:.1f}" for t in r),"| best rival behind"," ".join(f"{t[part]['tot'][z]-max(v for q,v in t[part]['tot'].items() if q!=z):+.0f}" for t in r),flush=True)
    if k=="OPEN":
        for src in("ZL","IT"):
            for base in("L","F0"):
                P=[dict(g,T=g["T0"],L=g[base]) for g in pages(src)]; P=[g for g in P if g["L"] and g["T"]]; W=World(P); print(src,"PARAGRAPH OPENERS against",{"L":"words inside lower lines","F0":"first words of lower lines"}[base],"openers",W.nT.sum(),"p words",sum(map(len,W.p))); table(W,src+" openers",must=dict(B=["ke","k~","t~","~"],A=["k","t",""]),top=3,splits=20)
    if k=="SKRIBE":
        for w in("skribe_as_published","skribe_refitted"):
            P=skribe(w,(0,)); W=World(P); print(w,"first-line words",W.nT.sum(),"p words",sum(map(len,W.p))); table(W,w,must=MUST,top=3,splits=20)
