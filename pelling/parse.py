"""Pelling 2017: is qo one unit; are q-without-o and oiin slips? Raw ZL and IT2a, paragraph text, EVA."""
import re,json,numpy as np; from collections import Counter,defaultdict
def load(path):
    D={}; 
    for l in open(path,encoding="utf8",errors="replace"):
        m=re.match(r"<(f\w+)\.(\d+)[a-z]?,.(P\d?)[^>]*>\s*(.*)",l)
        if not m: continue
        t=re.sub(r"<->","." ,m[4]); t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"[{}']","",t); t=re.sub(r"@\d+;","?",t)
        D[m[1],int(m[2])]=[w for w in re.split(r"[.,\s]+",t) if w]
    return D
Z=load("data/raw/zl/ZL3b-n.txt"); I=load("replication/IT2a-n.txt"); M=json.load(open("tinyai/zl.json"))["meta"]; st=lambda p:(M.get(p) or {}).get("L")
W=[(p,n,w) for (p,n),v in Z.items() for w in v if re.fullmatch("[a-z]+",w)]; C=Counter(w for *_,w in W); rng=np.random.default_rng(1); print(len(W),"words ZL,",sum(map(len,I.values())),"IT2a")
for s in "AB":
    c=Counter((re.search("q(.?)",w)[1] or "end") for p,_,w in W if st(p)==s and "q" in w); n=sum(c.values()); print("style",s,"after q:",c.most_common(6),f"not o {100*(1-c['o']/n):.1f}%")
    print("   ",{k:(sum(k in w and not (k[0]=='i') for p,_,w in W if st(p)==s)) for k in("aiin","oiin","ain","oin","air","oir")})
known={w for w,c in C.items() if c>=5}
# slip test 1: put the missing o back / swap o->a. Baseline: ordinary words of 4+ signs seen once or twice, one o put in after a random sign, or one o turned to a
def share(L): L=list(L); return f"{100*np.mean([w in known for w in L]):.0f}% of {len(L)}"
q=[w for *_,w in W if re.match("q[^o]",w)]; print("q without o:",share(re.sub("^q","qo",w) for w in q),"become a word used 5+ times | as written",share(q),"| q dropped",share(w[1:] for w in q), "| q changed to o",share("o"+w[1:] for w in q))
qo=[w for *_,w in W if w.startswith("qo") and w not in known]; print("  rare qo- words, one more o put in after the q-place anywhere:",share((lambda i:w[:i]+"o"+w[i:])(rng.integers(1,len(w))) for w in qo))
o=[w for *_,w in W if re.search("oi+[nr]",w)]; print("oi(i)n/r words:",share(re.sub("oi(?=i*[nr])","ai",w) for w in o),"become common with a | as written",share(o)); r=[w for *_,w in W if C[w]<=2 and "o" in w and not re.search("oi",w)]; print("  other rare words, one o turned to a:",share(w.replace("o","a",1) for w in r))
# slip test 2: do the two readings disagree more exactly there?
def dis(f):
    a=b=0; ex=Counter()
    for k,v in Z.items():
        u=I.get(k)
        if u and len(u)==len(v):
            for x,y in zip(v,u):
                if re.fullmatch("[a-z]+",x) and f(x): b+=1; a+=x!=y; ex[(x,y)]+=x!=y
    return f"{100*a/max(1,b):.0f}% of {b}",[k for k,c in ex.most_common(6) if c]
print("IT2a reads it differently: q without o",dis(lambda w:re.match("q[^o]",w))); print("   qo-",dis(lambda w:w.startswith("qo"))[0]); print("   oiin etc",dis(lambda w:re.search("oi+[nr]",w))); print("   aiin etc",dis(lambda w:re.search("ai+[nr]",w))[0]); print("   other words used 1-2 times",dis(lambda w:C[w]<=2)[0])
# which pairs glue first? greedy merges on half the sheets, bits per word (one-sign code) on the other half
sh=json.load(open("oneline/sheets.json")); half={}; [half.update({p:i%2 for p in u["pages"]}) for i,u in enumerate(sh)]
P=lambda s:re.findall("cth|ckh|cph|cfh|ch|sh|.",s)
for s in "AB":
    for h in(0,1):
        tr=[P(w)+["_"] for p,_,w in W if st(p)==s and half.get(p)==h]; te=[P(w)+["_"] for p,_,w in W if st(p)==s and half.get(p)==1-h]
        def cost(): 
            c=Counter(x for w in tr for x in w); n=sum(c.values())+len(c)+1; return -sum(np.log2((c[x]+1)/n) for w in te for x in w)/len(te)
        def join(L,a,b):
            R=[]
            for w in L:
                o_=[];i=0
                while i<len(w):
                    if i+1<len(w) and w[i]==a and w[i+1]==b: o_.append(a+b); i+=2
                    else: o_.append(w[i]); i+=1
                R.append(o_)
            return R
        out=[]; c0=cost()
        for _ in range(12):
            u=Counter(x for w in tr for x in w); b=Counter((x,y) for w in tr for x,y in zip(w,w[1:])); N=sum(u.values()); g=max(b,key=lambda k:b[k]*np.log2(b[k]*N/u[k[0]]/u[k[1]])); tr=join(tr,*g); te=join(te,*g); c1=cost(); out.append(f"{''.join(g)} {c0-c1:+.2f}"); c0=c1
        print("style",s,"half",h,"glued in order (bits saved per word on the other sheets):",", ".join(out))
