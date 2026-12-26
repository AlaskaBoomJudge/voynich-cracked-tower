import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open("reduced/pt2.py",encoding="utf8").read())
def rw(ch,sh,oth):
    def f(w):
        o="";i=0
        while i<len(w):
            c=w[i];n=w[i+1] if i+1<len(w) else ""
            pick=lambda z:rr.choice(z) if isinstance(z,(list,tuple)) else z
            if c in "pf" and n=="C": o+=pick(oth)+ch; i+=2
            elif c in "pf" and n=="S": o+=pick(oth)+sh; i+=2
            else: o+=pick(oth) if c in "pf" else B.get(c,c); i+=1
        return o
    return f
print("first-line difference left (%), and share of p/f words that become a word known from lower lines of other sheets")
H={"k,t; ch stays":("C","S",("k","t")),"k,t; ch=ee":("ee","ee",("k","t")),"k,t; ch=e":("e","e",("k","t")),"k,t; ch=ee or e":(None,None,("k","t")),"k; ch=ee":("ee","ee","k"),"k; ch=e":("e","e","k"),"t; ch=ee":("ee","ee","t"),"t; ch=e":("e","e","t"),"k,t; ch=ee, sh stays":("ee","S",("k","t")),"nothing; ch stays":("C","S",""),"k,t; ch=a":("a","a",("k","t")),"k,t; ch=o":("o","o",("k","t")),"k,t; ch=d":("d","d",("k","t"))}
X=[(a,w) for a,n,i,t,l in Vo if t for k,w in enumerate(l) if k>0 and set(w)&set("pf")]
XC=[(a,w) for a,w in X if "pC" in "".join(w).replace("f","p")]
for n,(c,s_,o) in H.items():
    f=rw(c,s_,o) if c is not None else (lambda A,Bb:(lambda w:rr.choice((A,Bb))(w)))(rw("ee","ee",o),rw("e","e",o))
    print(f"  {n:24s} {100*left(f)/u:4.0f}%  words before ch: {100*np.mean([ok(f(w),a) for a,w in XC]):.0f}%  (n {len(XC)})")
# same rewrite asked of ordinary words: is ch -> ee cheap after any sign? t/k + ch
Y=[(a,w) for a,n,i,t,l in Vo if not t for k,w in enumerate(l) if k>0 and ("tC" in "".join(w) or "kC" in "".join(w))]
g=lambda r:(lambda w:"".join(w).replace("tC","t"+r).replace("kC","k"+r))
print("  ordinary words with tch, kch:",{r:round(100*np.mean([ok(g(r)(w),a) for a,w in Y])) for r in("C","ee","e","a","o","d")},len(Y))
print("shares on first lines v others: e",[round(100*sum(w.count("e") for _,_,_,t,l in Vo if t==q for w in l)/sum(len(w) for _,_,_,t,l in Vo if t==q for w in l),1) for q in(True,False)],"ch",[round(100*sum(w.count("C") for _,_,_,t,l in Vo if t==q for w in l)/sum(len(w) for _,_,_,t,l in Vo if t==q for w in l),1) for q in(True,False)])
