from voyvote import *
if __name__=="__main__":
    Z=vtext("ZL","23"); B1=vtext("ZL","23",1); TT={"Voynich ZL 23":Z,"Voynich IT 23":vtext("IT","23"),"seam book 1":B1,"seam book 2":vtext("ZL","23",2),"self-copying 1":made("data__controls__selfcitation__selfcite_seed1.txt",20000),"Voynich ZL 23, merged":merged(Z),"seam book 1, merged":merged(B1),"Turkish gospels":gospel("Turkish",21700)}; TT={k:hide(s) for k,s in TT.items()}
    with Pool(int(sys.argv[1])) as p:
        for g in("Latin","German","English","Hungarian","Hebrew","Korean","Turkish"):
            G=S(old(g),220); print(f"\n== guide {g} Bible",flush=True)
            for k,s in TT.items():
                if (g=="Latin" and "merged" not in k) or (g=="Turkish" and "Turkish" in k): continue
                print(f"{k:26s}",fmt(ruler(s,G,p)),flush=True)
