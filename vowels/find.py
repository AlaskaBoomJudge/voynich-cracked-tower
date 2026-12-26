import json,re,zipfile,glob,unicodedata,numpy as np,random,sys
from collections import Counter,defaultdict
M="data/raw/medieval_books/"; N=8000
def norm(p):
    t=unicodedata.normalize("NFD",open(p,encoding="utf8",errors="ignore").read().lower()); t="".join(c for c in t if not unicodedata.combining(c)); w=re.findall(r"[a-z]+",t); a=max(0,len(w)//2-N//2); return w[a:a+N]
tr=lambda w:[c for c in re.findall(r"ckh|cth|cph|cfh|ch|sh|[a-z]",w)]
vf=lambda p:[tr(w) for l in open(p,encoding="utf8",errors="ignore") if not l.startswith(("#","@")) for w in re.findall(r"[a-z]+",re.sub(r"^[PL] ","",l))][:N]
def suk(W,L):
    I={c:i for i,c in enumerate(L)}; M_=np.zeros((len(L),)*2)
    for w in W:
        for a,b in zip(w,w[1:]):
            if a!=b and a in I and b in I: M_[I[a],I[b]]+=1; M_[I[b],I[a]]+=1
    s=M_.sum(1); v=[]
    while len(v)<len(L):
        x=s.copy(); x[v]=-1e18; i=int(x.argmax())
        if x[i]<=0: break
        v.append(i); s=s-2*M_[:,i]
    return [L[i] for i in v]
def score(W,vow=None):
    W=[list(w) for w in W if len(w)>1]; C=Counter(c for w in W for c in w); tot=sum(C.values()); L=[c for c,n in C.most_common() if n>=tot*.002]; A,B=W[::2],W[1::2]; V=suk(A,L); S=set(V); r=random.Random(1)
    x=lambda Q:np.mean([(a in S)!=(b in S) for w in Q for a,b in zip(w,w[1:])]); real=x(B); sh=np.mean([x([r.sample(w,len(w)) for w in B]) for _ in range(3)])
    l=defaultdict(Counter); q=defaultdict(Counter)
    for w in B:
        z=["^"]+w+["$"]
        for a,b in zip(z,z[1:]): q[a][b]+=1; l[b][a]+=1
    K=L+["^","$"]; X=np.array([np.r_[[np.sqrt(l[c][k]/max(1,sum(l[c].values()))) for k in K],[np.sqrt(q[c][k]/max(1,sum(q[c].values()))) for k in K]] for c in L]); X-=X.mean(0); X/=np.linalg.norm(X,axis=1,keepdims=True)+1e-9; T=X@X.T; i=[k for k,c in enumerate(L) if c in S]; o=[k for k in range(len(L)) if k not in i]
    a=[T[m,n] for m in i for n in i if m<n]; b=[T[m,n] for m in i for n in o]; bun=np.mean([p>u for p in a for u in b]) if a and b else float("nan")
    return dict(group=[c for c in V][:9],n=len(L),share=sum(C[c] for c in V)/tot,alt=(real/sh-1),bunch=bun)
lat=norm(M+"latin_herbarium_egerton747.txt"); rng=random.Random(5); al=sorted(set("".join(lat)))
def homo(W):
    m={c:[c+str(k) for k in range(1+(f>.03)+(f>.07))] for c in al for f in[sum(w.count(c) for w in W)/sum(map(len,W))]}; return [[rng.choice(m[c]) for c in w] for w in W]
def vig(W,k=5):
    key=[rng.randrange(len(al)) for _ in range(k)]; o=[];i=0
    for w in W:
        u=[]
        for c in w: u.append(al[(al.index(c)+key[i%k])%len(al)]); i+=1
        o.append(u)
    return o
def grid(W): # each letter = one of 5 row signs + one of 5 column signs
    p=al[:]; rng.shuffle(p); return [[x for c in w for x in("R%d"%(p.index(c)//5),"K%d"%(p.index(c)%5))] for w in W]
def pairs(W): # each letter = two signs drawn once from one pool of 14
    c2=rng.sample([a+b for a in "abcdefghijklmn" for b in "abcdefghijklmn"],len(al)); m=dict(zip(al,c2)); return [[x for c in w for x in m[c]] for w in W]
def slots(seed,ty): # invented words: 5 places, own signs, never saw the Voynich
    r=random.Random(seed); sg=[f"s{i}" for i in range(20)]; pl=[r.sample(sg,k) for k in((4,6,3,5,4) if ty else(5,)*5)]; pr=[r.choice((.4,.6,.8,.95)) for _ in pl]; o=[]
    while len(o)<N:
        w=[p[min(int(r.expovariate(.8)),len(p)-1)] for p,q in zip(pl,pr) if r.random()<q]
        if len(w)>1: o.append(w)
    return o
z=zipfile.ZipFile("data/raw/gibberish2022/gibberish_transcriptions.zip"); hum=[w for n in z.namelist() if n.endswith(".txt") and "MACOSX" not in n for w in re.findall(r"[a-z]+",z.read(n).decode("utf8","ignore").lower())]
j=json.load(open("tinyai/zl.json",encoding="utf8")); vo=lambda f:[["".join({"C":"ch","S":"sh","T":"cth","K":"ckh","P":"cph","F":"cfh"}.get(c,c)) for c in w if c!="?"] for n,L in j["PG"] if f(j["meta"][n]) for l,_,_ in L for w in l]
R="data/raw/rt2026/"
T=[("LANGUAGES",None),("Latin herbal",lat),("Latin, Macer (verse)",norm(M+"latin_macer_floridus.txt")),("Italian cookbook",norm(M+"italianmed_libro_di_cucina_sec14_frati_casanatense.txt")),("Castilian herbal",norm(M+"castilian_macer_herbolario_ms.txt")),("German",norm(R+"lm_german.txt")),
("LATIN IN CIPHER",None),("two or three signs per letter",homo(lat)),("changing key of 5",vig(lat)),("letters shuffled in the word",[rng.sample(w,len(w)) for w in lat]),("letters in ABC order",[sorted(w) for w in lat]),("letter = row sign + column sign",grid(lat)),("letter = random pair of signs",pairs(lat)),("Naibbe (uses Voynich words)",vf(R+"data__controls__naibbe__greshko_nathist_output_ciphertext.txt")),
("MADE UP, never saw the Voynich",None),("38 people's gibberish",hum[:N])]+[(f"slot machine {s+1}",slots(s,s%2)) for s in range(6)]+[
("BUILT FROM VOYNICH WORDS",None),("Timm and Schinner copier",vf("data/raw/rivals/timm/generated_text.txt")),("skribe",vf("battle/round2/texts/skribe_as_published.B1.txt")),
("VOYNICH",None),("style A",vo(lambda m:m.get("L")=="A")[:N]),("style B",vo(lambda m:m.get("L")=="B")[:N])]
if __name__=="__main__":
    out={}
    for n,W in T:
        if W is None: print("\n"+n); continue
        s=score(W); out[n]=s; print(f"  {n:34s} words {len(W):5d} signs {s['n']:3d} group share {s['share']:.2f} alternation {100*s['alt']:+4.0f}% bunch {s['bunch']:.2f}  {' '.join(s['group'])}")
    json.dump(out,open("vowels/find.json","w"))
