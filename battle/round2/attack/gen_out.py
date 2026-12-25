"""gen_out.py BASE N [progs] : the outside programs on W/give files. Skribe: slot file and length weights made again from these learning sheets.
E3 and syllables: tables learned again, settings those found for the battle's match of the same name (a small gift on dealt sheets); s2: B1/B2 settings of the star list; e3_pub is the fairer row there."""
from cfg import *; import subprocess
AD=R2/"adapters"; PY=[sys.executable,"-W","ignore","-X","utf8","-B"]
def sk_setup(r,corpus=None,tag=""):
    sys.path.insert(0,str(AD/"skribe")); import prepare,fit_slots; d=W/f"sk{tag}_{r}"; C=corpus or prepare.read(W/f"give/{r}.learn.txt",prepare.META[r[0]]); prepare.setup(d,C); s,c=fit_slots.fit([w for l in C for w in l["ws"]]); (d/"night_generator/slots.json").write_text(json.dumps([sorted(x) for x in s]))
    e={**os.environ,"SCRIBE_CORPUS":str(d/"corpus.json"),"PYTHONPATH":""}; e.pop("SCRIBE_TRAIN",None); return d,e
def par(cmds):
    """at most three at a time"""
    q=list(cmds); run=[]
    while q or run:
        while q and len(run)<int(os.environ.get("PR",3)): c,kw=q.pop(0); run.append((subprocess.Popen(c,**kw),c))
        for p,c in run[:]:
            if p.poll() is not None: assert p.returncode==0,c; run.remove((p,c))
        time.sleep(.3)
def skribe_all(base,n,tag="",corp=None,lay=None):
    D={r:sk_setup(r,corp and corp[r],tag) for r in RS}; par([(PY+["calibrate_length.py"],dict(cwd=d/"scribe",env=e,stdout=subprocess.DEVNULL)) for d,e in D.values()])
    par([(PY+[str(HERE/"sk_run.py"),str(D[r][0]),str(lay[r] if lay else W/f"give/{r}.layout.txt"),str(FILE("skribe"+tag,r)),str(base),str(n)],{}) for r in RS])
if __name__=="__main__":
    base,n=int(sys.argv[1]),int(sys.argv[2]); what=sys.argv[3:] or ["skribe","e3","e3_pub","syll"]; t0=time.time(); K=dict(e3="e3_refitted",e3_pub="e3_published",syll="syll")
    if "skribe" in what: skribe_all(base,n); print("skribe",round(time.time()-t0),flush=True)
    env={**os.environ,"PYTHONPATH":""}; par([(PY+[str(HERE/"ext_run.py"),str(W),r,K[i],str(base),str(n)],dict(env=env)) for i in K if i in what for r in RS]); print("rest",round(time.time()-t0),flush=True)
