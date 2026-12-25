import os,sys,re,random,math,collections,statistics as st
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,"..","oddwords")); sys.path.insert(0,os.path.join(H,"..","lists"))
import odd, controls
N=8000
def vlines(p,h,alpha="signs"):
    """lines as lists of words for one scribe, drawings end a piece"""
    out=[];d={}
    for l in open(os.path.join(odd.ROOT,p),encoding="latin-1"):
        m=re.match(r"<(f\w+)>\s*<!(.*?)>",l)
        if m: d=dict(re.findall(r"\$(\w)=(\w)",m[2])); continue
        m=re.match(r"<(f\w+)\.\d+\w*,.P\w>\s+(.*)",l)
        if not m or d.get("H")!=h or (h=="1")!=(d.get("L")=="A"): continue
        for t in m[2].split("<->"):
            t=re.sub(r"<.*?>","",t); t=re.sub(r"\[(.*?):.*?\]",r"\1",t); t=re.sub(r"@\d+;","*",t); t=re.sub(r"[{}']","",t)
            w=[]
            for x in re.split(r"[.,\s]+",t)+["*"]:
                if re.fullmatch(r"[a-z]+",x or "*"):
                    x=odd.sq(x)
                    if alpha=="joined":
                        for a,b in (("aiiin","1"),("aiin","2"),("ain","3"),("aiir","4"),("air","5"),("eee","6"),("ee","7"),("qo","8")): x=x.replace(a,b)
                    w.append(x)
                elif len(w)>1: out.append(w); w=[]
                else: w=[]
    return out
def lines(w,k=9): return [w[i:i+k] for i in range(0,min(len(w),N)-k,k)]
def moved(L,rng):
    o=[]
    for l in L:
        s="".join(l); c=sorted(rng.sample(range(1,len(s)),min(len(l)-1,len(s)-1))); o.append([s[a:b] for a,b in zip([0]+c,c+[len(s)])])
    return o
V="aeiouyäöüàèéìòùâêîôûæœ"
def syll(L):
    o=[]
    for l in L:
        s="".join(l); o.append([x for x in re.findall(rf"[^{V}]*[{V}]+(?:[^{V}](?=[^{V}]))?|[^{V}]+$",s) if x])
    return [x for x in o if len(x)>1]
def verbose(L,rng):
    A=sorted({c for l in L for w in l for c in w}); S="abcdefghijklmno"; T={}; used=set()
    for c in A:
        while True:
            t="".join(rng.choice(S) for _ in range(rng.choice((2,2,3))))
            if t not in used: used.add(t); T[c]=t; break
    return [["".join(T[c] for c in w) for w in l] for l in L]
class M:
    def __init__(s,k): s.k=k; s.c=[collections.defaultdict(collections.Counter) for _ in range(k+1)]; s.A=set()
    def add(s,h,a):
        s.A.add(a)
        for j in range(min(s.k,len(h))+1): s.c[j][h[len(h)-j:]][a]+=1
    def p(s,h,a):
        p=1/(len(s.A)+1)
        for j in range(min(s.k,len(h))+1):
            c=s.c[j].get(h[len(h)-j:])
            if not c: break
            T=sum(c.values()); D=len(c); p=(c.get(a,0)+D*p)/(T+D)
        return p
def cross(L,ks=(0,1,4)):
    """bits needed for the first 4 signs of a chunk, knowing 0, 1 or 4 signs before the space; two-fold unseen"""
    tot={k:0. for k in ks}; n=0; half=[L[i::2] for i in (0,1)]
    B=20; blocks=[L[i:i+B] for i in range(0,len(L),B)]; half=[[l for b in blocks[i::2] for l in b] for i in (0,1)]
    for tr,te in ((half[0],half[1]),(half[1],half[0])):
        for k in ks:
            m=[M(i+k) for i in range(4)]
            for l in tr:
                for a,b in zip(l,l[1:]):
                    t=(b+"$$$$")[:4]; h=("^^^^"+a)[-k:] if k else ""
                    for i in range(4):
                        m[i].add(h+t[:i],t[i])
                        if t[i]=="$": break
            for l in te:
                for a,b in zip(l,l[1:]):
                    t=(b+"$$$$")[:4]; h=("^^^^"+a)[-k:] if k else ""
                    for i in range(4):
                        tot[k]-=math.log2(m[i].p(h+t[:i],t[i])); 
                        if t[i]=="$": break
        n+=sum(len(l)-1 for l in te)
    return {k:v/n for k,v in tot.items()}
def gain(L,rng,reps=4):
    r=cross(L); s=[]
    for _ in range(reps): s.append(cross([rng.sample(l,len(l)) for l in L]))
    f=lambda k:(r[0]-r[k])-st.mean(x[0]-x[k] for x in s)
    best=max(f(1),f(4)); return f(1),f(4),best
def guess(L):
    """space from two signs either side"""
    B=20; blocks=[L[i:i+B] for i in range(0,len(L),B)]; P=[[l for b in blocks[i::2] for l in b] for i in (0,1)]; tp=fp=fn=0
    def ev(l):
        s="".join(l); c=set(); k=0
        for w in l[:-1]: k+=len(w); c.add(k)
        x="^^"+s+"$$"; return [(x[i:i+4],i in c) for i in range(1,len(s))]
    for a,b in ((P[0],P[1]),(P[1],P[0])):
        T=collections.defaultdict(lambda:[0,0]); 
        for l in a:
            for q,y in ev(l):
                for z in (q,q[1:],q[1:3],q[1],""): T[len(z),z][y]+=1
        for l in b:
            for q,y in ev(l):
                p=.2
                for z in ("",q[1],q[1:3],q[1:],q): c=T.get((len(z),z)); p=(c[1]+2*p)/(sum(c)+2) if c else p
                g=p>.5; tp+=g and y; fp+=g and not y; fn+=(not g) and y
    return tp/max(1,tp+fp),tp/max(1,tp+fn)
def show(n,L):
    a,b,c=gain(L,random.Random(5)); p,r=guess(L); wl=st.mean(len(w) for l in L for w in l)
    print(f"{n:44s} chunks {sum(map(len,L)):6d} mean length {wl:4.1f} | crossing: last sign {a:+.3f}, four signs {b:+.3f} | space guessed: precision {p:.2f} recall {r:.2f}",flush=True)
if __name__=="__main__":
    rng=random.Random(3); W=controls.words
    if "known" in sys.argv:
        for n,f in (("Pliny (Latin)","data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess"),("Italian","data__voynich-units__italian__26166.txt"),("German","lm_german.txt")):
            L=lines(W(f)); show(n+", as written",L); show(n+", spaces moved at random",moved(L,rng)); show(n+", spaces after syllables",syll(L)); show(n+", long cipher, true spaces",verbose(L,rng)); show(n+", long cipher, syllable spaces",verbose(syll(L),rng))
        show("Naibbe cipher of Latin",lines([odd.sq(w) for w in W("data__controls__naibbe__greshko_nathist_output_ciphertext.txt")])); show("self-copying program",lines([odd.sq(w) for w in W("data__controls__selfcitation__selfcite_seed1.txt")]))
    else:
        for t,p in (("ZL","data/raw/zl/ZL3b-n.txt"),("IT","replication/IT2a-n.txt")):
            for al in ("signs","joined"):
                for h in "123": show(f"Voynich scribe {h}, {t}, {al}",vlines(p,h,al))
