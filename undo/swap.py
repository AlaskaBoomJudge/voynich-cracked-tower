"""Added sign, or another way to draw an existing one? What goes missing at the edge tells."""
import sys; sys.path[:0]=["path","pixels"]
exec(open("undo/edges.py",encoding="utf8").read().split('print("1 WHICH')[0])
W=lambda z:[w for *_,p,w in R if p==z]; Iw=W("I"); nI=len(Iw)
for z,t in (("F","LINE STARTS"),("T1","PARAGRAPH STARTS")):
    X=W(z); a=Counter(w[:2] for w in X); b=Counter(w[:2] for w in Iw); q=sorted((100*(a[k]/len(X)-b[k]/nI),k,100*b[k]/nI) for k in set(a)|set(b)); print(t,"\n  missing (points, inside %):"," ".join(f"{k} {v:+.1f}({i:.1f})" for v,k,i in q[:14]),"\n  surplus:"," ".join(f"{k} {v:+.1f}({i:.1f})" for v,k,i in q[::-1][:16]))
    # by what follows the surplus sign: bare words lost v other sign + same follower lost
    for s in "dsytpkf":
        su={k[1]:v for v,k,_ in q if k[0]==s and v>.4}
        if su: print(f"   {s}:",", ".join(f"{s}{f} {v:+.1f}, bare {f}- {100*(sum(w[0]==f for w in X)/len(X)-sum(w[0]==f for w in Iw)/nI):+.1f}, all other X{f}- {sum(vv for vv,k,_ in q if len(k)>1 and k[1]==f and k[0] not in 'dsytpkf'):+.1f}" for f,v in sorted(su.items(),key=lambda x:-x[1])))
I=Iw; T=W("T"); print("REST OF PARAGRAPH TOP LINES: signs per 100 words, inside other lines -> top line")
for k in "ptkfTKPF": print(f"  {k}: {100*sum(w.count(k) for w in I)/len(I):.1f} -> {100*sum(w.count(k) for w in T)/len(T):.1f}",end=";")
r=lambda W,s:100*sum(x in s for w in W for x in w)/len(W); print("\n  all tall letters",f"{r(I,'ptkfTKPF'):.1f} -> {r(T,'ptkfTKPF'):.1f}")
for s,a_ in (("p","t"),("p","k"),("f","k"),("f","t")): 
    ws=[w for w in T if s in w]; J=Counter(I); print(f"  top-line words with {s}: real inside words {100*np.mean([J[w]>0 for w in ws]):.0f}% as written, {100*np.mean([J[w.replace(s,a_)]>0 for w in ws]):.0f}% with {a_} instead, {100*np.mean([J[w.replace(s,'')]>0 for w in ws]):.0f}% with it left out ({len(ws)})")
X=W("T1"); J=Counter(I)
for s in "pft": ws=[w for w in X if w[0]==s and len(w)>2]; print(f"  paragraph openers in {s}-: as written {100*np.mean([J[w]>0 for w in ws]):.0f}%, "+", ".join(f"{n} {100*np.mean([J[g(w)]>0 for w in ws]):.0f}%" for n,g in (("k instead",lambda w:"k"+w[1:]),("t instead",lambda w:"t"+w[1:]),("ok instead",lambda w:"ok"+w[1:]),("qok instead",lambda w:"qok"+w[1:]),("ot instead",lambda w:"ot"+w[1:]),("dropped",lambda w:w[1:])))+f" ({len(ws)})")
