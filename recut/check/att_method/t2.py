from clean import *
V21=np.mean([tie(VS["ZL","23"][:N]),tie(VS["IT","23"][:N])]); print("V at 21,700 = %.1f"%V21)
def v(n): return vat(n,"23")
def rep(n,s,show=1):
    m,a,b=tm(s[:N]); c,k=cov(s[:N]); print(f"{n:66s} | tie {m:6.1f} ({a:.0f} to {b:.0f}) = {m/V21:4.1f} V | first 10,300 {np.mean([tie(x) for x in stretches(s,10300)]):6.1f} | cover {c:.0f}% kinds {k}",flush=True)
Q=lambda s:"".join
for l in(0,1,2,3): rep(f"V4135 true page order, cleaning step {l}",cleaned(byn,l) if l else cat(byn))
for l in(1,2,3): rep(f"V4135 project page order, cleaning step {l}",cleaned(P4,l))
print([f"{w} {k}" for w,k in collections.Counter(w for _,w in cleaned(byn,3)).most_common(60)])
# simulated abbreviation of the five other Latin books
R0=[("^(per|par)","ꝑ"),("^pro","ꝓ"),("^pre","p\u0303"),("^con|^com","ꝯ"),("us$","ꝰ"),("rum$","ꝝ"),("ur$","\u1dd1"),("er","\u033e"),("que$","q\u0303"),("m$","\u0303"),("([aeiou])[mn](?=[^aeiou])","\\1\u0303"),("ra","\u1dd3"),("([^aeiou])i(?=[^aeiou])","\\1\u0365"),("tio(ne|nis|nem)?","c\u0303o"),("it$","\u036d"),("is$","\ua76d")]
WH={"et":"⁊","est":"e\u0303","non":"no\u0303","in":"i\u0303","quod":"ꝙ","cum":"cu\u0303","que":"q\u0303","qui":"q\u0365","quia":"q\u0304","enim":"n\u0303","sunt":"su\u0303t","autem":"au\u0303t","hoc":"h\u1dd7","sed":"s\u0303","uel":"ul\u0303","per":"ꝑ","pro":"ꝓ","si":"s\u0365","ut":"u\u036d","ergo":"g\u0366","igitur":"g\u0365","dicit":"dic\u0303","secundum":"scd\u0303m"}
def abbr(s,seed,mode,loose=0.):
    """mode 'same' = always abbreviates; 'random' = each chance taken half the time; 'habits' = 18 copyists, runs of 1,200 words, each with own rate for every rule; loose = share of marked words whose last mark stands as a word of its own"""
    r=random.Random(seed); o=[]; hab=[]
    for _ in range(18): hab.append(({k:r.random() for k in WH},[r.random() for _ in R0]))
    for i,(a,w) in enumerate(s):
        if mode=="same": pw=lambda k:1.; pr=lambda j:1.
        elif mode=="random": pw=lambda k:.5; pr=lambda j:.5
        else: h=hab[(i//1200)%18]; pw=lambda k:h[0][k]; pr=lambda j:h[1][j]
        if w in WH and r.random()<pw(w): x=WH[w]
        else:
            x=w
            for j,(p,t) in enumerate(R0):
                if len(w)>2 and r.random()<pr(j): x=re.sub(p,t,x)
        if loose and U.combining(x[-1]) and len(x)>1 and r.random()<loose: o+=[(a,x[:-1]),(a,x[-1])]
        else: o.append((a,x))
    return o
def rebreak(s,seed,pj,ps):
    r=random.Random(seed); o=[]
    for a,w in s:
        if o and r.random()<pj and o[-1][0]==a: o[-1]=(a,o[-1][1]+w)
        elif len(w)>3 and r.random()<ps: k=r.randrange(1,len(w)); o+=[(a,w[:k]),(a,w[k:])]
        else: o.append((a,w))
    return o
if __name__=="__main__":
    for h in HID["latin"]:
        s=latin(h,26000); q=h[6:22]; rep(q+" written out",s)
        for m in("same","random","habits"):
            z=[tm(abbr(s,k,m)[:N])[0] for k in(1,2,3)]; c,k=cov(abbr(s,1,m)[:N]); print(f"   {q} abbreviated: {m:8s} | tie {np.mean(z):6.1f} ({min(z):.0f} to {max(z):.0f}) = {np.mean(z)/V21:4.1f} V | cover {c:.0f}% kinds {k}",flush=True)
        z=[]; 
        for k in(1,2,3): x=rebreak(abbr(s,k,"habits",.1),k,.1,.05)[:N]; z.append(tm(x)[0])
        c,k=cov(x); print(f"   {q} 18 habits + loose marks 10% + 10% joined + 5% split | tie {np.mean(z):6.1f} ({min(z):.0f} to {max(z):.0f}) = {np.mean(z)/V21:4.1f} V | cover {c:.0f}% kinds {k}",flush=True)
        z=[tm(rebreak(s,k,.5,0)[:N])[0] for k in(1,2,3)]; print(f"   {q} written out, half the words joined | tie {np.mean(z):6.1f} = {np.mean(z)/V21:4.1f} V (words {len(rebreak(s,1,.5,0))})",flush=True)
