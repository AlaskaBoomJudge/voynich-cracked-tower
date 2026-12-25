from lib import *
full=cat(P4); print("pages",len(P4),"words",len(full),"in scored 21,700 words: checked pages used:",len({a[0] for a,_ in full[:N] if "/Final/" in a[0]}),"of",sum("/Final/" in n for n in P4))
print("page nr, set, copyist, words:",[(NR[n],n.split('/')[1],UID[n][-3:],len(pg[n])) for n in P4])
print("lone marks:",sum(not re.search(r"\w",w) for _,w in full),"slashes etc",collections.Counter(w for _,w in full if not re.search(r"\w",w)).most_common(20))
def rep(n,s): m,a,b=tm(s); c,k=cov(s); print(f"{n:60s} {len(s):6d} | project {tie(s):6.1f} | 4 offsets {m:6.1f} ({a:.1f} to {b:.1f}) | shuffled {tie(s,shuf=1):5.1f} | 100 cover {c:.1f}% kinds {k}",flush=True)
byn=sorted(P4,key=lambda n:NR[n]); true=cat(byn)
rep("V4135 project (first 21,700)",full[:N]); rep("V4135 last 21,700",full[-N:]); rep("V4135 all, project order",full); rep("V4135 all, true page order",true); rep("V4135 true order first 21,700",true[:N]); rep("V4135 true order last 21,700",true[-N:])
for k in("ZL","IT"): rep("Voynich "+k+" 23",VS[k,"23"][:N]); 
for n in(5000,10300,15000):
    for k,s in [("V4135",true),("Voynich ZL23",VS["ZL","23"]),("Voynich IT23",VS["IT","23"])]: q=stretches(s,n); print(n,k,[round(tie(x),1) for x in q],round(np.mean([tie(x) for x in q]),1),flush=True)
# copyists
us=collections.defaultdict(list)
for n in byn: us[UID[n]].append(n)
print("single copyists over 1,800 words, against Latin, German and Voynich stretches of that length")
for u,ns in us.items():
    s=cat(ns)
    if len(s)>1800: print(u,len(s),round(tm(s,(0,100,200,300))[0],1),"| Voynich ZL23 same length",round(np.mean([tie(x) for x in stretches(VS['ZL','23'],len(s))]),1),"| torrella",round(np.mean([tie(x) for x in stretches(latin(HID['latin'][3]),len(s))]),1),flush=True)
