"""Step 3a: his settings with a model page from each group. Step 3b (arg 'refit'): refitted settings, judged on the other half."""
from score import *
def prep(g):
    s=sheets(g); return s,s[0::2],s[1::2],T.words_of(s[:1])
def hand(tr):
    """his two hand-set items, recounted on the group's fitting half"""
    c=Counter(l[0][0] for b in tr for p in b["pages"] for t,l in p["lines"] if not t); n=sorted(len(w) for w in T.words_of(tr)); return [max(1,c[x]) for x in "ydst"],n[int(.999*len(n))-1]
def units(g,x): return x if g=="home" else leaves(x)
if __name__=="__main__":
    mode=sys.argv[1]; res={}
    with ProcessPoolExecutor(2) as pool:
        for g in sys.argv[2:] or ["bath","s2plants","stars","jars"]:
            s,tr,te,ex=prep(g); ref=reference(tr); lsw,mx=hand(tr); u="sheet" if g=="home" else "leaf"
            print(f"\n##### {g}: model page {len(ex)} words, fitting {len(T.words_of(tr[1:]))}, judging {len(T.words_of(te))} words in {len(te)} sheets, {len(units(g,te))} units; y d s t {lsw}, longest {mx}")
            C={}
            if mode=="his":
                rest_=s[1:]; r,e=jk(units(g,rest_),ref); C["his, all other"]=table(r,e,runs(pool,"scribe",(ex,HIS,None,None),rest_,ref,unit=u))
                C["chain, all other"]=table(r,e,runs(pool,"chain",tr,rest_,ref,unit=u)); C["shuffled, all"]=table(r,e,runs(pool,"shuffle",None,rest_,ref,unit=u)); show(C)
                [print(n,"\n   ",summary(t)) for n,t in C.items()]; C2=C;C={}
                r,e=jk(units(g,te),ref); C["his, half"]=table(r,e,runs(pool,"scribe",(ex,HIS,None,None),te,ref,unit=u)); fr,fe=jk(units(g,tr),reference(te)); C["other half"]={k:(r[k],e[k],fr[k],fe[k],(fr[k]-r[k])/math.hypot(e[k],fe[k])) for k in r if k in fr and fe[k]+e[k]>0 and not any(map(math.isnan,(r[k],fr[k],e[k],fe[k])))}
            else:
                r,e=jk(units(g,te),ref); par=json.load(open(HERE/f"fit_{g}.json"))["params"]; lw=None if g=="home" else lsw
                C["refitted"]=table(r,e,runs(pool,"scribe",(ex,par,None,lw),te,ref,unit=u)); C2={}
                # what does the refit still miss on the sheets it was fitted on?
                r2,e2=jk(units(g,tr[1:]),reference(te)); C2["refit, own sheets"]=table(r2,e2,runs(pool,"scribe",(ex,par,None,lw),tr[1:],reference(te),unit=u))
                C["chain, half"]=table(r,e,runs(pool,"chain",tr,te,ref,unit=u)); C["shuffled, half"]=table(r,e,runs(pool,"shuffle",None,te,ref,unit=u))
            show(C); [print(n,"\n   ",summary(t),flush=True) for n,t in {**C,**C2}.items() if n not in ("his, all other","chain, all other","shuffled, all")]; res[g]={**C2,**C}; save(f"groups_{mode}_{g}",res[g])
