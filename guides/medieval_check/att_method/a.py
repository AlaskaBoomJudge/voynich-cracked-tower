from base import *
if __name__=="__main__":
    for l in HID:
        B=lang(l); print("\n==",l,{k.split("_",1)[1][:18]:size(v) for k,v in B.items()})
        for k in(4,6,8):
            NG={}
            for n,v in B.items():
                W=[w for _,x in v for w in x]; NG[n]=[tuple(W[i:i+k]) for i in range(len(W)-k)]
            for h in HID[l]:
                hw=[w for _,x in cut(B[h],21700) for w in x]; H=[tuple(hw[i:i+k]) for i in range(len(hw)-k)]
                r=[]
                for n in B:
                    if n==h: continue
                    s=set(NG[n]); r.append((100*np.mean([x in s for x in H]),n.split("_",1)[1][:22]))
                al=set(y for n in B if n!=h for y in NG[n]); r.sort(reverse=True); print(k,h.split("_",1)[1][:20],f"any {100*np.mean([x in al for x in H]):.2f}%",[f"{a:.2f} {b}" for a,b in r[:3]])
    print("\nHidden first 21700 words: opening lines and token peculiarities")
    for l in HID:
        B=lang(l)
        for h in HID[l]:
            c=collections.Counter(w for _,x in cut(B[h],21700) for w in x); print(h,"top",[w for w,_ in c.most_common(20)],"one-letter share",round(sum(v for w,v in c.items() if len(w)==1)/sum(c.values()),3))
    for l in("Spanish","English","Hungarian","Turkish","Hebrew","Korean","German"):
        s=gospel(l,21700); W=[w for _,x in s for w in x]; c=collections.Counter(W); print(l,len(W),"kinds",len(c),"hapax share",round(sum(v==1 for v in c.values())/len(c),2),"130 commonest cover",round(sum(v for _,v in c.most_common(130))/len(W),2),"130th",c.most_common(130)[-1][1],"top",[w for w,_ in c.most_common(12)])
    for e in("ZL","IT"):
        for hs in("23","1"):
            W=[w for _,x in vtext(e,hs) for w in x]; c=collections.Counter(W); print("Voy",e,hs,len(W),"kinds",len(c),"cover",round(sum(v for _,v in c.most_common(130))/len(W),2),"130th",c.most_common(130)[-1][1],"None",c.get("None",0),"top",[w for w,_ in c.most_common(12)])
    s=made("data__controls__naibbe__greshko_nathist_output_ciphertext.txt",21700); W=[w for _,x in s for w in x]; c=collections.Counter(W); print("Naibbe",len(W),"kinds",len(c),"cover",round(sum(v for _,v in c.most_common(130))/len(W),2),"130th",c.most_common(130)[-1][1])
