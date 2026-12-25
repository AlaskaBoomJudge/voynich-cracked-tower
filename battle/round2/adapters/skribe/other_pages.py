"""Is our set-up really his program? Runs it on all paragraph pages of the book that are NOT in the battle, with his own hands, sections and drawing gaps,
and compares with his published behaviour. No judged page is read. Folder work_other/."""
import re,sys,json,subprocess,os,numpy as np
from prepare import *; from load import skribe
import fit_slots
SEC=dict(H="herbal",B="biological",S="stars",P="pharmaceutical",C="cosmological",A="astro",Z="astro",T="text_only")
used=set(); [used.update(re.findall(r"^@page (\S+)",(ROOT/f"battle/give/{m}.layout.txt").read_text(encoding="utf8"),re.M)) for m in("A1","A2","B1","B2")]
def clean(t): # his clean(), copied
    t=re.sub(r'<%>|<\$>','',t); t=t.replace('<->','#'); t=re.sub(r'<[^>]*>','',t); t=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',t); return re.sub(r'\{([^}]*)\}',r'\1',t)
L=[];h=None
for r in (ROOT/"data/raw/zl/ZL3b-n.txt").read_text(encoding="utf8").splitlines():
    q=re.match(r"<(f\w+)>\s+<!(.*)>",r)
    if q: h=(q[1],dict(re.findall(r"\$(\w)=(\w)",q[2]))); continue
    q=re.match(r"<(f\w+)\.\w+,.(\w)\w*>\s+(.*)",r)
    if not q or q[2]!="P" or h[0] in used: continue
    ws=[];gb=[];cur=False
    for p in re.split(r"([.#])",clean(q[3])):
        if p=="#": cur=True
        if p in("","#","."): continue
        w=p.replace(",","")
        if w and all(c in OK for c in w): ws.append(w);gb.append(cur)
        cur=False
    d=h[1]
    if ws: L.append(dict(page=h[0],quire=d.get("Q",""),locus="",sheet=d.get("Q","")+d.get("B",""),lang=d.get("L","nan"),hand=d.get("H","nan"),section=SEC.get(d.get("I"),"text_only"),ps=int("<%>" in q[3]),pe=int("<$>" in q[3]),ws=ws,gb=gb))
D=HERE/"work_other"; setup(D,L); print("lines",len(L),"words",sum(len(l["ws"]) for l in L),"pages",len({l["page"] for l in L}))
S0,c=fit_slots.fit([w for l in L for w in l["ws"]]); (D/"night_generator/slots.json").write_text(json.dumps([sorted(s) for s in S0]))
print("slots accept %.1f%%"%(100*c)); subprocess.run([sys.executable,"-W","ignore","-X","utf8","-B","calibrate_length.py"],cwd=D/"scribe",env={**os.environ,"SCRIBE_CORPUS":str(D/"corpus.json"),"PYTHONPATH":""},check=True)
S,M=skribe(D); M.set_reference(L); R=M.evaluate(L); E=[M.evaluate(S.Escriba().write(seed=s)) for s in range(1,6)]; g={k:float(np.mean([e[k] for e in E])) for k in R}; ok=M.compare(R,g)
err=[abs(g[k]/R[k]-1) for k in R if R[k] and R[k]==R[k]]; print("within 25%%: %d of %d, median error %.3f (he reports 81 of 88, 0.046, on the whole book)"%(sum(ok.values()),len(ok),np.nanmedian(err)))
print("missed:",[(k,round(R[k],2),round(g[k],2)) for k in R if not ok[k]])
for k in ("[R1.3] Plain p/f followed by e (%)","[R1.3] Plain p among plain p+f, first line (%)"): print(k,"real %.1f skribe %.1f"%(R[k],g[k]))
