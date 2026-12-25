from own import *
for f in("ZL","IT"):
    L=load(f); print(f,"lines",len(L),"words",sum(len(x["w"]) for x in L))
    S=[x for x in L if x["g"][0]=="3" and x["g"][2]=="S"]; print(" scribe-3 star words",sum(len(x["w"]) for x in S),"clean",sum("?" not in w for x in S for w in x["w"]),"-an",sum(w.endswith("an") for x in S for w in x["w"]))
    an=[(x["id"],[w for w in x["w"] if w.endswith("an")]) for x in L if any(w.endswith("an") for w in x["w"])]; print(" all -an words",sum(len(a[1]) for a in an),"lines with 2+",[a for a in an if len(a[1])>1]); print(" on f111:",[a for a in an if a[0].startswith("f111")])
    A=load(f,False,1); print(" -an whole book",sum(w.endswith("an") for x in A for w in x["w"]))
    for nm,Q in(("running",L),("whole book",A)): print(" opd",nm,[(x["id"],w) for x in Q for w in x["w"] if "opd" in w])
    print(" okaiin 3+ in line",[(x["id"],x["w"].count("okaiin")) for x in L if x["w"].count("okaiin")>2], "any word 4+",[(x["id"],Counter(x["w"]).most_common(1)[0]) for x in L if Counter(x["w"]).most_common(1)[0][1]>3])
    P=[w for x in L if x["page"]=="f113v" for w in x["w"]]; print(" f113v okaiin",P.count("okaiin"),"of",len(P))
    c=Counter(w for x in A for w in x["w"]); print(" ordinary line word counts",{w:c[w] for w in "pCodain aiin teeedy qoeey okeedy qokeear al okedal olkeedy qotedy".split()})
    med=[np.mean([c[w]<=2 for w in x["w"]]) for x in L if len(x["w"])>=8]; print(" lines with share of words seen <=2 at or above that line:",np.mean(np.array(med)>=.2).round(2),"no word seen <=2:",np.mean(np.array(med)==0).round(2))
