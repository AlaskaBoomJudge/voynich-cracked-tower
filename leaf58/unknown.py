from base import *
from swap import rep,T,judge,pset
rng=np.random.default_rng(4); LF=lambda n:(re.match(r"f\d+",n) or [n])[0]
for f in("ZL","IT"):
    b=Bk(f); own=defaultdict(Counter); tot=Counter()
    for PP in(b.P,b.O):
        for n,L in PP:
            lf=LF(n)
            for w in flat(L): own[lf][w]+=1; tot[w]+=1
    known=lambda w,n:tot[w]-own[LF(n)][w]>0
    L=[(w,n) for n in LEAF for w in b.pg[n]]; un=[(w,n) for w,n in L if not known(w,n)]; al=[x for x in un if "al" in x[0]]; na=[x for x in un if "al" not in x[0]]
    print(f"\n== {f}: leaf words {len(L)}, found on no other leaf {len(un)} = {100*len(un)/len(L):.0f}% (with al {len(al)} of {sum('al' in w for w,_ in L)}, without {len(na)} of {sum('al' not in w for w,_ in L)})")
    allp=[(w,n) for n in b.pg if n not in LEAF for w in b.pg[n]]
    for g in("A1","S3"):
        z=[x for x in allp if grp(x[1])==g]; print("  ",g,"unknown %.0f%%; with al %.0f%%; without %.0f%%"%tuple(100*np.mean([not known(w,n) for w,n in z if c(w)]) for c in(lambda w:1,lambda w:"al" in w,lambda w:"al" not in w)))
    X=["ol","ar","or","am","ain","aiin","air","ed","edy","od","ey","y","o","a","l","ee","e","al deleted"]; oth=[x for x in allp if "al" in x[0] and not known(*x)]
    print("  share of unknown al-words that become known, by X: leaf | other pages (n=%d)"%len(oth))
    kk=lambda ws,x:100*np.mean([known(v,n) if (v:=rep(w,"al","" if x=="al deleted" else x,"any")) else False for w,n in ws])
    r=[(kk(al,x),kk(oth,x),x) for x in X]; print("   ",[f"{x} {a:.0f}|{c:.0f}" for a,c,x in sorted(r,reverse=True)])
    anyx=lambda ws,s,Xs:100*np.mean([any(known(rep(w,s,x,'any'),n) for x in Xs if x!=s and rep(w,s,x,'any')) for w,n in ws])
    print("    ol, ar or or (any of the three): leaf %.0f, others %.0f"%(anyx(al,"al",["ol","ar","or"]),anyx(oth,"al",["ol","ar","or"])))
    # control: unknown leaf words without al, change ANOTHER pair to its most common partners
    P=pset([w for w,_ in allp]); base=[]
    for s in("ar","ol","or","ai","ok","ot","ey","dy"):
        q=[x for x in un if s in x[0]]; q2=[x for x in allp if s in x[0] and not known(*x)]
        if len(q)>9: base.append((s,len(q),round(max(100*np.mean([known(rep(w,s,x,"any"),n) if rep(w,s,x,"any") else False for w,n in q]) for x in P+["","o","a","e","y"] if x!=s)),round(max(100*np.mean([known(rep(w,s,x,"any"),n) if rep(w,s,x,"any") else False for w,n in q2]) for x in P+["","o","a","e","y"] if x!=s))))
    print("    same search on other pairs (pair, unknown leaf words, best X leaf, best X elsewhere):",base); print("    best over the same wide list for al: leaf",round(max(kk(al,x) for x in P if x!="al")),"elsewhere",round(max(kk(oth,x) for x in P if x!="al")), max((kk(al,x),x) for x in P if x!="al"))
    # what the al-unknowns are: two units?
    two=lambda w:len(re.findall("[ao][lr]",w))>1
    print("    unknown words with 2+ L-units: leaf %.0f%%, elsewhere %.0f%%"%(100*np.mean([two(w) for w,_ in un]),100*np.mean([two(w) for w,n in allp if not known(w,n)])))
    # joint rules on pair/word distance
    def o1(w): return w.replace("al","ol").replace("ar","or")
    def drop(w): m=re.findall("[ao][lr]",w); return w if len(m)<2 else re.sub("[ao][lr]","",w,count=len(m)-1)
    J={"al+ar to ol+or":o1,"drop extra units":drop,"drop every al inside":lambda w:w.replace("al","") or w}
    for g in("A1","S3"):
        t=T(b.ref([g]))
        for nm,h in J.items():
            for fr in(.5,.8,1):
                o=[]
                for ws in(b.r,b.v):
                    v=[h(w) if rng.random()<fr else w for w in ws]; o+= [round(float(js(pairs(v),t.ref)),3),round(float(js(Counter(v),t.w)),3)]
                print("   ",g,nm,fr,"front pairs/words",o[:2],"back",o[2:],"unknown now %.0f%%"%(100*np.mean([not known(h(w),n) for w,n in L])) if g=="A1" and fr==1 else "")
        print("    before:",[round(float(z),3) for ws in(b.r,b.v) for z in(js(pairs(ws),t.ref),js(Counter(ws),t.w))])
    # what blocks say about L-units
    for g in("A1","S3","B2herb","B2bath","H4","H5","B3herb"):
        u=[100*np.mean([len(re.findall("[ao][lr]",w)) for w in z]) for z in b.blocks[g]]; v=[100*np.mean([two(w) for w in z]) for z in b.blocks[g]]; print("    L-units per 100 words, blocks of",g,"%.0f to %.0f; 2+ words %.1f to %.1f"%(min(u),max(u),min(v),max(v)))
