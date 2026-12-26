"""f76r (text only page, same scribe, same leaf as f76v) was left out by its picture tag. put it back with the bathing pages"""
import data; from data import *; from b_perm import *; import c_model as c, e_more
data.J["meta"]["f76r"]["I"]="B"
for rd in("ZL","IT2a"):
    for lab,g in(("B + f76r",Bg),("bathing + f76r",["bathing"])):
        P=load(g,rd); t=tab(prep(P)); print(f"\n{rd} {lab} pages {len(P)} f76r {[(p['y'],p['n']) for p in P if p['name']=='f76r']}: page {t['page']:+.3f} leaf {t['leaf']:+.3f} sheet {t['sheet']:+.3f} share {t['sheet']/t['page']:.2f}")
        for w,kw in(("by words",{}),("pages equal",dict(equal=True)),("log odds",dict(logit=True))):
            D=prep(P,**kw); a=test(D); b=test(D,True); print("  ",w,"any %.4f low-high %.4f leaf %.3f"%(a[1],b[1],leaftest(D)[1]),flush=True)
        M=c.Mod(P); c.summary(rd+" "+lab,c.full(M),lines=M.lines)
    P=load(Bg,rd)
    for parts in(["leaf","page"],["sheet","leaf","page"],["drift","page"],["drift","sheet","page"]): b=e_more.fit(P,parts); print("  ","+".join(parts),"logL %.2f"%b[0],b[1],b[2],flush=True)
