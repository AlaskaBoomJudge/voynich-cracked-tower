"""If p is a dressed-up letter on first lines, folding it into its true plain form should erase the most. Try every sign as the plain form (p with f; cph, cfh follow into ckh in all rows)."""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open("reduced/differ.py",encoding="utf8").read().split("RM={k:")[0])
n,f,a,b,keep,by=Q[2]
for lab,sel in(("all",lambda x:True),("style A",lambda x:x[1]=="A"),("style B",lambda x:x[1]=="B")):
    go=diff(f,a,b,lambda x:keep(x) and sel(x),by); u=go({}); r=[]
    for x in big:
        if x in "pfPF": continue
        m=dict(p=x,f=x,P="K",F="K"); r.append((round(100*go(m)/u),x))
    m0=go({"P":"K","F":"K"})/u; r.sort(); print(lab,"only cph>ckh: %.0f%% |"%(100*m0)," ".join(f"{UN.get(x,x)} {v}%" for v,x in r) if 'UN' in globals() else r)
    # drop every word with a p or f sign instead
    go2=diff(f,a,b,lambda x:keep(x) and sel(x) and not set(x[5])&set("pfPF"),by); print("   words without p/f only: %.0f%%"%(100*go2({})/u))
# what do top lines lack? share of inner words by first tall sign
top=[x for x in IT if x[4]=="in" and x[3]=="top"]; oth=[x for x in IT if x[4]=="in" and x[3]!="top"]
for nme,X in(("top",top),("other",oth)):
    c=Counter("p/f" if set(x[5])&set("pfPF") else "k" if set(x[5])&set("kK") else "t" if set(x[5])&set("tT") else "none" for x in X); s=sum(c.values()); print(nme,{k:round(100*v/s,1) for k,v in c.items()},"starts q %.1f%%"%(100*sum(x[5][0]=="q" for x in X)/s))
