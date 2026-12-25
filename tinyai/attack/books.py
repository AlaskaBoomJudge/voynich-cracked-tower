"""Two real manuscripts with their line breaks: is a rare token that cuts into two common ones more usual at line ends? Same rule for the Voynich."""
import glob,html; from read3 import *; rng=np.random.default_rng(0)
def alto(g):
    o=[]
    for p in sorted(glob.glob(g)):
        for i,x in enumerate(re.findall(r'<String[^>]*CONTENT="([^"]*)"',open(p,encoding="utf8").read())):
            w=[y for y in re.split(r"[\s.·,¶:;/]+",html.unescape(x)) if y]
            if len(w)>=4: o.append((p,w))
    return o
S={"Voynich ZL":[(n,[x for x,_ in w]) for n,l,w in load("ZL") if len(w)>=4],"Salamanca 2709 (Castilian)":alto("data/raw/scribal/salamanca2709/*[0-9].xml"),"BnF fr.412 (French)":alto("data/raw/scribal/bnf_fr412/*.xml")}
for k,X in S.items():
    kn=Counter(x for _,w in X for x in w[1:-1]); 
    def cut(w): return kn[w]<2 and any(kn[w[:i]]>=10 and kn[w[i:]]>=10 for i in range(1,len(w)))
    def rate(Y):
        A=defaultdict(lambda:[0,0]);M=defaultdict(lambda:[0,0])
        for _,w in Y:
            for q,x in enumerate(w):
                if q==0 or q==len(w)-2: continue
                t=(A if q==len(w)-1 else M)[min(len(x),10)]; t[0]+=cut(x); t[1]+=1
        s=sum(v[0] for v in A.values()); e=sum(v[1]*M[l][0]/M[l][1] for l,v in A.items() if M[l][1]); return s,e
    s,e=rate(X); P_=sorted({p for p,_ in X}); by=defaultdict(list)
    for x in X: by[x[0]].append(x)
    b=[]
    for _ in range(100): a,c=rate([y for p in rng.choice(P_,len(P_)) for y in by[p]]); b.append(a/max(c,.1))
    print(k,"lines",len(X),"last words that cut in two",s,"expected",round(e,1),"ratio",round(s/max(e,.1),2),np.percentile(b,[2.5,97.5]).round(1)," examples",[un(w[-1]) if "Voy" in k else w[-1] for _,w in X if cut(w[-1])][:12])
