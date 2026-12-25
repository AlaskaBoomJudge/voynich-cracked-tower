"""Reads the public README of every Voynich repository found on GitHub (text only). Nothing is cloned or run."""
import json,re,os,time,urllib.request
os.makedirs("readmes",exist_ok=True)
L=json.load(open("repos.json",encoding="utf8")); G=[r for r in L if re.search(r"voyn|vms",(r["n"]+" "+r["d"]).lower()) and r["kb"]>5]
n=m=0; none=[]
for r in G:
    f="readmes/"+r["n"].replace("/","__")+".md"
    if os.path.exists(f): n+=1; continue
    t=None
    for q in("README.md","readme.md","Readme.md","README.rst","README.txt","README"):
        try:
            with urllib.request.urlopen(urllib.request.Request(f"https://raw.githubusercontent.com/{r['n']}/HEAD/{q}",headers={"User-Agent":"readme-reader"}),timeout=20) as u: t=u.read(400000).decode("utf8","replace"); break
        except urllib.error.HTTPError as e:
            if e.code==429: time.sleep(60)
        except Exception: pass
        time.sleep(.15)
    if t: open(f,"w",encoding="utf8").write(t); n+=1; m+=len(t)
    else: none.append(r["n"])
    time.sleep(.25)
json.dump(none,open("no_readme.json","w")); print(n,"readmes",m//1000,"kB; without:",len(none))
