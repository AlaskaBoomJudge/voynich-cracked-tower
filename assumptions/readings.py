"""How often do two independent readings (ZL, IT) differ?"""
import re,os,collections,difflib
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(p):
    o={}
    for l in open(os.path.join(ROOT,p),encoding="latin-1"):
        m=re.match(r"<(f\w+)\.(\d+)\w*,.P\w>\s+(.*)",l)
        if m:
            t=re.sub(r"<->",".",m[3]); t=re.sub(r"<.*?>","",t); t=re.sub(r"\[(.*?):.*?\]",r"\1",t); t=re.sub(r"@\d+;","*",t); t=re.sub(r"[{}']","",t); o[m[1],int(m[2])]=re.sub(r"[.,\s]+",".",t).strip(".")
    return o
A,B=rd("data/raw/zl/ZL3b-n.txt"),rd("replication/IT2a-n.txt"); K=[k for k in A if k in B]; n=same=sp=spd=0; sw=collections.Counter(); w=ws=0; hand=0
for k in K:
    a,b=A[k],B[k]; s=difflib.SequenceMatcher(None,a,b,autojunk=False)
    if s.ratio()<.5: hand+=1; continue
    for op,i,j,x,y in s.get_opcodes():
        if op=="equal": same+=len(a[i:j].replace(".","")); sp+=a[i:j].count("."); continue
        p,q=a[i:j],b[x:y]; spd+=abs(p.count(".")-q.count(".")); p,q=p.replace(".",""),q.replace(".","")
        if p!=q: sw[tuple(sorted((p or "-",q or "-")))]+=1; n+=max(len(p),len(q))
    for t in difflib.SequenceMatcher(None,a.split("."),b.split("."),autojunk=False).get_matching_blocks(): ws+=t.size
    w+=len(a.split("."))
print(f"lines matched {len(K)-hand} (set aside {hand}); signs that differ {n/(n+same):.1%}; spaces that differ {spd/(spd+sp):.1%}; words read identically {ws/w:.1%}"); print("commonest differences:",sw.most_common(25))
