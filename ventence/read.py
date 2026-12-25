import sys,json
T="PROJECT/AppData/Local/Temp/claude/5ace7cd52e6b76f1/b6093fee-ceb9-43ae-9a08-eeb3c21bc3b5/tasks/"
def load(f):
    s=open(T+f,encoding="utf8").read(); i=min(x for x in (s.find("["),s.find("{")) if x>=0)
    d=json.JSONDecoder().raw_decode(s[i:])[0]; return d.get("result",d) if isinstance(d,dict) else d
a=load("wdf101vb5.output"); json.dump(a,open("edges/verdicts4.json","w",encoding="utf8"),indent=1,ensure_ascii=False)
b=load("wy9fkqx5a.output"); json.dump(b,open("pixels/verdict_page_key.json","w",encoding="utf8"),indent=1,ensure_ascii=False)
for x in a:
    print("=====",x["topic"]); st=x["study"]; at=x["attack"]
    if x["topic"]!="drawings": print("STUDY",st["status"],"|",st["plain_result"],"\nMEANS",st["what_it_means"],"\nSURPRISES",st["surprises"][:900])
    print("ATTACK",at["verdict"],"|",at["why"]); print({k:(v if len(str(v))<1500 else str(v)[:1500]) for k,v in at.items() if k not in("verdict","why","own_runs")})
print("##### PAGE KEY"); print(b[0]["r"]["key_or_drift_or_subject"]); print(json.dumps(b[1]["r"],indent=0,ensure_ascii=False)[:8000])
