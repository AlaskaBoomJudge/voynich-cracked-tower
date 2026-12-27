import sys; sys.path[:0]=["jumpslide"]
from run import *
R=pickle.load(open("jumpslide/known.pkl","rb")); V=pickle.load(open("jumpslide/voynich.pkl","rb"))["ZL","both"]["fade5"]; rel=lambda f:f["stat"]/np.mean(f["c"])
print("Is a steady key alone enough? Voynich fade / likeness %.2f, z %.1f, steady share %.2f"%(rel(V),V["z"],V["const"]))
for t,L in(("steady keys, weak and up",[l for l in R if l[0]=="a"]),("copy page",[l for l in R if "copy page" in l]),("line programs",[l for l in R if "disk line" in l]),("copy carry/fresh",[l for l in R if "carry" in l or "fresh" in l]),("drift",[l for l in R if l[0]=="d"]),("key per sheet + fast drift",["g key per sheet + fast drift"]),("list per sheet + copying",["g list per sheet + copying"])):
    q=[r["fade5"] for l in L for _,r in R[l]]; print(f"{t:28s} n {len(q)}: fade this large or larger, relative {np.mean([rel(x)>=rel(V) for x in q]):.3f}, z {np.mean([x['z']>=V['z'] for x in q]):.3f}; steady share this low {np.mean([x['const']<=V['const'] for x in q]):.3f}; steady share 5-95% {np.nanquantile([x['const'] for x in q],[.05,.95]).round(2)}")
