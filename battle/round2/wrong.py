"""What every fake still gets wrong -> wrong.txt"""
from report2 import *
def line(i,j_,r): return np.nanmean(Z[i,r][:,j_]) if np.isfinite(Z[i,r][:,j_]).any() else np.nan
V={(i,r):np.nanmean(Z[i,r],axis=0) for i in RANKED+["REAL"] for r in RS}; names=list(dict.fromkeys(sum((KEYS_[r] for r in RS),[])))
def val(i,r,k): return float(np.nanmean([m.get(k,np.nan) for m in M[i,r]]))
def look(who,lim=2.):
    rows=[]
    for k in names:
        hit={};real=[]
        for r in RS:
            if k not in IX[r]: continue
            j=IX[r][k]; z=np.array([V[i,r][j] for i in who]); rr=V["REAL",r][j]; real.append(abs(rr))
            if np.isfinite(z).all() and abs(rr)<2 and ((z>=lim).all() or (z<=-lim).all()): hit[r]=(np.sign(z[0]),np.abs(z).min(),who[int(np.abs(z).argmin())])
        if len(hit)>=3 and len({h[0] for h in hit.values()})==1: rows.append((len(hit),np.mean([h[1] for h in hit.values()]),k,hit))
    return sorted(rows,key=lambda x:(-x[0],-x[1]))
def show(rows,who):
    for n,m,k,h in rows:
        print(f"\n{k[0]}: {k[1]}  ({n} of 4 matches, all fakes {'too high' if list(h.values())[0][0]>0 else 'too low'}, nearest one still {m:.1f} errors off)")
        for r in RS:
            if k in IX[r]: print(f"   {r} book {RU[r][k][0]:8.3f} other half {RU[r][k][2]:8.3f} | "+"  ".join(f"{i} {val(i,r,k):.3f}" for i in who))
if __name__=="__main__":
    R=look(RANKED); print("TESTS LOOKED AT:",len(names),"| missed by all 11:",len(R)); show(R,RANKED)
    W=[i for i in RANKED if i!="shuffled"]; Q=[x for x in look(W) if x[2] not in {y[2] for y in R}]; print("\n\nMISSED BY ALL EXCEPT (PERHAPS) THE SHUFFLED REAL WORDS:",len(Q)); show(Q,RANKED)
    s={k:np.mean([[abs(V[i,r][IX[r][k]])<2 for i in RANKED] for r in RS if k in IX[r]]) for k in names if all(abs(V["REAL",r][IX[r][k]])<2 for r in RS if k in IX[r])}; print("\n\nLOWEST SHARE OF (program, match) THAT PASS, average z under 2; real half passes everywhere:"); [print(f"  {100*v:3.0f}%  {k[0]}: {k[1]}   best: "+", ".join(f"{r} {min(RANKED,key=lambda i:abs(V[i,r][IX[r][k]]) if np.isfinite(V[i,r][IX[r][k]]) else 99)}" for r in RS if k in IX[r])) for k,v in sorted(s.items(),key=lambda x:x[1])[:40]]
    # the detective's clues: gap real minus fake, in spreads between chunks, same side for every program, and absent between the real halves
    print("\n\nDETECTIVE CLUES: machine-made features with the same side for all 11 in all 4 matches (gap in spreads between chunks; other real half beside it)")
    C=defaultdict(dict)
    for i in RANKED+["REAL"]:
        for r in RS:
            for k,(a,b,s_,n) in D2[i,r]["gaps"].items(): C[k][i,r]=((a-b)/max(s_,1e-9),a,b)
    o=[]
    for k,d in C.items():
        for tag,rs in (("all 4",RS),("style A",RS[:2]),("style B",RS[2:])):
            x=np.array([[d.get((i,r),(0,0,0))[0] for r in rs] for i in RANKED]); re_=max(abs(d.get(("REAL",r),(0,0,0))[0]) for r in rs)
            if ((x>.25).all() or (x<-.25).all()): o.append((tag,np.abs(x).min(),k,x,re_))
    for tag in ("all 4","style A","style B"):
        q=sorted([y for y in o if y[0]==tag],key=lambda y:-y[1]); print("\n#",tag,len(q),"features of",len(C))
        for _,m,k,x,re_ in q[:25]: rs=RS if tag=="all 4" else RS[:2] if tag=="style A" else RS[2:]; print(f"  {FAM[k[0]]}: {k[1]}  smallest gap {m:.2f}, middle {np.median(np.abs(x)):.2f}, {'book has more' if x[0,0]>0 else 'book has less'}, between real halves at most {re_:.2f} | book "+" ".join("%.3f"%C[k][RANKED[0],r][1] for r in rs)+" fakes "+" ".join("%.3f to %.3f"%(min(C[k].get((i,r),(0,0,0))[2] for i in RANKED),max(C[k].get((i,r),(0,0,0))[2] for i in RANKED)) for r in rs))
