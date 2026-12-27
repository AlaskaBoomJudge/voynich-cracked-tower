import json,re,numpy as np
from collections import defaultdict,Counter
R=json.load(open("human/pen/pages.json"));I={}
for r in open("data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace"):
    m=re.match(r"^<(f\d+[rv]\d?)>\s*<!(.*?)>",r)
    if m: I[m[1]]=dict(re.findall(r"\$([A-Z])=(\w)",m[2]))
