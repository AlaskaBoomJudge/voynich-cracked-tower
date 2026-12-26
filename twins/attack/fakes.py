"""Different signs by construction: what do they score? (1) contest fakes (2) letter chains learned from Latin (3) slot texts with independent choices (4) a stiff code that carries real Latin (5) Naibbe, whose key is known"""
from own import *
from lib import text,score,Uses
from multiprocessing import Pool
D="battle/texts/";E="battle/round2/texts/"
def book(stem,d): return [p[:1]+(q+p[1],)+p[2:] for q in("A1","A2","B1","B2") for p in eva(f"{d}{stem}.{q}.txt",0)]
def pour2(ws):
    it=iter(ws); out=[]
    for p in text("ZL"): out.append(p[:5]+([([next(it) for _ in l],t,e) for l,t,e in p[5]],))
    return out
def chain(src,order,seed):
    r=np.random.default_rng(seed); N=defaultdict(Counter)
    for p in text(src):
        for l,_,_ in p[5]:
            for w in l:
                h="^"*order
                for c in w+"$": N[h][c]+=1; h=(h+c)[-order:]
    Q={h:(list(c),np.cumsum(list(c.values()))/sum(c.values())) for h,c in N.items()}
    def word():
        while 1:
            h="^"*order;s=""
            while 1:
                a,q=Q[h]; c=a[int(np.searchsorted(q,r.random(),side="right"))]
                if c=="$": break
                s+=c; h=(h+c)[-order:]
            if 0<len(s)<16: return s
    return pour2(word() for _ in range(40000))
def slots(seed,lean):
    """every slot picks one of several DIFFERENT letters. lean: later slots depend on the choice before"""
    r=np.random.default_rng(seed); S=[["","qo","o","y"],["t","k","p","f"],["C","S","e",""],["e","ee","a","o"],["d","l","r","n"],["y","m",""]]
    P=[r.dirichlet([3]*len(s)) for s in S]; M=[None]+[np.array([r.dirichlet(P[i]*25/lean) for _ in S[i-1]]) if lean else None for i in range(1,6)]
    def word():
        o="";k=0
        for i,s in enumerate(S): k=r.choice(len(s),p=P[i] if i==0 or not lean else M[i][k]); o+=s[k]
        return o
    return pour2(word() for _ in range(40000))
def code(seed,homo):
    """two Latin letters -> one stiff word: number written with 'digits' in 4 slots; t/k and ch/sh are different digits. homo: that many spare words per pair"""
    r=np.random.default_rng(seed); s="".join(w for p in text("bacon") for l,_,_ in p[5] for w in l); A=[c for c,_ in Counter(s).most_common(23)]; s=[A.index(c) for c in s if c in A]
    S=[["","o","qo","y"],["t","k","p",""],["C","S","ee","e"],["","o","a"],["dy","y","l","r","m","iin","ly","ry"]]; n=int(np.prod([len(x) for x in S])); perm=r.permutation(n); H=n//529 if homo else 1
    def word(z):
        o=[]
        for x in S[::-1]: o.append(x[z%len(x)]); z//=len(x)
        return "".join(o[::-1])
    b=[(s[i]*23+s[i+1]) for i in range(0,len(s)-1,2)]; return pour2(word(perm[x+529*int(r.integers(H))]) for x in b)
def digits(seed):
    r=np.random.default_rng(seed); return pour2("".join(map(str,r.integers(0,10,r.integers(3,8)))) for _ in range(40000))
MK={"chain1 of Latin":lambda:chain("latin",1,1),"chain2 of Latin":lambda:chain("latin",2,1),"chain3 of Latin":lambda:chain("latin",3,1),"slots, free":lambda:slots(1,0),"slots, leaning":lambda:slots(2,1.),"slots, leaning hard":lambda:slots(3,6.),"code of Latin":lambda:code(1,0),"random numbers":lambda:digits(1),"Naibbe":lambda:text("naibbe"),"selfcopy":lambda:text("selfcopy_1")}
CF=[("letter_chain",D),("big_wheel",D),("echo_wheel",D),("markelov",D),("self_citation_text",D),("naibbe_cipher_text",D),("shuffled_words",D),("jackdaw",E),("e3_published",E),("skribe_as_published",E),("skribe_slots_off",E),("syllable_as_published",E)]
for a,d in CF: MK["contest "+a]=(lambda a=a,d=d:book(a,d))
VP=PAIRS[:5]
PR={"chain1 of Latin":["ei","ao","mn","bp","tc","rs"],"slots, free":["tk","pf","CS","lr","dn","tC"],"slots, leaning":["tk","pf","CS","lr","dn"],"code of Latin":["tk","CS","tp","lr"],"random numbers":["12","37"]}
PR["chain2 of Latin"]=PR["chain3 of Latin"]=PR["chain1 of Latin"]; PR["slots, leaning hard"]=PR["slots, leaning"]
def go(k):
    T=MK[k](); o=[]
    for q in PR.get(k,[a+b for a,b in VP]+["dk","ao","rs","dl"]):
        c=Counter(x for p in T for l in p[5] for w in l[0] for x in w); a,b=q
        if min(c[a],c[b])<60: o.append(nm(a,b)+" too few"); continue
        r=S0(U(T,a,b)); z=score(Uses(T,a,b)); n=z["n1"]/(z["n0"]+z["n1"]); H=-(n*np.log2(n)+(1-n)*np.log2(1-n)); lf=100*z["open"]*(1-z["S"]/100)/H
        o.append(f"{nm(a,b):8s} {sh(r)}  | their score S {z['S']:5.1f} left {lf:3.0f} R {z['R']:.2f}")
    W=Counter(w for p in T for l in p[5] for w in l[0]); return k,sum(W.values()),len(W),o
if __name__=="__main__":
    M=defaultdict(set)
    for r in csv.DictReader(open("data/raw/rt2026/data__controls__naibbe__greshko_naibbe_tables.csv",encoding="utf-8-sig")):
        st,tb,l=r["code"].split("_"); M[st,join(r["glyphs"])].add(l)
    for a,b in(("C","S"),("k","t"),("l","r")):
        q=[(x[1],M[x],M[x[0],x[1].replace(a,b)]) for x in M if a in x[1] and (x[0],x[1].replace(a,b)) in M]; print("Naibbe key: swapping",nm(a,b),"gives another glyph group in",len(q),"cases; plain letter changes in",sum(not(u&v) for _,u,v in q),q[:3])
    with Pool(3) as p:
        for k,n,d,o in p.imap(go,list(MK)): print("\n"+k,n,"words",d,"different"); [print("   ",x) for x in o]; sys.stdout.flush()
