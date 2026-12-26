"""How much of each known difference is left after merging? Difference = Jensen-Shannon divergence of sign pairs (word edges included), minus what shuffled labels give."""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open("reduced/draft.py",encoding="utf8").read())
meta=j["meta"]; rg=np.random.default_rng(2)
IT=[]  # (page, style, scribe, kind of line, place, word)
for n,L in j["PG"]:
    for k,(l,t,e) in enumerate(L):
        for i,w in enumerate(l): IT.append((n,meta[n].get("L"),meta[n].get("H"),"top" if t else "end" if e else "mid","first" if i==0 else "last" if i==len(l)-1 else "in",w))
def cnt(ws,m):
    c=Counter()
    for w in ws:
        z=["^"]+[m.get(x,x) for x in w]+["$"]; c.update(zip(z,z[1:]))
    return c
def js(a,b):
    K=list(set(a)|set(b)); p=np.array([a[k] for k in K],float); q=np.array([b[k] for k in K],float); p/=p.sum(); q/=q.sum(); r=(p+q)/2; h=lambda x:-(x[x>0]*np.log2(x[x>0])).sum(); return h(r)-(h(p)+h(q))/2
Q=[("style A v B",lambda x:x[1],"A","B",lambda x:True,"page"),("scribe 2 v 3 (both B)",lambda x:x[2],"2","3",lambda x:x[1]=="B","page"),
("paragraph top line v other lines",lambda x:"top" if x[3]=="top" else "o","top","o",lambda x:x[4]=="in","w"),("paragraph last line v middle lines",lambda x:x[3],"end","mid",lambda x:x[4]=="in","w"),
("first word of line v inner",lambda x:x[4],"first","in",lambda x:x[3]=="mid","w"),("last word of line v inner",lambda x:x[4],"last","in",lambda x:x[3]=="mid","w")]
def diff(f,a,b,keep,by):
    X=[x for x in IT if keep(x) and f(x) in(a,b)]; lab=np.array([f(x)==a for x in X]); pg=[x[0] for x in X]
    if by=="page":
        P=list(dict.fromkeys(pg)); o={p:l for p,l in zip(pg,lab)}; sh=[]
        for _ in range(6): v=rg.permutation([o[p] for p in P]); d=dict(zip(P,v)); sh.append(np.array([d[p] for p in pg]))
    else: sh=[rg.permutation(lab) for _ in range(6)]
    def go(m):
        ws=[x[5] for x in X]; g=lambda l:js(cnt([w for w,t in zip(ws,l) if t],m),cnt([w for w,t in zip(ws,l) if not t],m)); return g(lab)-(0 if by=="page" else np.mean([g(l) for l in sh]))
    return go
RM={k:[rnd(m) for _ in range(12)] for k,m in R.items() if m}
print(f"{'left after merging':38s}{'usual (bits)':>14s}"+"".join(f"{k[:12]:>16s}{'random':>16s}" for k in RM))
for n,f,a,b,keep,by in Q:
    go=diff(f,a,b,keep,by); u=go({}); s=f"{n:38s}{u:14.4f}"
    for k,q in RM.items(): z=[go(x)/u for x in q if x]; s+=f"{100*go(R[k])/u:15.0f}%{100*np.mean(z):9.0f}% ({100*min(z):.0f}-{100*max(z):.0f})"
    print(s,flush=True)
s=lambda f,c:sum(x[5].count(c) for x in IT if f(x))/sum(len(x[5]) for x in IT if f(x))*100
print("sh share of ch+sh: A %.0f B %.0f; t of t+k: A %.0f B %.0f top %.0f other %.0f"%tuple(100*s(f,a)/(s(f,a)+s(f,b)) for f,a,b in((lambda x:x[1]=="A","S","C"),(lambda x:x[1]=="B","S","C"),(lambda x:x[1]=="A","t","k"),(lambda x:x[1]=="B","t","k"),(lambda x:x[3]=="top","t","k"),(lambda x:x[3]!="top","t","k"))))
print("tall signs per 100: top %.1f other %.1f; p+f top %.1f other %.1f"%(sum(s(lambda x:x[3]=="top",c) for c in "tkpf"),sum(s(lambda x:x[3]!="top",c) for c in "tkpf"),sum(s(lambda x:x[3]=="top",c) for c in "pf"),sum(s(lambda x:x[3]!="top",c) for c in "pf")))
