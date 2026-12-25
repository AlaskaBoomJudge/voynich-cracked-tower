import re
B=re.compile(r"c[tkpf]h|ch|sh|i+[a-z]?|e+|.")
def ev(w): return [(c,c) for c in w]
def core(w,small=False,big=False):
    out=[]
    for x in re.findall(r"c[tkpf]h|ch|sh|i+n|i+|e+|.",w):
        if big:
            out.append((x,x)); continue
        if re.fullmatch("c[tkpf]h",x):
            t=x[1]; out+= [("ch","ch<")]+core(t,small)
        elif x=="sh": out.append(("ch","sh") if small else ("sh","sh"))
        elif re.fullmatch("i+n",x): out.append(("N",x) if small else (x,x))
        elif x=="n" and small: out.append(("N","n"))
        elif x[0]=="i": out.append(("i",x) if small else (x,x))
        elif x[0]=="e": out+=[("e","e")]*len(x)
        elif x=="f": out.append(("p","f"))
        elif x=="t" and small: out.append(("k","t"))
        else: out.append((x,x))
    return out
def big(w):
    out=[]
    for x in re.findall(r"qo|a?i+n|c[tkpf]h|ch|sh|i+|e+|.",w): out.append((x,x))
    return out
def count(w):
    out=[]
    for x in re.findall(r"c[tkpf]h|ch|sh|i+|e+|.",w):
        if x[0] in "ie" and len(x)>1: out+=[(x[0],x[0]),(str(len(x)),str(len(x)))]
        else: out.append((x,x))
    return out
PT={"c":"(","h":"+","a":"ci","o":"c)","d":"c8","y":"c9","s":"c~","e":"c","b":"cj","g":"cg","i":"i","n":"ij","r":"i~","l":"ix","m":"ig","k":"HL","t":"LHL","p":"LTL","f":"TL","ch":"c-c","sh":"c-~c","cth":"c-LHLc","ckh":"c-HLc","cph":"c-LTLc","cfh":"c-TLc"}
def parts(w): return [(c,c) for x in re.findall(r"c[tkpf]h|ch|sh|.",w) for c in PT.get(x,x)]
def relabel(f,m): return lambda w:[(m.get(u,u),s) for u,s in f(w)]
def benches(w): return core(w)
def benched_own(w): return [(("p" if x=="f" else x),x) for x in re.findall(r"c[tkpf]h|ch|sh|i+n|i+|e|.",w)]
def markup(w):
    t=core(w); out=[]; i=0
    while i<len(t):
        if t[i][0] in("k","t","p") and i+1<len(t): out.append((t[i+1][0],t[i][1]+"."+t[i+1][1])); i+=2
        else: out.append(t[i]); i+=1
    return out
V={"o","a","e","y"}
def syl(w):
    out=[]
    for u,s in core(w):
        if u in V and out and (not out[-1][0].endswith("*") or (u=="e" and out[-1][0][-2]=="e")): out[-1]=(out[-1][0].rstrip("*")+u+"*",out[-1][1]+"|"+s)
        else: out.append((u,s))
    return out
def mir(w):
    out=[]; 
    for u,s in reversed(core(w)):
        if u in V and out and not out[-1][0].startswith("*"): out[-1]=("*"+u+out[-1][0],s+"|"+out[-1][1])
        else: out.append((u,s))
    return out[::-1]
def wheels(w):
    m=re.match(r"^((?:q|o|y|d|l|r|s(?!h)|a)*?)((?:c[tkpf]h|[ktpf]|ch|sh|e)+)(.*)$",w)
    a,b,c=m.groups() if m else ("","",w); return [("1"+a,a),("2"+b,b),("3"+c,c)]
def bench2(w):
    t=core(w); out=[]; i=0
    while i<len(t):
        if t[i][0] in("ch","sh") and i+1<len(t): out.append((t[i][0]+t[i+1][0],t[i][1]+"|"+t[i+1][1])); i+=2
        else: out.append(t[i]); i+=1
    return out
A={"eva":ev,"middle 18":core,"middle, cth etc. own letters":benched_own,"small 14":lambda w:core(w,True),"large 25-30":big,"runs whole (ee,eee)":lambda w:core(w,big=True),
"count":count,"parts (stroke+ending)":parts,"forms a=y":relabel(core,{"y":"a"}),"forms a=y=o":relabel(core,{"y":"a","o":"a"}),"markup (tall = mark)":markup,"syllable, vowel after":syl,"syllable, vowel before":mir,"wheels (3 per word)":wheels,"bench = mark on next":bench2}
