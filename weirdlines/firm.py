import pickle,difflib,sys; from core import *
def match(A,B):
    by=defaultdict(list); o={}
    for j,x in enumerate(B): by[x["page"]].append(j)
    for i,x in enumerate(A):
        a="".join(x["words"]); best=(0,None)
        for j in by[x["page"]]:
            r=difflib.SequenceMatcher(None,a,"".join(B[j]["words"]),autojunk=False).ratio()
            if r>best[0]: best=(r,j)
        if best[0]>.5: o[i]=best[1]
    return o
def get(m="main"): return [pickle.load(open(f"weirdlines/res_{f}_{m}.pkl","rb")) for f in("ZL","IT")]
if __name__=="__main__":
    Z,I=get(); mp=match(Z["L"],I["L"]); pickle.dump(mp,open("weirdlines/match.pkl","wb")); print("matched",len(mp),"of",len(Z["L"]))
    F=np.full_like(Z["E"],np.inf)
    for i,j in mp.items(): F[i]=np.maximum(Z["E"][i],I["E"][j])
    print("firm in both, E<=1:",(F<=1).sum(0),"E<=.1:",(F<=.1).sum(0)); o=np.argsort(F.min(1))[:40]
    for i in o:
        x=Z["L"][i]; j=mp[i]; y=I["L"][j]; k=F[i].argmin(); mt=Z["mate"].get(i)
        print(x["id"],x["g"],"pos",x["pos"],"end" if x["end"] else "","brk" if sum(x["brk"]) else "",KINDS[k],"%.3g"%F[i,k],"| all ZL"," ".join("%.2g"%e for e in Z["E"][i]),"| IT"," ".join("%.2g"%e for e in I["E"][j])); print("   ZL"," ".join(x["words"]),"|",Z["unit"][i],Z["home"][i],Z["L"][mt[0]]["id"] if mt else ""); print("   IT"," ".join(y["words"]))
    print("one reading only, E<=.1")
    for i,j in mp.items():
        for k in range(7):
            if min(Z["E"][i,k],I["E"][j,k])<=.1 and F[i,k]>.1: print(Z["L"][i]["id"],KINDS[k],Z["E"][i,k].round(4),I["E"][j,k].round(4))
