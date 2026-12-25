# frequency + spread only (no word order): how often do both halves agree?
from run import *
if __name__=="__main__":
    L=["V:ZL:23","V:IT:23","V:ZL:1","V:IT:1","G:English","G:Spanish","G:German","G:Hungarian","G:Turkish","G:Hebrew","G:Korean"]
    for g in("LM","IT","CA"):
        l={"LM":"latin","CA":"castilian","IT":"italianmed"}[g]
        for n in L+["H:"+h for h in HID[l]]:
            G=LG(g,n[2:] if n[0]=="H" else ""); H,K=disguise(text(n),7); o=[]
            for q in halves(H,500): T=S(q,130); o.append({K[w]:G.names[j] for w,j in zip(T.names,LSA(-linear(T,G))[1])})
            a,b=o; W=[w for w in list(a)[:110] if w in b]; ag=[w for w in W if a[w]==b[w]]; rk={w:i for i,w in enumerate(a)}; print(g,n[:34],f"{len(ag)} of {len(W)} = {100*len(ag)/len(W):.0f}%", "in top10:",sum(rk[w]<10 for w in ag),"right" if n[0]=="H" else "",sum(a[w]==w for w in ag) if n[0]=="H" else "",flush=True)
