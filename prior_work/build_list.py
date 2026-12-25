"""papers.json + github.json -> REFERENCE_LIST.md, GITHUB_LIST.md. Keeps every entry; checkers' corrections are printed next to it."""
import json,os,collections
H=os.path.dirname(os.path.abspath(__file__)); P,G=[json.load(open(os.path.join(H,f),encoding="utf8")) for f in("papers.json","github.json")]
c=lambda s:" ".join(str(s or "").split())
NM=dict(classic="Early statistical work, 1940s to 2012",modern="Academic work and preprints, 2013 to 2026",ciphers="Cipher ideas",studygroups="Manly, Friedman's study groups and other professionals",notes="Unpublished notes and the old mailing list",blogs="Blogs and forum findings",solutions="Claimed solutions",invented="Invented writing, gibberish and sound",period="What was possible around 1400 to 1450",codex="The physical book",pictures="Pictures and labels",data="Transcriptions, scans and tools")
n=sum(len(p["items"]) for p in P); o=[f"# Earlier attempts and findings: papers, notes, blogs (2026-12-24)",f"{n} entries collected by 12 agents; 12 others checked about 10 of the most important in each part against the source. **Marks:** ✔ checked and confirmed, ✎ checked, partly right (correction given), ✘ checked and wrong, ? could not be checked, no mark = not checked. Some subjects appear in more than one part. Strength is an agent's judgement. GitHub projects: [GITHUB_LIST.md](GITHUB_LIST.md). Ranked leads: [UNFINISHED_LEADS.md](UNFINISHED_LEADS.md).",""]
o+=["**Parts:** "+", ".join(f"{NM[p['part']]} ({len(p['items'])})" for p in P),""]
un=0
for p in P:
    ck={c(k["name"]).lower():k for k in p["checks"] or []}; used=set(); o+=["## "+NM[p["part"]],""]
    for i in p["items"]:
        a=c(i["name"]).lower(); k=ck.get(a) or next((v for q,v in ck.items() if q not in used and (q[:38]==a[:38] or a in q or q in a)),None)
        if k: used.add(c(k["name"]).lower())
        m={"confirmed":"✔ ","partly":"✎ ","wrong":"✘ ","could not check":"? "}[k["ok"]] if k else ""
        o.append(f"- {m}**{c(i['name'])}** ({c(i['who'])}, {c(i['year'])}; {i['type']}, {i['strength']}). {c(i['finding'])}")
        if c(i["weakness_or_refutation"]): o.append(f"  - Against: {c(i['weakness_or_refutation'])}")
        if c(i["unfinished_lead"]): o.append(f"  - Left undone: {c(i['unfinished_lead'])}")
        if k and k["ok"]!="confirmed" and c(k["correction"]): o.append(f"  - **Checker:** {c(k['correction'])}")
        o.append("  - "+" ".join(f"<{u}>" for u in i["source_urls"])+("" if i["read_level"]=="read the source" else f" ({i['read_level']})"))
    left=[k for q,k in ck.items() if q not in used]; un+=len(left)
    if left: o+=["","Checks that match no single entry:"]+[f"- {c(k['name'])} ({k['ok']}): {c(k['correction'])}" for k in left]
    o+=["",f"**Not covered:** {c(p['gaps'])}",""]
open(os.path.join(H,"REFERENCE_LIST.md"),"w",encoding="utf8").write("\n".join(o))
R={r["n"]:r for r in json.load(open(os.path.join(H,"repos.json"),encoding="utf8"))}; T=G["triage"]; D={f["repo"]:f for d in G["dig"] for f in d["findings"]}; C=collections.defaultdict(list)
for d in G["dig"]:
    for k in (d["check"] or {}).get("checks",[]): C[k["repo"]].append(k)
o=["# Voynich projects on GitHub (2026-12-24)",f"{len(T)} public projects with a front page were read, of about 700 found; the rest are empty or have no front page. {len(D)} were dug into, and their main claims attacked by a second agent. For all others only the front page was read, so their claims are **theirs, not tested by us**. Nothing was cloned or run. Value = use to this project, 0 to 10, one agent's judgement.","","## Dug into and checked",""]
for r in sorted(D,key=lambda r:-next((t["value"] for t in T if t["repo"]==r),0)):
    f=D[r]; o+=[f"### [{r}](https://github.com/{r})",f"{c(f['what_done'])}","",f"- **Results:** {c(f['key_results'])}",f"- **Fairness:** {c(f['fairness'])}",f"- **Against ours:** {c(f['agrees_or_conflicts_with_us'])}"]
    if c(f["unfinished_lead"]): o.append(f"- **Left undone:** {c(f['unfinished_lead'])}")
    o+=[f"- **Checker, {k['verdict']}:** {c(k['claim'])} — {c(k['why'])}" for k in C[r]]+[""]
o+=["## All others, front page only",""]
for kd in ["statistics","cipher test","generator","machine learning","images or handwriting","replication","claimed solution","dataset or tool","other","not about the manuscript"]:
    X=sorted([t for t in T if t["kind"]==kd and t["repo"] not in D],key=lambda t:-t["value"]); o+=[f"### {kd.capitalize()} ({len(X)})",""]
    for t in X:
        if kd=="not about the manuscript": o.append(f"- {t['repo']}"); continue
        o.append(f"- [{t['repo']}](https://github.com/{t['repo']}) ({R.get(t['repo'],{}).get('c','')[:4]}; value {t['value']}; controls: {t['controls']}). {c(t['one_line'])}"+(f" *Claims:* {c(t['main_claim'])}" if c(t["main_claim"]) else "")+(f" *Lead:* {c(t['lead'])}" if c(t["lead"]) else ""))
    o.append("")
open(os.path.join(H,"GITHUB_LIST.md"),"w",encoding="utf8").write("\n".join(o)); print(n,"entries; unmatched checks",un,"; repos",len(T),len(D),"unmatched repo checks",[k for k in C if k not in D])
