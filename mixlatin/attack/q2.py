"""Question 2: fresh planted texts. Other books, own shortening, words disguised as ORDINARY Voynich words, filler with the Voynich's own bunching (the ZL text itself), and real words that repeat less (several codes per word)."""
from lib import *; import json,re,zlib
from q4 import far
BK=["trotula","torrella_imaginibus_astrologicis","aegidius_corboliensis_medicaminum"]
def short(w):
    """own recipe: a few endings become one mark, vowels inside go, at most 5 signs"""
    w=re.sub("(orum|arum|ibus|tur|que)$","2",w); w=re.sub("(us|um|am|em|is|es)$","9",w); return (w[:1]+re.sub("[aeiou]","",w[1:-1])+w[-1:])[:5] if len(w)>2 else w
def book(k,i,n):
    import texts; W=texts.norm(open(f"data/raw/medieval_books/latin_{BK[k]}.txt",encoding="utf8",errors="ignore").read()); a=int(np.random.default_rng(i+900).integers(200,max(201,len(W)-n-200))); W=W[a:a+n]; assert len(W)==n,(len(W),n); return [short(w) for w in W]
def plant(L,k,share,mix,code,i):
    """code: '1','2','4','8' = that many Voynich words stand for each real word, drawn at random each time; 'cap20' = common real words get as many codes as needed so that none comes more than about 20 times; 'section' = 4 codes, another table in each section; 'fit' = 4 codes, the writer takes the one most like the word before.
    Codes are drawn as the Voynich uses its words, so they are common words of the filler too"""
    r=np.random.default_rng(zlib.crc32(f"{k}{share}{mix}{code}{i}".encode())); n=[len(x["w"]) for x in L]; N=sum(n); m=np.zeros(N,bool)
    if mix=="runs":
        q=0; g=5.5*(1-share)/share
        while q<N: q+=r.geometric(1/(g+1))-1; z=int(r.integers(3,9)); m[q:q+z]=1; q+=z
    elif mix=="lines": m=np.repeat(r.random(len(L))<share,n)
    else: m=r.random(N)<share
    S=book(k,i,int(m.sum())); f=Counter(S); V=defaultdict(list)
    for x in L:
        for w,b in zip(x["w"],x["bad"]):
            if not b and "?" not in w: V[x["b"] if code=="section" else 0].append(w)
    tab={}; o=[];q=a=0;pv=""
    for x in L:
        w=list(x["w"]); re_=[False]*len(w); sec=x["b"] if code=="section" else 0
        for j in range(len(w)):
            if m[q] and not x["bad"][j]:
                c=S[a]
                if code[0]=="u":   # readable back: no Voynich word ever stands for two real words
                    if not tab: C_=Counter(V[0]); T_=list(C_); g_=-np.log(r.random(len(T_)))/np.array([C_[y] for y in T_],float); free=[T_[z] for z in np.argsort(g_)]; tab["free"]=free[::-1]; tab["todo"]=len(f)
                    K_=tab.setdefault(c,[]); tab["todo"]-=not K_; h=max(1,round(f[c]/20)) if code=="ucap20" else int(code[1:])
                    if not K_ or len(K_)<h and len(tab["free"])>tab["todo"]: K_.append(tab["free"].pop()); w[j]=K_[-1]
                    else: w[j]=K_[int(r.integers(len(K_)))]
                    re_[j]=True; a+=1; q+=1; pv=w[j]; continue
                if (sec,c) not in tab: h=max(1,round(f[c]/20)) if code=="cap20" else 4 if code in("section","fit") else int(code); tab[sec,c]=[V[sec][int(z)] for z in r.integers(0,len(V[sec]),h)]
                C=tab[sec,c]; w[j]=min(C,key=lambda y:dist(y,pv,9)) if code=="fit" else C[int(r.integers(len(C)))]; re_[j]=True
            a+=m[q]; q+=1; pv=w[j]
        o.append(dict(x,w=w,real=re_))
    return o
def meas(L):
    z=theirs(L,(1,2,3),1,100); y=theirs(L,(2,3),1,100); t=Text(L); m={"all":np.ones((200,200)),"no 1-sign neighbors":(t.D>1)*1.}; o={"their test, line":z[0],"their test, run":z[1],"their spelling, run":z[3],"their test without the next word":y[1]}
    for nm,l in(("next word",(1,)),("2 and 3 on",(2,3)),("2 to 6 on",(2,3,4,5,6))): B=bunch(t,m,lags=l,n=60); o.update({f"{nm}, {k}":v for k,v in B["z"].items()})
    o["far 2-6"]=far(Text(L,K=300)); return o
def job(a):
    if a[0]=="null": L=mx.make(("null",a[1],a[2]),"kept") if a[1] not in("ZL","IT") else mx.base(a[1])
    else: _,F,k,s,mix,c,i=a; Z=mx.base("ZL") if F=="ZL" else mx.shuffled(mx.base("ZL"),i) if F=="shuffled" else mx.jackdaw(i) if i%2 else mx.kestrel(i); L=plant(Z,k,s,mix,c,i)
    return dict(n=a,o=meas(L))
if __name__=="__main__":
    from multiprocessing import Pool
    J=[("null",f,s) for f in("ZL","IT") for s in range(1)]+[("null",w,i) for i in range(40,60) for w in("jackdaw","kestrel")]
    for i in range(int(sys.argv[1])):
        J+=[("case",F,k,s,mix,c,40+i+2*k) for c in("1","4","8","cap20","section","fit") for s,mix in((.25,"runs"),(.25,"lines"),(.5,"runs"),(.5,"lines")) for F in("ZL","writers") for k in range(3) if not(k==0 and s==.5)]
    with Pool(4) as P, open("mixlatin/attack/q2.jsonl","w") as g:
        for o in P.imap_unordered(job,J): g.write(json.dumps(o)+"\n"); g.flush()
